# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
import base64
import functools
import logging
from collections.abc import Collection, Mapping
from contextlib import suppress
from typing import TYPE_CHECKING, Any, Literal, cast
from urllib.parse import quote, urlparse

import emoji
from cachetools import TTLCache, keys
from cryptography import x509
from cryptography.hazmat.primitives.serialization import Encoding
from jwcrypto import jwk, jws
from synapse.api.constants import (
    AccountDataTypes,
    EventContentFields,
    EventTypes,
    HistoryVisibility,
    JoinRules,
    Membership,
    RoomCreationPreset,
)
from synapse.api.errors import HttpResponseException, SynapseError
from synapse.api.room_versions import RoomVersion
from synapse.config import ConfigError
from synapse.config._base import Config
from synapse.events import EventBase
from synapse.handlers.pagination import SHUTDOWN_AND_PURGE_ROOM_ACTION_NAME
from synapse.http.client import BaseHttpClient
from synapse.http.proxyagent import ProxyAgent
from synapse.http.server import JsonResource
from synapse.logging.context import make_deferred_yieldable
from synapse.module_api import NOT_SPAM, ModuleApi, errors
from synapse.server import HomeServer
from synapse.storage.database import LoggingTransaction
from synapse.types import (
    Requester,
    ScheduledTask,
    StateMap,
    TaskStatus,
    UserID,
    create_requester,
)
from synapse.types.handlers import ShutdownRoomParams
from synapse.types.state import StateFilter
from synapse.util.metrics import measure_func
from twisted.internet.defer import Deferred
from twisted.internet.ssl import PrivateCertificate, optionsForClientTLS, platformTrust
from twisted.web.client import HTTPConnectionPool, readBody
from twisted.web.http_headers import Headers
from twisted.web.iweb import IAgent, IPolicyForHTTPS
from zope.interface import implementer

from synapse_invite_checker import pki
from synapse_invite_checker.config import DefaultPermissionConfig, InviteCheckerConfig
from synapse_invite_checker.permissions import InviteCheckerPermissionsHandler
from synapse_invite_checker.rest.messenger_info import (
    INFO_API_PREFIX,
    MessengerFindByIkResource,
    MessengerInfoResource,
    MessengerIsInsuranceResource,
)
from synapse_invite_checker.types import (
    EpaRoomTimestampResults,
    FederationList,
    TimType,
)

logger = logging.getLogger(__name__)

# How often to look for new TI root certificates (A_25634)
ROOTS_CHECK_INTERVAL_MS = 7 * 24 * 60 * 60 * 1000

EPA_COMMUNICATION_DISABLED_MSG = "Insurance communication disabled by the organisation"

if TYPE_CHECKING:
    from synapse.storage.roommember import RoomsForUser

# We need to access the private API in some places, in particular the store and the homeserver


def cached(cache):
    """Simplified cached decorator from cachetools, that allows calling an async function."""

    def decorator(func):
        async def wrapper(*args, **kwargs):
            with suppress(KeyError):
                return cache[keys.hashkey(*args, **kwargs)]
            return await refresh(*args, **kwargs)

        async def refresh(*args, **kwargs):
            """Call the function anew. If that fails, the cached value stays"""
            v = await func(*args, **kwargs)

            with suppress(ValueError):
                cache[keys.hashkey(*args, **kwargs)] = v

            return v

        def cache_clear():
            cache.clear()

        wrapper.cache = cache
        wrapper.refresh = refresh
        wrapper.cache_clear = cache_clear

        return functools.update_wrapper(wrapper, func)

    return decorator


@implementer(IPolicyForHTTPS)
class MtlsPolicy:
    def __init__(self, config: InviteCheckerConfig):
        super().__init__()

        self.url = urlparse(config.federation_list_url)

        with open(config.federation_list_client_cert) as file:
            client_cert = PrivateCertificate.loadPEM(file.read())

        self.options = optionsForClientTLS(
            self.url.hostname, platformTrust(), clientCertificate=client_cert
        )

    def creatorForNetloc(self, hostname: bytes, port: int):
        if (
            self.url.hostname
            and self.url.hostname.encode("utf-8") != hostname
            or (self.url.port or 443) != port
        ):
            logger.error(
                "Destination mismatch: %r:%r != %r:%r",
                self.url.hostname,
                self.url.port,
                hostname,
                port,
            )
            msg = "Invalid connection attempt by MTLS Policy"
            raise Exception(msg)
        return self.options


class FederationAllowListClient(BaseHttpClient):
    """
    Custom http client since we need to pass a custom agent to enable mtls. It bypasses
    the proxy: one that terminates TLS could not present the client certificate.
    """

    def __init__(
        self,
        hs: HomeServer,
        config: InviteCheckerConfig,
    ):
        super().__init__(hs)

        pool = HTTPConnectionPool(self.reactor)

        mstls_policy = MtlsPolicy(config)
        proxy_agent = ProxyAgent(
            reactor=self.reactor,
            proxy_reactor=hs.get_reactor(),
            connectTimeout=15,
            contextFactory=cast(IPolicyForHTTPS, mstls_policy),
            pool=pool,
        )
        self.agent = cast(IAgent, proxy_agent)


def _wrap_callback(func, name: str, error_msg: str):
    """Wrap a callback to ensure unexpected exceptions are logged"""

    @functools.wraps(func)
    async def wrapper(*args, **kwargs):
        try:
            result = await func(*args, **kwargs)
        except SynapseError as e:
            logger.debug("%s: rejected: %s %s", name, e.errcode, e.msg)
            raise
        except Exception as e:
            logger.exception("Unexpected exception during %s callback", name)
            raise SynapseError(500, error_msg, errcode=errors.Codes.UNKNOWN) from e

        return result

    return wrapper


class InviteChecker:
    __version__ = "0.6.1"

    def __init__(self, config: InviteCheckerConfig, api: ModuleApi):
        self.api = api
        # This needs to be on the Class itself so that metrics functions that measure
        # requests and database calls will function. Specifically for @measure_func
        self.server_name = api.server_name
        self.clock = api._hs.get_clock()

        self.config = config
        # Can not do this as part of parse_config() as there is no access to the server
        # name yet
        self.config.default_permissions.maybe_update_server_exceptions(
            self.api._hs.config.server.server_name
        )

        # Without a client certificate the list takes the way of every other request
        self.federation_list_client = (
            FederationAllowListClient(api._hs, self.config)
            if self.config.federation_list_client_cert
            else api._hs.get_proxied_http_client()
        )
        # The TI roots the federation list's chain may end at: the configured one, and
        # those it vouches for
        self.trusted_roots = [
            pki.load_certificate(self.config.gematik_trust_anchor_path)
        ]
        self.roots_checked_ts: int | None = None

        self.api.register_spam_checker_callbacks(
            user_may_invite=_wrap_callback(
                self.user_may_invite, "user_may_invite", "Invite not allowed"
            )
        )
        self.api.register_spam_checker_callbacks(
            user_may_join_room=_wrap_callback(
                self.user_may_join_room,
                "user_may_join_room",
                "Joining room not allowed",
            )
        )
        self.api.register_third_party_rules_callbacks(
            on_create_room=_wrap_callback(
                self.on_create_room,
                "on_create_room",
                "Room creation forbidden with these parameters",
            )
        )
        self.api.register_third_party_rules_callbacks(
            on_upgrade_room=_wrap_callback(
                self.on_upgrade_room, "on_upgrade_room", "Room upgrade not allowed"
            )
        )
        self.api.register_third_party_rules_callbacks(
            check_event_allowed=_wrap_callback(
                self.check_event_allowed, "check_event_allowed", "Event not allowed"
            )
        )
        self.api.register_spam_checker_callbacks(
            check_login_for_spam=_wrap_callback(
                self.check_login_for_spam, "check_login_for_spam", "Login not allowed"
            )
        )

        # Make sure this doesn't get initialized until after the default permissions
        # were potentially modified to account for the local server template
        self.permissions_handler = InviteCheckerPermissionsHandler(
            self.api,
            self.config,
            self.is_domain_insurance,
            self.config.default_permissions,
        )

        self.task_scheduler = api._hs.get_task_scheduler()

        if (
            self.config.room_scan_run_interval_ms > 0
            and self.api.should_run_background_tasks()
        ):
            # The docstring for 'looping_background_call()' is slightly incorrect
            # > Waits msec initially before calling f for the first time.
            # Should be
            # > Calls f after waiting msec, then repeats. This is an inexact, "best effort"
            # > figure when the reactor/event loop is under heavy load
            self.api.looping_background_call(
                self.room_scan, self.config.room_scan_run_interval_ms
            )

        if self.config.tim_type == TimType.PRO:
            # The TiMessengerInformation API resource
            self.resource = JsonResource(api._hs)
            MessengerInfoResource(self.api, self.config).register(self.resource)
            MessengerIsInsuranceResource(self.api, self.is_domain_insurance).register(
                self.resource
            )
            MessengerFindByIkResource(self.api, self._fetch_federation_list).register(
                self.resource
            )
            self.api.register_web_resource(INFO_API_PREFIX, self.resource)

        self.api._clock.call_when_running(self.after_startup)

        logger.info("Module initialized")

    @staticmethod
    def parse_config(config: dict[str, Any]) -> InviteCheckerConfig:
        _default_permissions = config.get("default_permissions", {})
        # The default for permissions when not declared in the configuration as a
        # template is now part of the PermissionConfig class. If you need to change a
        # default, do so there.
        _config = InviteCheckerConfig(DefaultPermissionConfig(**_default_permissions))

        _config.title = config.get("title", _config.title)
        _config.description = config.get("description", _config.description)
        _config.contact = config.get("contact", _config.contact)
        _config.federation_list_client_cert = config.get(
            "federation_list_client_cert", ""
        )
        _config.federation_list_url = config.get("federation_list_url", "")
        _config.federation_list_require_mtls = config.get(
            "federation_list_require_mtls", _config.federation_list_require_mtls
        )
        _config.federation_list_token_path = config.get(
            "federation_list_token_path", ""
        )
        _config.gematik_ca_baseurl = config.get("gematik_ca_baseurl", "")

        if not _config.federation_list_url or not _config.gematik_ca_baseurl:
            msg = "Incomplete federation list config"
            raise Exception(msg)

        if urlparse(_config.federation_list_url).scheme not in ("http", "https"):
            msg = "`federation_list_url` must be an http or https URL"
            raise ConfigError(msg)

        _config.gematik_trust_anchor_path = config.get("gematik_trust_anchor_path", "")
        _config.gematik_ocsp_url = config.get("gematik_ocsp_url", "")
        if not _config.gematik_trust_anchor_path or not _config.gematik_ocsp_url:
            msg = "`gematik_trust_anchor_path` and `gematik_ocsp_url` are required"
            raise ConfigError(msg)

        if (
            _config.federation_list_url.startswith("https")
            and _config.federation_list_require_mtls
            and not _config.federation_list_client_cert
        ):
            msg = "Federation list config requires an mtls (PEM) cert for https connections when mTLS is required"
            raise Exception(msg)

        # Validate federation_list_require_mtls is a boolean
        if not isinstance(_config.federation_list_require_mtls, bool):
            msg = "`federation_list_require_mtls` must be a boolean"
            raise ConfigError(msg)

        # Check that the configuration is defined. This allows a grace period for
        # migration. For now, just issue a warning in the logs. The default of 'pro'
        # is set inside InviteCheckerConfig
        _tim_type = config.get("tim-type", "").lower()
        if not _tim_type:
            logger.warning(
                "Please remember to set `tim-type` in your configuration. Defaulting to 'Pro' mode"
            )

        elif _tim_type == "epa":
            _config.tim_type = TimType.EPA
        elif _tim_type == "pro":
            _config.tim_type = TimType.PRO
        else:
            msg = "`tim-type` setting is not a recognized value. Please fix."
            raise ConfigError(msg)

        _allowed_room_versions = config.get("allowed_room_versions", ["9", "10"])
        if not _allowed_room_versions or not isinstance(_allowed_room_versions, list):
            msg = "Allowed room versions must be formatted as a list."
            raise ConfigError(msg)

        _config.allowed_room_versions = [
            # Coercing into a string, in case the yaml loader thought it was an int
            str(_room_ver)
            for _room_ver in _allowed_room_versions
        ]

        run_interval = Config.parse_duration(config.get("room_scan_run_interval", "1h"))
        clamp_minimum_to = Config.parse_duration("1m")

        ##= docs/requirements/gemSpec_TI-M_ePA.md#a-26349
        ##% Der TI-M Fachdienst MUSS das Intervall für die periodische Entfernung von
        ##% lokalen Nutzern aus Räumen, in denen sich nur Versicherte befinden,
        ##% konfigurierbar gestalten.
        # If 'room_scan_run_interval' is not set to 0 for disabling the room scan
        # completely, make sure anything less than the minimum of 1 minute is ignored
        _config.room_scan_run_interval_ms = (
            max(run_interval, clamp_minimum_to) if run_interval > 0 else run_interval
        )

        # The room scan section for shutting down(but not purging) rooms with insured
        # members. By default, only runs on EPA hosts
        insured_room_scan_section = config.get("insured_only_room_scan", {})
        if not isinstance(insured_room_scan_section, dict):
            msg = "`insured_only_room_scan` should be configured as a dictionary"
            raise ConfigError(msg)

        enable_insured_room_scan = insured_room_scan_section.get(
            "enabled", _config.tim_type == TimType.EPA
        )
        if not isinstance(enable_insured_room_scan, bool):
            msg = "`insured_only_room_scan.enabled` must be a boolean"
            raise ConfigError(msg)
        # But also prevent it running in PRO mode completely
        enable_insured_room_scan = (
            False if _config.tim_type == TimType.PRO else enable_insured_room_scan
        )
        _config.insured_room_scan_options.enabled = enable_insured_room_scan

        epa_room_grace_period = Config.parse_duration(
            insured_room_scan_section.get("grace_period", "1w")
        )
        # For now, Gematik spec requires invites to count as room participation, but this
        # can lead to a room never being considered for epa user kicking. Allow an
        # enforceable maximum on this that is optional
        epa_room_invites_grace_period = Config.parse_duration(
            insured_room_scan_section.get("invites_grace_period", 0)
        )

        _config.insured_room_scan_options.grace_period_ms = epa_room_grace_period
        _config.insured_room_scan_options.invites_grace_period_ms = (
            epa_room_invites_grace_period
        )

        state_only_room_purge_section = config.get("state_only_room_purge", {})
        if not isinstance(state_only_room_purge_section, dict):
            msg = "`state_only_room_purge` should be formatted as a dictionary"
            raise ConfigError(msg)

        enable_state_only_room_purge = state_only_room_purge_section.get(
            "enabled", True
        )
        if not isinstance(enable_state_only_room_purge, bool):
            msg = "`state_only_room_purge.enabled` must be a boolean"
            raise ConfigError(msg)
        _config.state_only_room_purge_options.enabled = enable_state_only_room_purge
        _config.state_only_room_purge_options.grace_period_ms = Config.parse_duration(
            state_only_room_purge_section.get("grace_period", "14d")
        )

        # Event checking section
        _override_public_room_federation = config.get(
            "override_public_room_federation", _config.override_public_room_federation
        )
        if not isinstance(_override_public_room_federation, bool):
            msg = "`override_public_room_federation` must be a boolean"
            raise ConfigError(msg)
        _config.override_public_room_federation = _override_public_room_federation

        _prohibit_world_readable_rooms = config.get(
            "prohibit_world_readable_rooms", _config.prohibit_world_readable_rooms
        )
        if not isinstance(_prohibit_world_readable_rooms, bool):
            msg = "`prohibit_world_readable_rooms` must be a boolean"
            raise ConfigError(msg)
        _config.prohibit_world_readable_rooms = _prohibit_world_readable_rooms

        _block_invites_into_dms = config.get(
            "block_invites_into_dms", _config.block_invites_into_dms
        )
        if not isinstance(_block_invites_into_dms, bool):
            msg = "`block_invites_into_dms` must be a boolean"
            raise ConfigError(msg)
        _config.block_invites_into_dms = _block_invites_into_dms

        _limit_reactions = config.get("limit_reactions", _config.limit_reactions)
        if not isinstance(_limit_reactions, bool):
            msg = "`limit_reactions` must be a boolean"
            raise ConfigError(msg)
        _config.limit_reactions = _limit_reactions

        _redaction_max_age = Config.parse_duration(
            config.get("redaction_max_age", "24h")
        )
        _config.redaction_max_age_ms = _redaction_max_age

        _disable_epa_communication = config.get(
            "disable_epa_communication", _config.disable_epa_communication
        )
        if not isinstance(_disable_epa_communication, bool):
            msg = "`disable_epa_communication` must be a boolean"
            raise ConfigError(msg)
        _config.disable_epa_communication = _disable_epa_communication

        return _config

    def after_startup(self) -> None:
        d = Deferred.fromCoroutine(self._after_startup())
        # Whenever a raw Deferred is created and ran, it needs to be wrapped into a log
        # context. 'make_deferred_yieldable()' does that for us
        make_deferred_yieldable(d)

    async def _after_startup(self) -> None:
        """
        To be called when the reactor is running. Validates that the epa setting matches
        the insurance setting in the federation list.
        """
        if self.config.disable_epa_communication:
            logger.warning(
                "ePA communication has been explicitly disabled via 'disable_epa_communication' "
                "config. Invites and joins to and from ePA servers will be blocked. "
            )

        try:
            fed_list = await self._fetch_federation_list()
            if self.config.tim_type == TimType.EPA and not fed_list.is_insurance(
                self.api._hs.config.server.server_name
            ):
                logger.warning(
                    "This server has enabled ePA Mode in its config, but is not found on "
                    "the Federation List as an Insurance Domain!"
                )
        except Exception as e:  # noqa: BLE001
            logger.warning(
                "The server had an issue retrieving the Federation List: %r", e
            )

    async def _raw_federation_list_fetch(self) -> str:
        headers = None
        if self.config.federation_list_token_path:
            # Read on every fetch: the token file is rotated underneath us. It is a
            # small local file, so the blocking read is fine
            with open(  # noqa: ASYNC230
                self.config.federation_list_token_path, "rb"
            ) as file:
                headers = {b"Authorization": [b"Bearer " + file.read().strip()]}
        resp = await self.federation_list_client.get_raw(
            self.config.federation_list_url, headers=headers
        )
        return resp.decode()

    async def _raw_gematik_root_ca_fetch(self) -> list[dict[str, str]]:
        return await self.api._hs.get_proxied_http_client().get_json(
            f"{self.config.gematik_ca_baseurl}/ECC/ROOT-CA/roots.json"
        )

    async def _raw_gematik_intermediate_cert_fetch(self, cn: str) -> bytes:
        return await self.api._hs.get_proxied_http_client().get_raw(
            f"{self.config.gematik_ca_baseurl}/ECC/SUB-CA/{quote(cn.replace(' ', '_'), safe='')}.der"
        )

    async def _raw_ocsp_fetch(self, request: bytes) -> bytes:
        response = await self.api._hs.get_proxied_http_client().request(
            "POST",
            self.config.gematik_ocsp_url,
            data=request,
            headers=Headers({b"Content-Type": [b"application/ocsp-request"]}),
        )
        body = await make_deferred_yieldable(readBody(response))
        if response.code != 200:
            raise HttpResponseException(
                response.code, response.phrase.decode("ascii", "replace"), body
            )
        return body

    ##= docs/requirements/gemSpec_TI-M_Basis.md#a-25634
    ##% Der Messenger-Proxy MUSS wöchentlich prüfen, ob neue X.509-Root-CA-Versionen
    ##% existieren und Cross-Zertifikate verfügbar sind. Ist dies der Fall, MUSS der
    ##% Messenger-Proxy diese neuen Root-Versionen in seinen Truststore importieren.
    async def _refresh_trusted_roots_if_due(self) -> None:
        """Every fetch of the federation list checks whether a week has passed"""
        now = self.clock.time_msec()
        if (
            self.roots_checked_ts is not None
            and now - self.roots_checked_ts < ROOTS_CHECK_INTERVAL_MS
        ):
            return
        try:
            entries = await self._raw_gematik_root_ca_fetch()
        except Exception as e:  # noqa: BLE001
            # The roots known so far still verify, the next fetch tries again
            logger.warning("Could not check for new TI root certificates: %r", e)
            return
        self.trusted_roots = pki.import_roots(self.trusted_roots, entries)
        self.roots_checked_ts = now

    ##= docs/requirements/gemSpec_TI-M_Basis.md#a-25635
    ##% Die Gültigkeit des Signaturzertifikates MUSS mit Hilfe des [OCSP-Responder]
    ##% validiert werden.
    async def _check_ocsp(
        self, signer: x509.Certificate, issuer: x509.Certificate
    ) -> None:
        request = pki.ocsp_request(signer, issuer)
        response = await self._raw_ocsp_fetch(request.public_bytes(Encoding.DER))
        pki.check_ocsp_response(response, request, signer, issuer)

    @cached(cache=TTLCache(maxsize=1, ttl=60 * 60))
    async def _fetch_federation_list(
        self,
    ) -> FederationList:
        """
        Fetch the raw data for the federation list, verify it is authentic and parse
        the data into a usable format

        Returns:
            a FederationList object

        """
        raw_list = await self._raw_federation_list_fetch()
        jws_verify = jws.JWS()
        jws_verify.deserialize(raw_list, alg="BP256R1")
        jws_verify.allowed_algs = ["BP256R1"]

        signer = x509.load_der_x509_certificate(
            base64.b64decode(jws_verify.jose_header["x5c"][0])
        )

        await self._refresh_trusted_roots_if_due()
        issuer = x509.load_der_x509_certificate(
            await self._raw_gematik_intermediate_cert_fetch(
                pki.common_name(signer.issuer)
            )
        )
        ##= docs/requirements/gemSpec_TI-M_Basis.md#a-25632
        ##% Der Messenger-Proxy MUSS zur Prüfung der Signatur der Föderationsliste das
        ##% im Signatur-Header enthaltene Signaturzertifikat (öffentliche Schlüssel) und
        ##% das X.509-Root-CA Zertifikat der TI verwenden.
        pki.verify_chain(signer, issuer, self.trusted_roots)

        key = jwk.JWK.from_pem(signer.public_bytes(Encoding.PEM))

        ##= docs/requirements/gemSpec_TI-M_Basis.md#a-26421
        ##% Der Messenger-Proxy MUSS sicherstellen, dass seine lokale Kopie der
        ##% Föderationsliste nur dann aktualisiert wird, wenn die Signatur der
        ##% Föderationsliste anhand des Signaturzertifikats gültig ist.
        jws_verify.verify(key, alg="BP256R1")

        await self._check_ocsp(signer, issuer)

        if jws_verify.payload is None:
            msg = "Empty federation list"
            raise Exception(msg)

        # Validate incoming, potentially incomplete or corrupt data
        return FederationList.model_validate_json(jws_verify.payload)

    async def is_domain_allowed(self, domain: str) -> bool:
        """
        See if a domain is found on the Federation List. If it was not, refetch the list
        to try again.
        """
        fed_list = await self._fetch_federation_list()
        if fed_list.allowed(domain):
            return True

        ##= docs/requirements/gemSpec_TI-M_Basis.md#a-25537-01
        ##% Kann ein zu prüfender Servername nicht in der Föderationsliste gefunden
        ##% werden, so MUSS der TI-M Fachdienst zunächst bei seinem
        ##% Registrierungs-Dienst eine neue Version abrufen.
        # Per A_25537:
        # The domain wasn't found but the list may have changed since the last look.
        # Re-fetch the list and try again. See:
        # https://gemspec.gematik.de/docs/gemSpec/gemSpec_TI-M_Basis/gemSpec_TI-M_Basis_V1.1.1/#A_25537
        fed_list = await self._fetch_federation_list.refresh(self)
        return fed_list.allowed(domain)

    async def is_domain_insurance(self, domain: str) -> bool:
        """See if a domain was considered an insurance domain per the Federation List"""
        fed_list = await self._fetch_federation_list()
        return fed_list.is_insurance(domain)

    async def on_upgrade_room(
        self,
        requester: Requester,
        room_version: RoomVersion,
        is_requester_admin: bool = False,
    ) -> None:
        ##= docs/requirements/gemSpec_TI-M_Basis.md#a-26203
        ##% Der TI-M Fachdienst MUSS Upgrades auf andere Raumversionen als 9 und 10
        ##% verhindern, z. B. indem er entsprechende Requests an den Endpunkt
        ##% /rooms/{roomId}/upgrade mit einer HTTP 400 Response ablehnt.
        if (
            not is_requester_admin
            and room_version.identifier not in self.config.allowed_room_versions
        ):
            raise SynapseError(
                400,
                f"Room version ('{room_version.identifier}') not allowed",
                errors.Codes.FORBIDDEN,
            )
        logger.debug(
            "Allowing room upgrade to version '%s' by user '%s'",
            room_version.identifier,
            requester.user.to_string(),
        )

    async def user_may_join_room(
        self, user: str, room_id: str, is_invited: bool
    ) -> Literal["NOT_SPAM"] | errors.Codes:
        """
        This is used to check that a local user can join a room. Invites to remote
        public rooms MUST be denied. Invites to local rooms are allowed(unless it is an
        EPA server, in which case it should not get here)
        Args:
            user:
            room_id:
            is_invited:

        Returns:

        """
        if not is_invited:
            # Do we have the creation event of the room state?
            state_mapping: StateMap[EventBase] = (
                await self.api._storage_controllers.state.get_current_state(
                    room_id,
                    StateFilter.from_types(
                        [(EventTypes.Create, None), (EventTypes.JoinRules, None)]
                    ),
                )
            )

            creation_event = state_mapping.get((EventTypes.Create, ""))
            if not creation_event:
                # This happens because we do not have the state of the room. If this was
                # an invite(which includes 'invite_room_state') we would not be here. It
                # is highly likely that this means the room is remote. Since remote
                # rooms with no invite are not allowed, deny the request. Local rooms
                # that do not have state should be in the act of purging, in which case
                # we do not want to allow that join anyway.
                logger.debug(
                    "Denying join of '%s' to room '%s' because local server has no state(which represents a remote room)",
                    user,
                    room_id,
                )
                return errors.Codes.FORBIDDEN

            # There was no invite, but we already have the state of the room. Deny
            # public rooms if the room's creator's domain isn't the same as the local
            # server
            room_creator = UserID.from_string(creation_event.sender)
            if room_creator.domain != self.server_name:
                join_rules = state_mapping.get((EventTypes.JoinRules, ""))
                # all rooms should have join_rules, make sure
                if join_rules is None:
                    logger.warning(
                        "Room state of '%s' does not contain 'join_rules", room_id
                    )
                    return errors.Codes.FORBIDDEN

                if join_rules.content["join_rule"] == JoinRules.PUBLIC:
                    # There are no public remote rooms.
                    logger.debug(
                        "Forbidding join of '%s' to remote PUBLIC room '%s'",
                        user,
                        room_id,
                    )
                    return errors.Codes.FORBIDDEN

            # Room was created by a local user
            logger.debug(
                "Allowing join of '%s' to room '%s' (local creator)", user, room_id
            )
            return NOT_SPAM

        else:
            # Try and see if the invite event had any initial room state data. For now,
            # this requires a database call, but if https://github.com/element-hq/synapse/issues/18230
            # becomes a thing, we won't need it anymore. It is possible that room_data
            # can be None. Logically however, it would only be None if there was no
            # invite. Since those conditions are checked for above, this should be safe
            room_data = await self.api._store.get_invite_for_local_user_in_room(
                user, room_id
            )
            if room_data is None:
                # If for some reason this data is missing, deny and bail. Someone is doing
                # something fishy
                logger.warning(
                    "Forbidding a join to room '%s' because invite data could not be found",
                    room_id,
                )
                return errors.Codes.FORBIDDEN

            invite_event = await self.api._store.get_event(room_data.event_id)

            create_event_senders_domain = None
            is_public = True

            # Sort out the conditions
            for _event in invite_event.unsigned.get("invite_room_state", []):
                if (
                    _event["type"] == EventTypes.JoinRules
                    and _event["content"]["join_rule"] != JoinRules.PUBLIC
                ):
                    is_public = False
                if _event["type"] == EventTypes.Create:
                    create_event_senders_domain = UserID.from_string(
                        _event["sender"]
                    ).domain

            if is_public and create_event_senders_domain != self.server_name:
                logger.debug(
                    "Forbidding joining '%s' to invited room '%s' because room is PUBLIC",
                    user,
                    room_id,
                )
                return errors.Codes.FORBIDDEN

            if self.config.disable_epa_communication:
                inviter_domain = UserID.from_string(invite_event.sender).domain
                if await self.is_domain_insurance(inviter_domain):
                    logger.debug(
                        "Forbidding user '%s' from joining room '%s' as disable_epa_communication is enabled in the config.",
                        user,
                        room_id,
                    )
                    raise SynapseError(
                        403,
                        EPA_COMMUNICATION_DISABLED_MSG,
                        errors.Codes.FORBIDDEN,
                    )

            logger.debug("Allowing join of '%s' to invited room '%s'", user, room_id)

            return NOT_SPAM

    async def check_event_allowed(
        self, event: EventBase, context: StateMap[EventBase]
    ) -> tuple[bool, dict | None]:
        """
        Check the 'event' to see if it is allowed to exist. This takes place before
        the event is actually stored.
        Args:
            event: The unpersisted EventBase for the new Event
            context: The StateMapping for the new Event, from just before the new Event

        Returns: tuple of bool, for if the Event is 'allowed' and an optional dict of the
        replacement to use for the new event, in case modification is needed. WARNING:
        this has hazardous potential to break federation, and it is extremely unlikely
        we will ever use it

        Raises: SynapseError(400, M_BAD_JSON) if a reaction annotation has more than a
            single grapheme cluster when this restriction is enabled in settings
        """
        # This call check has many places it can be used, short-circuit out as swiftly
        # as is feasible
        # Never touch anything from another server
        if not self.api.is_mine(event.sender):
            logger.debug(
                "Allowing event '%s' from remote sender '%s'", event.type, event.sender
            )
            return True, None

        if not event.is_state():
            # Only judge m.reaction when it is not a state event
            if self.config.limit_reactions and event.type == EventTypes.Reaction:
                relates_to = event.content.get("m.relates_to")
                key = relates_to.get("key") if isinstance(relates_to, Mapping) else None

                ##= docs/requirements/gemSpec_TI-M_Basis.md#a-26228-01
                ##% Der TI-M FD MUSS sicherstellen, dass der Wert des Attributes key im
                ##% Event-Content in Events des Typs m.reaction nur ein Emoji darstellt,
                ##% sonst MUSS der Request mit dem Response Code 400 und dem Error Code
                ##% M_BAD_JSON abgewiesen werden.
                # `is_emoji()` does not know emoji variations(such as skin tone or gender
                # identifiers), but `purely_emoji()` does. It also accepts an empty
                # string and several emoji, hence the count.
                if (
                    not isinstance(key, str)
                    or not emoji.purely_emoji(key)
                    or len(emoji.emoji_list(key)) != 1
                ):
                    # Normally with this API, it is expected to return a bool to
                    # indicate a failure to comply, however this raises a 403 error with
                    # the FORBIDDEN code, and gematik wants it to be a 400 with BAD_JSON.
                    raise SynapseError(
                        400,
                        "Only single emoji reactions are allowed",
                        errors.Codes.BAD_JSON,
                    )

            ##= docs/requirements/gemSpec_TI-M_Basis.md#a-28358
            ##% TI-M Fachdienste MÜSSEN Redactions der eigenen Nachrichten eines Nutzers
            ##% ablehnen wenn seit origin_server_ts des zu redactenden Events mehr als
            ##% 24h vergangen sind.
            # Server admins are exempt, and so is moderation: messages of others
            if event.type == EventTypes.Redaction and event.redacts is not None:
                redacted_event = await self.api._store.get_event(
                    event.redacts, allow_none=False
                )
                age_ms = event.origin_server_ts - redacted_event.origin_server_ts
                if (
                    redacted_event.sender == event.sender
                    and age_ms > self.config.redaction_max_age_ms
                ):
                    is_admin = await self.api.is_user_admin(event.sender)
                    if not is_admin:
                        ms = self.config.redaction_max_age_ms
                        # returns a string of the format hh mm ss
                        formatted_age = " ".join(
                            f"{v}{u}"
                            for v, u in zip(
                                [ms // 3600000, (ms // 60000) % 60, (ms // 1000) % 60],
                                ["h", "min", "s"],
                            )
                            if v > 0
                        )
                        raise SynapseError(
                            403,
                            f"Redactions are not allowed for events older than {formatted_age}",
                            errors.Codes.FORBIDDEN,
                        )

            # Otherwise, we only check state events
            logger.debug("Allowing event '%s' from '%s'", event.type, event.sender)
            return True, None
        # Important Note: This callback also runs during room creation, and may end up
        # being appropriate for checking the same things we check in `on_create_room()`.
        # However, this callback is run for *every single event created* and should be
        # kept as "light weight" as possible

        ##= docs/requirements/gemSpec_TI-M_ePA.md#a-25996-01
        ##% Der TI-M Fachdienst ePA MUSS Anfragen an den Endpunkten /createRoom,
        ##% /rooms/{roomId}/state/{eventType}/{stateKey} und
        ##% /directory/list/room/{roomId} mit HTTP 400 und M_INVALID_ROOM_STATE ablehnen
        ##% wenn im resultierenden Raum eine oder mehrere der folgenden Einstellungen
        ##% zutreffen würden:
        # Synapse itself refuses the directory, with 403: tim-proxy in front answers 400
        # Forbid certain join rules for EPA
        if event.type == EventTypes.JoinRules:
            join_rule = event.content["join_rule"]
            if self.config.tim_type == TimType.EPA and join_rule in {
                JoinRules.PUBLIC,
                JoinRules.KNOCK,
                JoinRules.RESTRICTED,
                JoinRules.KNOCK_RESTRICTED,
            }:
                raise SynapseError(
                    400,
                    f"Join rule '{join_rule}' is not allowed in TI-M ePA",
                    "M_INVALID_ROOM_STATE",
                )
            ##= docs/requirements/gemSpec_TI-M_Pro.md#a-28271
            ##% Der TI-M FD MUSS Anfragen am Endpunkt
            ##% /rooms/{roomId}/state/{eventType}/{stateKey} mit HTTP 400 und
            ##% M_INVALID_ROOM_STATE ablehnen wenn die Anfrage die Join Rule im Raum auf
            ##% public setzt.
            # PRO: a room is public from its creation on, and then does not federate, or
            # never. While a room is being created, it has no join rule yet.
            elif (
                self.config.tim_type == TimType.PRO
                and join_rule == JoinRules.PUBLIC
                and (
                    (EventTypes.JoinRules, "") in context
                    or (
                        self.config.override_public_room_federation
                        and is_room_federate_capable(context)
                    )
                )
            ):
                raise SynapseError(
                    400,
                    "A room can only be public from its creation on, and without federation",
                    "M_INVALID_ROOM_STATE",
                )

        elif event.type == EventTypes.RoomHistoryVisibility:
            self.refuse_world_readable(
                event.content["history_visibility"], is_room_federate_capable(context)
            )

        logger.debug("Allowing event '%s' from '%s'", event.type, event.sender)
        return True, None

    def refuse_world_readable(
        self, history_visibility: str | None, can_federate: bool
    ) -> None:
        """
        Raise a SynapseError if this room must not have the history visibility
        `world_readable`
        """
        if history_visibility == HistoryVisibility.WORLD_READABLE and (
            can_federate
            or self.config.prohibit_world_readable_rooms
            or self.config.tim_type == TimType.EPA
        ):
            raise SynapseError(
                400,
                "History visibility 'world_readable' is not allowed in a room allowed to federate, or "
                "world-readable rooms are forbidden on this server",
                "M_INVALID_ROOM_STATE",
            )

    async def on_create_room(
        self,
        requester: Requester,
        request_content: dict[str, Any],
        is_request_admin: bool,
    ) -> None:
        """
        Raise a SynapseError if creating a room should be denied. Currently, this checks
        * invites
        * room version
        * room public-ness via room creation presets
        """
        # visibility can be either "public" or "private". If not included, it defaults to "private"
        room_visibility: str = request_content.get("visibility", "private")
        # preset can be any of "private_chat", "trusted_private_chat" or "public_chat".
        # Default is based on setting of visibility
        room_preset: str = request_content.get(
            "preset",
            (
                RoomCreationPreset.PUBLIC_CHAT
                if room_visibility == "public"
                else RoomCreationPreset.PRIVATE_CHAT
            ),
        )
        # Determine based on above that the room is probably public
        is_public = (
            room_preset == RoomCreationPreset.PUBLIC_CHAT or room_visibility == "public"
        )

        # This will be needed in a couple places
        creation_content = request_content.get("creation_content", {})
        can_federate = may_federate(creation_content)

        ##= docs/requirements/gemSpec_TI-M_Pro.md#a-26515-01
        ##% Der TI-M FD MUSS in Räumen mit der Join Rule public sicherstellen, dass
        ##% diese immer mit m.federate=false erzeugt werden.
        if self.config.tim_type == TimType.PRO and can_federate and is_public:
            if self.config.override_public_room_federation:
                logger.debug("Overriding `m.room.create` to disable federation")
                request_content.setdefault("creation_content", {}).update(
                    {"m.federate": False}
                )
            else:
                logger.warning(
                    "Room creation with a public room allowed to federate detected."
                )

        # Forbid EPA servers from creating any kind of public room
        if self.config.tim_type == TimType.EPA and is_public:
            raise SynapseError(
                400,
                "Creation of a public room is not allowed",
                "M_INVALID_ROOM_STATE",
            )

        # A_25481: Set default history visibility to "invited" if not explicitly set
        # Users can still override this by providing their own history_visibility in initial_state
        initial_state: list[dict[str, Any]] = request_content.get("initial_state", [])

        # Save the data of the history visibility event, if it is found
        history_visibility_event: dict[str, Any] | None = None
        for initial_state_event in initial_state:
            if initial_state_event.get("type") == EventTypes.RoomHistoryVisibility:
                history_visibility_event = initial_state_event

        # If not set, add default history_visibility as "invited"
        if not history_visibility_event:
            initial_state.append(
                {
                    "type": EventTypes.RoomHistoryVisibility,
                    "state_key": "",
                    "content": {"history_visibility": HistoryVisibility.INVITED},
                }
            )
            request_content["initial_state"] = initial_state

        else:
            # `check_event_allowed()` would refuse it too, but leave a dangling room behind
            self.refuse_world_readable(
                history_visibility_event.get("content", {}).get("history_visibility"),
                can_federate,
            )

        ##= docs/requirements/gemSpec_TI-M_Basis.md#a-28596
        ##% Der TI-M Fachdienst MUSS die Verwendung vom Raumtyp
        ##% de.gematik.tim.roomtype.default.v2 verhindern, z. B. indem er entsprechende
        ##% Requests an den Endpunkt /createRoom mit einer HTTP 400 Response ablehnt.
        if creation_content.get("type") == "de.gematik.tim.roomtype.default.v2":
            raise SynapseError(
                400,
                "Room type 'de.gematik.tim.roomtype.default.v2' is not allowed",
                errors.Codes.FORBIDDEN,
            )

        if is_request_admin:
            logger.debug(
                "Allowing room creation for user '%s'", requester.user.to_string()
            )
            return

        # Unlike `user_may_invite()`, `on_create_room()` only runs with the inviter being
        # a local user; the invitee can be local/remote. Unfortunately, the spam check module
        # function `user_may_create_room()` only accepts the user creating the room and
        # has no other information provided.

        invite_list: list[str] = request_content.get("invite", [])
        ##= docs/requirements/gemSpec_TI-M_Basis.md#a-25368-01
        ##% Der TI-M Fachdienst MUSS beim Anlegen eines Raumes mittels /createRoom
        ##% sicherstellen, dass der Parameter invite mit maximal einer MXID befüllt ist
        ##% und die Anfrage andernfalls mit HTTP 400 und dem Fehlercode M_FORBIDDEN
        ##% ablehen.
        if len(invite_list) > 1:
            raise SynapseError(
                400,
                "When creating a room, a maximum of one participant can be invited directly",
                errors.Codes.FORBIDDEN,
            )

        inviter = requester.user.to_string()
        for invitee in invite_list:
            res = await self.user_may_invite(inviter, invitee)
            if res != "NOT_SPAM":
                raise SynapseError(
                    403,
                    f"Room not created as user ({invitee}) is not allowed to be invited",
                    errors.Codes.FORBIDDEN,
                )

        # The room version should always be a string to accommodate arbitrary unstable
        # room versions. If it was not explicitly requested, the homeserver defaults
        # will be used. Make sure to check that instance as well
        room_version: str = request_content.get(
            "room_version", self.api._hs.config.server.default_room_version.identifier
        )

        ##= docs/requirements/gemSpec_TI-M_Basis.md#a-26202
        ##% Der TI-M Fachdienst MUSS die Verwendung anderer Raumversionen als 9 und 10
        ##% beim Erstellen von Räumen verhindern, z. B. indem er entsprechende Requests
        ##% an den Endpunkt /createRoom mit einer HTTP 400 Response ablehnt.
        if room_version not in self.config.allowed_room_versions:
            raise SynapseError(
                400,
                f"Room version ('{room_version}') not allowed",
                errors.Codes.FORBIDDEN,
            )
        logger.debug("Allowing room creation for user '%s'", requester.user.to_string())

    async def check_login_for_spam(
        self,
        user_id: str,
        _device_id: str | None,
        _initial_display_name: str | None,
        _request_info: Collection[tuple[str | None, str]],
        _auth_provider_id: str | None = None,
    ) -> Literal["NOT_SPAM"] | errors.Codes:
        # Default permissions are populated automatically when fetching them. This
        # ensures users can see the default permissions in their client when they sign
        # in.
        await self.permissions_handler.get_permissions(user_id)
        return NOT_SPAM

    async def user_may_invite(
        self, inviter: str, invitee: str, room_id: str | None = None
    ) -> Literal["NOT_SPAM"] | errors.Codes:
        # Verify that local users can't invite into their DMs as verified by a few
        # tests in the Testsuite. In the context of calling this directly from
        # `on_create_room()` above, there may not be a room_id yet.
        if self.api.is_mine(inviter) and room_id and self.config.block_invites_into_dms:
            direct = await self.api.account_data_manager.get_global(
                inviter, AccountDataTypes.DIRECT
            )
            if direct:
                for user, roomids in direct.items():
                    if room_id in roomids and user != invitee:
                        # Can't invite to DM!
                        logger.debug(
                            "Preventing invite since %s already has a DM with %s",
                            inviter,
                            invitee,
                        )
                        return errors.Codes.FORBIDDEN

        inviter_domain = UserID.from_string(inviter).domain
        invitee_domain = UserID.from_string(invitee).domain

        ##= docs/requirements/gemSpec_TI-M_Basis.md#a-25532-01
        ##% Der TI-M Fachdienst MUSS bei Einladung per /invite oder /createRoom die
        ##% eingeladene MXID auf Föderationszugehörigkeit prüfen.
        ##= docs/requirements/gemSpec_TI-M_Basis.md#a-25534-01
        ##% Kann nach Aktualisierung der Föderationsliste ein Servername weiterhin nicht
        ##% in der Liste gefunden werden, so MUSS der TI-M Fachdienst die Anfrage mit
        ##% HTTP 403 und dem Fehlercode M_FORBIDDEN ablehnen.
        # Step 1a, check federation allow list. See:
        # https://gemspec.gematik.de/docs/gemSpec/gemSpec_TI-M_Basis/gemSpec_TI-M_Basis_V1.1.1/#A_25534
        if not (
            await self.is_domain_allowed(inviter_domain)
            and await self.is_domain_allowed(invitee_domain)
        ):
            logger.warning(
                "Discarding invite between domains: (%s) and (%s)",
                inviter_domain,
                invitee_domain,
            )
            return errors.Codes.FORBIDDEN

        inviter_is_insurance = await self.is_domain_insurance(inviter_domain)
        invitee_is_insurance = await self.is_domain_insurance(invitee_domain)

        ##= docs/requirements/gemSpec_TI-M_ePA.md#a-25705
        ##% Der Messenger-Proxy des TI-M FD ePA MUSS im Rahmen der Client-Server
        ##% Prüfungen Anfragen auf Invite-Events prüfen. Sind der Sender und der
        ##% Empfänger beide Akteure in der Rolle Versicherter dann MUSS die Einladung
        ##% vom TI-Messenger-Proxy abgelehnt werden. Ein Akteur ist als Versicherter zu
        ##% identifizieren, wenn die Domain seiner MXID über den Wert "true" im Feld
        ##% "isInsurance" innerhalb der Föderationsliste verfügt.
        ##= docs/requirements/gemSpec_TI-M_ePA.md#a-25704
        ##% Der Messenger-Proxy des TI-M FD ePA MUSS im Rahmen der Server-Server
        ##% Prüfungen Anfragen auf Invite-Events prüfen. Ist der Sender oder der
        ##% Empfänger KEIN Akteur in der Rolle Versicherter, dann MUSS die Einladung vom
        ##% TI-Messenger-Proxy weitergeleitet werden. Ein Akteur ist als Versicherter zu
        ##% identifizieren, wenn die Domain seiner MXID über den Wert "true" im Feld
        ##% "isInsurance" innerhalb der Föderationsliste verfügt.
        # Step 1b
        # Per AF_10233: Deny incoming remote invites if in ePA mode(which means the
        # local user is an 'insured') and if the remote domain is type 'insurance'.
        if inviter_is_insurance and invitee_is_insurance:
            logger.warning(
                "Discarding invite between insured users of %s and %s",
                inviter_domain,
                invitee_domain,
            )
            return errors.Codes.FORBIDDEN

        # Step 1c: If ePA communication is explicitly disabled, block any
        # invite to or from an ePA domain.
        if self.config.disable_epa_communication and (
            inviter_is_insurance or invitee_is_insurance
        ):
            logger.debug(
                "Blocking invite between (%s) and (%s): ePA communication disabled with disable_epa_communication in the config",
                inviter_domain,
                invitee_domain,
            )
            raise SynapseError(
                403,
                EPA_COMMUNICATION_DISABLED_MSG,
                errors.Codes.FORBIDDEN,
            )

        # Find out if this is a public room
        # The domains are different, or the first section would have caught it. The same
        # context as above applies, there may not yet be a room_id if this is a room
        # creation in progress
        if room_id and (not self.api.is_mine(inviter) or not self.api.is_mine(invitee)):
            state_mapping: StateMap[EventBase] = (
                await self.api._storage_controllers.state.get_current_state(
                    room_id,
                    StateFilter.from_types([(EventTypes.JoinRules, None)]),
                )
            )
            event = state_mapping.get((EventTypes.JoinRules, ""))
            if event and event.content["join_rule"] == JoinRules.PUBLIC:
                logger.debug(
                    "Forbidding invite to a local public room to a remote user (%s -> %s)",
                    inviter,
                    invitee,
                )
                return errors.Codes.FORBIDDEN

        # Step 2, check invite settings
        # Skip remote users as we can't check their account data
        if self.api.is_mine(invitee):
            if not await self.api.check_user_exists(invitee):
                logger.warning("Blocking invite to a non-existent local user")
                return errors.Codes.FORBIDDEN

            ##= docs/requirements/gemSpec_TI-M_Basis.md#a-26021-01
            ##% Der TI-M Fachdienst MUSS eingehende Einladungen gegen die vom Akteur
            ##% hinterlegte Berechtigungskonfiguration prüfen und nicht erlaubte
            ##% Einladungen mit HTTP 403 und dem Fehlercode M_FORBIDDEN ablehnen.
            if not await self.permissions_handler.is_user_allowed(invitee, inviter):
                logger.debug(
                    "Not allowing invite since local user (%s) did not allow the remote user (%s) in their permissions",
                    invitee,
                    inviter,
                )
                return errors.Codes.FORBIDDEN

        logger.debug(
            "Allowing invite since no other permission checks block. (%s -> %s)",
            invitee,
            inviter,
        )

        return NOT_SPAM

    async def get_all_room_ids(self) -> set[str]:
        """Retrieve all room IDS."""

        # There is an PRIMARY index on room_id
        def f(txn: LoggingTransaction) -> set[str]:
            sql = "SELECT room_id FROM rooms"
            txn.execute(sql)
            return {room_id for (room_id,) in txn.fetchall()}

        return await self.api._store.db_pool.runInteraction("get_rooms", f)

    @measure_func("get_timestamps_from_eligible_events_for_epa_room_purge")
    async def get_timestamps_from_eligible_events_for_epa_room_purge(
        self, room_id
    ) -> EpaRoomTimestampResults:
        """
        Retrieve and parse the room PRO members that left into a timestamp of the
        latest event, or the timestamp of the create event if there were no PRO members
        in the room

        Returns None when no events were found for a room
        """
        state_mapping: StateMap[EventBase] = (
            await self.api._storage_controllers.state.get_current_state(
                room_id,
                StateFilter.from_types(
                    [(EventTypes.Member, None), (EventTypes.Create, None)]
                ),
            )
        )

        leave_event_timestamps = set()
        invite_event_timestamps = set()
        create_event_ts = None

        for (state_type, state_key), event in state_mapping.items():
            if state_type == EventTypes.Create:
                create_event_ts = event.origin_server_ts

            elif state_type == EventTypes.Member:
                users_domain = UserID.from_string(state_key).domain
                if not await self.is_domain_insurance(users_domain):
                    if event.membership == Membership.LEAVE:
                        leave_event_timestamps.add(event.origin_server_ts)

                    elif event.membership == Membership.INVITE:
                        invite_event_timestamps.add(event.origin_server_ts)

        return EpaRoomTimestampResults(
            max(invite_event_timestamps) if invite_event_timestamps else None,
            max(leave_event_timestamps) if leave_event_timestamps else None,
            create_event_ts,
        )

    @measure_func("get_timestamp_of_last_eligible_activity_in_room")
    ##= docs/requirements/gemSpec_TI-M_Basis.md#a-28564
    ##% TI-M Fachdienste SOLLEN Räume löschen, wenn diese nur State Events enthalten und
    ##% es nur Membership-Events im Zustand invite gibt, die älter als 14 Tage sind.
    async def get_timestamp_of_last_eligible_activity_in_room(
        self, room_id: str
    ) -> int | None:
        """
        A room can be purged if nobody wrote anything and nobody but the creator is in
        it, the others are only invited.

        Args:
            room_id:

        Returns: millisecond integer of the timestamp of the newest invite, or None if
        the room should not be considered eligible for automated purging

        """
        ##= docs/requirements/gemSpec_TI-M_ePA.md#a-28338
        ##% TI-M ePA Fachdienste DÜRFEN Matrix-Events NICHT ohne vorige Bestätigung
        ##% aller lokalen Teilnehmer des Raumes löschen. Redactions sind von dieser
        ##% Regelung ausgenommen.
        if await self._is_any_non_state_event_in_room(room_id):
            return None

        state_map = await self.api.get_room_state(
            room_id, [(EventTypes.Create, None), (EventTypes.Member, None)]
        )
        create_event = state_map.get((EventTypes.Create, ""))
        if create_event is None:
            # A remote room this server only has invites to: their events are outliers,
            # which are not part of the room state.
            members = await self.api._store.get_local_users_related_to_room(room_id)
            if any(membership != Membership.INVITE for _, membership in members):
                return None
            return await self._last_explicit_membership_ts_in_room(room_id)

        invite_timestamps = []
        for (event_type, state_key), event in state_map.items():
            if event_type != EventTypes.Member:
                continue
            if event.membership == Membership.INVITE:
                invite_timestamps.append(event.origin_server_ts)
            elif state_key != create_event.sender:
                return None
        return max(invite_timestamps, default=None)

    async def _is_any_non_state_event_in_room(self, room_id: str) -> bool:
        """
        Find if any event that is not state(by having no state_key) exists in a given
        room. This is going to be most likely a message but could be any other kind of
        event.
        """
        # Only need the minimum proof that there is non-state in the room. State_key
        # being explicitly compared to NULL here is correct, as a state_key can have a
        # value or be an empty string(which is not the same as None, we don't want the
        # python 'falsy' equivalent here). Limiting by 1 means the query is complete on
        # the first value found. This particular query is using an index scan on
        # 'room_id, stream_ordering' which feels weird, but also seems to cause the
        # count to begin at the beginning of the room. It is therefore relatively quick.
        sql = """
            SELECT 1
            FROM events
            WHERE room_id = ? AND state_key IS NULL
            LIMIT 1
        """
        rows = await self.api._store.db_pool.execute(
            "_is_any_non_state_event_in_room", sql, room_id
        )

        # The rows will be a list. The list will be empty or have a single (1,)
        return bool(rows)

    async def _last_explicit_membership_ts_in_room(self, room_id: str) -> int | None:
        """
        Retrieve the newest origin_server_ts for a membership event in a given room when
        the sender key does not match the state_key. This is going to be most likely
        an invite
        """
        # TODO: this function needs a better name
        # Unfortunately, there does not appear to be a nice helper to select a row when
        # the condition needs to have a `!=` compare clause
        sql = """
        SELECT MAX(origin_server_ts)
        FROM events
        WHERE room_id = ? AND type = 'm.room.member' AND sender != state_key
        """
        rows = cast(
            list[tuple[int]],
            await self.api._store.db_pool.execute(
                "_last_explicit_membership_ts_in_room", sql, room_id
            ),
        )

        for (origin_server_ts,) in rows:
            # There should only ever be one row, because of the MAX() in the sql
            return origin_server_ts

        # It is increasingly probable that this can never happen now. Local rooms will
        # have had a creation event to fallback on, and remote rooms will be private and
        # therefore require an invite. Leave it in for now, just in case a broken room
        # still can come along from a remote server. It is logged by room_scan().
        return None

    async def get_delete_tasks_by_room(self, room_id: str) -> list[ScheduledTask]:
        """Get scheduled or active delete tasks by room

        Args:
            room_id: room_id that is being targeted
        """
        # We specifically ignore "COMPLETED" and "FAILED" so they can be tried again
        # if the room scan found them still hanging around. This should only occur for
        # ridiculously complex rooms and should not be an issue in the gematik federation
        statuses = [TaskStatus.ACTIVE, TaskStatus.SCHEDULED]

        return await self.task_scheduler.get_tasks(
            actions=[SHUTDOWN_AND_PURGE_ROOM_ACTION_NAME],
            resource_id=room_id,
            statuses=statuses,
        )

    async def kick_all_local_users(self, room_id: str) -> None:
        """
        First block the room from further interaction from this server, then kick all
        local members

        Args:
            room_id:
        """
        requester_user_id = (
            f"@_synapse-invite-checker:{self.api._hs.config.server.server_name}"
        )

        # Block the room, this prevents inadvertent rejoins and stray events/messages
        # from becoming part of the room after the fact but will still allow the user
        # leaving to occur.
        # NOTE: This call is idempotent, so even if some unforeseen error occurs that
        # causes the user to fail to leave the room, it will still be blocked and
        # calling this again won't unblock it or otherwise interfere.
        await self.api._store.block_room(room_id, requester_user_id)

        users = await self.api._store.get_local_users_related_to_room(room_id)
        for user_id, membership in users:
            # If the user is not in the room (or is banned), nothing to do.
            if membership not in (Membership.JOIN, Membership.INVITE, Membership.KNOCK):
                continue

            logger.info("Kicking a local user from %s...", room_id)
            # Use the actual user as a puppet. Don't use the auto-kicker
            # user id above, as it won't pass room auth
            target_requester = create_requester(user_id, authenticated_entity=user_id)

            try:
                # Kick users from room
                (
                    _event_id,
                    _stream_id,
                ) = await self.api._hs.get_room_member_handler().update_membership(
                    requester=target_requester,
                    target=target_requester.user,
                    room_id=room_id,
                    action=Membership.LEAVE,
                    content={},
                    ratelimit=False,
                    require_consent=False,
                )

            except Exception:
                logger.exception("Failed to kick a local user from room %s", room_id)

    ##= docs/requirements/gemSpec_TI-M_Pro.md#a-28340
    ##% Implementieren TI-M Pro Fachdienste Funktionen zum automatisch Löschen von
    ##% Matrix-Events, so MUSS die Löschung serverlokal und ohne direkten Einfluss auf
    ##% die Föderation erfolgen.
    # Only this server's copy of the room is deleted. Its own users leave the room first,
    # which gematik allows; nobody else's membership or event is touched.
    async def schedule_room_for_purge(self, room_id: str) -> None:
        """
        Schedules the deletion of a room from Synapse's database after kicking all users

        If the room has already been scheduled or is actively being deleted, do nothing.
        If the room was purged already in the past, but for some reason is still hanging
        around in the database, try it again
        """
        if len(await self.get_delete_tasks_by_room(room_id)) > 0:
            logger.warning("Purge already in progress or scheduled for %s", room_id)
            return

        shutdown_params = ShutdownRoomParams(
            new_room_user_id=None,
            new_room_name=None,
            message=None,
            requester_user_id=None,
            block=False,
            purge=True,  # <- to remove the room from the database
            force_purge=True,  # <- to force kick anyone else still in the room
        )

        delete_id = await self.task_scheduler.schedule_task(
            SHUTDOWN_AND_PURGE_ROOM_ACTION_NAME,
            resource_id=room_id,
            params=shutdown_params,
            # Set the time to start to now, as we have already waited the requested time
            timestamp=self.api._hs.get_clock().time_msec(),
        )

        logger.info(
            "Scheduling shutdown and purge on room '%s' with delete_id '%s'",
            room_id,
            delete_id,
        )

    async def room_scan(self) -> None:
        """
        Scan all rooms for eligible conditions to shutdown and/or purge a room.
        """
        all_room_ids = await self.get_all_room_ids()

        logger.debug("Detected %d total rooms", len(all_room_ids))

        # On servers that don't have server notices set up, the mxid will be None
        if self.api._hs.config.servernotices.server_notices_mxid is not None:
            # This database call was chosen over `is_server_notice_room()` as batching
            # the data should be much more efficient than calling the latter for every
            # single room
            server_notice_rooms_list: list[RoomsForUser] = (
                await self.api._store.get_rooms_for_local_user_where_membership_is(
                    self.api._hs.config.servernotices.server_notices_mxid,
                    [Membership.JOIN],
                    [],
                )
            )
            # Simplify notice room list for fast lookup
            server_notice_rooms = {room.room_id for room in server_notice_rooms_list}

            # Remove the server notice rooms from the set of all rooms
            all_room_ids.difference_update(server_notice_rooms)

        if self.config.insured_room_scan_options.enabled:
            await self.run_insured_room_scan(all_room_ids)

        if self.config.state_only_room_purge_options.enabled:
            await self.run_state_only_room_purge(all_room_ids)

    ##= docs/requirements/gemSpec_TI-M_ePA.md#a-26348-01
    ##% Der TI-M Fachdienst ePA MUSS in regelmäßigen Abständen lokale Nutzer aus Räumen
    ##% entfernen, in denen sich nur Versicherte befinden. Als im Raum befindlich MUSS
    ##% dabei jeder Nutzer angesehen werden, dessen Membership den Wert join oder invite
    ##% aufweist. Beim Entfernen von Nutzern MUSS deren Membership auf den Wert leave
    ##% gesetzt werden, ohne dass der Raum als vergessen¹ markiert wird. Die
    ##% Entscheidung, ob ein Nutzer Versicherter ist oder nicht, MUSS durch Abgleich des
    ##% Domainteils der MXID gegen die aktuell am Messenger-Proxy verfügbare
    ##% Föderationsliste erfolgen. ¹ [Client-Server API/#post_matrixclientv3roomsroomidforget]
    async def run_insured_room_scan(self, all_room_ids: set[str]) -> None:
        """
        For shutting down rooms that contain insured members. This will not purge rooms.

        Args:
            all_room_ids:

        """

        invites_grace_period_ms = (
            self.config.insured_room_scan_options.invites_grace_period_ms
        )
        grace_period_ms = self.config.insured_room_scan_options.grace_period_ms

        for room_id in all_room_ids:
            # only shut down rooms that only have EPA hosts in them
            if await self.have_all_pro_hosts_left(room_id):
                epa_room_results = (
                    await self.get_timestamps_from_eligible_events_for_epa_room_purge(
                        room_id
                    )
                )
                current_time = self.api._hs.get_clock().time_msec()

                # Invites(if found) are ignored if the invites_grace_period is 0 or
                # if the invites_grace_period + the actual timestamp of the invite
                # are greater than now
                if (
                    epa_room_results.last_invite_in_room is not None
                    and (
                        invites_grace_period_ms == 0
                        or (
                            epa_room_results.last_invite_in_room
                            + invites_grace_period_ms
                            > current_time
                        )
                    )
                    # Leaves(if found) are ignored if the grace_period + timestamp are
                    # greater than now
                    or (
                        epa_room_results.last_leave_in_room is not None
                        and epa_room_results.last_leave_in_room + grace_period_ms
                        > current_time
                    )
                    # There is not always a create event available, but if there is and
                    # its timestamp + grace_period are greater than now, then it is ignored
                    or epa_room_results.room_creation_ts is not None
                    and (
                        epa_room_results.room_creation_ts + grace_period_ms
                        > current_time
                    )
                ):
                    pass

                # In the unlikely event that all of the above did not happen, warn.
                # Recall that we only get to this place if there are no Pro hosts in
                # the room, so either an invite or a leave has to have occurred and
                # in their absence we use the create event. So if there is no create
                # event, then it is likely this room is broken somehow.
                elif epa_room_results.room_creation_ts is None:
                    logger.warning(
                        "Not kicking users from room during ePA user room scan because it contained no events: %s",
                        room_id,
                    )
                else:
                    await self.kick_all_local_users(room_id)

    async def run_state_only_room_purge(self, all_room_ids: set[str]) -> None:
        """
        For purging rooms that contain state-only events

        Args:
            all_room_ids:

        """
        for room_id in all_room_ids:
            last_eligible_event_ts = (
                await self.get_timestamp_of_last_eligible_activity_in_room(room_id)
            )
            if last_eligible_event_ts is not None and (
                last_eligible_event_ts
                + self.config.state_only_room_purge_options.grace_period_ms
                <= self.api._hs.get_clock().time_msec()
            ):
                await self.schedule_room_for_purge(room_id)

    async def have_all_pro_hosts_left(self, room_id: str) -> bool:
        """
        Retrieves all hosts that have a member in a given room, and filters them to
        decide if any of them are non-Epa servers.
        Args:
            room_id:

        Returns: bool representing if the hosts present are all non-Pro servers

        """
        hosts = await self.api._store.get_current_hosts_in_room(room_id=room_id)  # type: ignore[call-arg]
        for host in hosts:
            if not await self.is_domain_insurance(host):
                return False

        return True


def may_federate(creation_content: Mapping[str, Any]) -> bool:
    # `m.federate` defaults to True. Only a real `false` counts as one: a client can
    # send `null` or `0`, and other servers need not read that as `false`.
    return creation_content.get(EventContentFields.FEDERATE, True) is not False


def is_room_federate_capable(context: StateMap[EventBase]) -> bool:
    # Guard that this can not be called unless the context has the creation event. That means this function should only
    # be used in `check_event_allowed()` for any other event
    if (EventTypes.Create, "") not in context:
        # unfortunately, we can not know the room ID at this point
        raise SynapseError(500, "Creation Event not found")

    # Do the above so this is not an uninformative KeyError
    creation_event = context[(EventTypes.Create, "")]
    return may_federate(creation_event.content)
