# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
import base64
import json
import tempfile
import types
import unittest
from pathlib import Path
from typing import Any
from unittest.mock import AsyncMock, patch

import pytest
from cryptography import x509
from jwcrypto.jws import InvalidJWSSignature
from OpenSSL.crypto import X509StoreContextError
from pydantic import ValidationError
from synapse.server import HomeServer
from synapse.util.clock import Clock
from twisted.internet.testing import MemoryReactor

from synapse_invite_checker import InviteChecker
from synapse_invite_checker.invite_checker import FederationAllowListClient
from synapse_invite_checker.types import FederationDomain, FederationList
from tests.base import FederatingModuleApiTestCase, raw_ca_list, rawjwt
from tests.test_utils import DOMAIN_IN_LIST

# Taken at import, before FederatingModuleApiTestCase.setUpClass() mocks it out
_real_raw_federation_list_fetch = InviteChecker._raw_federation_list_fetch


class FederationDomainSchemaTest(FederatingModuleApiTestCase):
    """
    Test that the required fields for the federation list are present and parsable.
    See:
    https://github.com/gematik/api-vzd/blob/main/src/schema/FederationList.json
    for the schema to use.

    As of the time of this writing, these are fields that are required:
        domain: str
        telematikID: str
        timAnbieter: str
        isInsurance: bool

    """

    def prepare(
        self, reactor: MemoryReactor, clock: Clock, homeserver: HomeServer
    ) -> None:
        super().prepare(reactor, clock, homeserver)

    async def extract_entry_from_domainList(self, domain: str) -> FederationDomain:
        """
        Search for a specific domain in the federation list to extract it's associated
        data. Normally this additional information is not used
        """
        fed_list = await self.inv_checker._fetch_federation_list()
        assert len(fed_list.domainList) > 0

        for domain_entry in fed_list.domainList:
            if domain_entry.domain == domain:
                return domain_entry

        msg = f"Not found in federation list {domain}"
        raise AssertionError(msg)

    async def test_federation_list(self) -> None:
        """Ensure we can properly fetch the federation list"""

        fed_list = await self.inv_checker._fetch_federation_list()
        assert fed_list.allowed("timo.staging.famedly.de")

    async def test_is_insurance(self) -> None:
        """Ensure we can properly determine if a domain is insurance"""

        fed_list = await self.inv_checker._fetch_federation_list()
        assert fed_list.is_insurance("cirosec.de")

    async def test_is_domain_allowed_uses_cache(self) -> None:
        # Simple procedural test. It does not increase coverage(at the time it was
        # written), but did prove to me that it was working.
        # 1. clear the count on the mock of called instances
        # 2. get the value, which should increase counter to 1
        # 3. check that calls == 1, reset mock to 0
        # 4. get the value again, which should retrieve from cache and have a count of 0
        # self.inv_checker._raw_federation_list_fetch = AsyncMock(
        #     wraps=self.inv_checker._raw_federation_list_fetch
        # )
        with patch.object(
            self.inv_checker,
            "_raw_federation_list_fetch",
            AsyncMock(wraps=self.inv_checker._raw_federation_list_fetch),
        ) as mock_fetch:
            mock_fetch.reset_mock()
            mock_fetch.assert_not_called()

            should_be_true = await self.inv_checker.is_domain_allowed(DOMAIN_IN_LIST)
            assert should_be_true, "tested domain was not allowed but should have been"

            mock_fetch.assert_called_once()
            mock_fetch.reset_mock()

            should_still_be_true = await self.inv_checker.is_domain_allowed(
                DOMAIN_IN_LIST
            )
            assert (
                should_still_be_true
            ), "tested domain was still not allowed but should have been"
            mock_fetch.assert_not_called()

    async def test_list_is_fetched_anew_after_an_hour(self) -> None:
        self.inv_checker._federation_list = None
        with patch.object(
            self.inv_checker,
            "_raw_federation_list_fetch",
            AsyncMock(return_value=rawjwt),
        ) as mock_fetch:
            await self.inv_checker._fetch_federation_list()
            self.reactor.advance(59 * 60)
            await self.inv_checker._fetch_federation_list()
            mock_fetch.assert_called_once()

            self.reactor.advance(60)
            await self.inv_checker._fetch_federation_list()
            assert mock_fetch.call_count == 2

    ##= docs/requirements/gemSpec_TI-M_Basis.md#a-25537-01
    ##= type=test
    ##% Kann ein zu prüfender Servername nicht in der Föderationsliste gefunden werden,
    ##% so MUSS der TI-M Fachdienst zunächst bei seinem Registrierungs-Dienst eine neue
    ##% Version abrufen.
    async def test_unknown_domain_fetches_a_new_list(self) -> None:
        await self.inv_checker._fetch_federation_list()
        with patch.object(
            self.inv_checker,
            "_raw_federation_list_fetch",
            AsyncMock(return_value=rawjwt),
        ) as mock_fetch:
            assert not await self.inv_checker.is_domain_allowed("not-on-list.example")
            mock_fetch.assert_called_once()

    async def test_failed_refetch_keeps_the_list(self) -> None:
        assert await self.inv_checker.is_domain_allowed(DOMAIN_IN_LIST)
        with patch.object(
            self.inv_checker,
            "_raw_federation_list_fetch",
            AsyncMock(side_effect=ConnectionError),
        ):
            with pytest.raises(ConnectionError):
                await self.inv_checker.is_domain_allowed("not-on-list.example")
            assert await self.inv_checker.is_domain_allowed(DOMAIN_IN_LIST)

    ##= docs/requirements/gemSpec_TI-M_Basis.md#a-26421
    ##= type=test
    ##% Der Messenger-Proxy MUSS sicherstellen, dass seine lokale Kopie der
    ##% Föderationsliste nur dann aktualisiert wird, wenn die Signatur der
    ##% Föderationsliste anhand des Signaturzertifikats gültig ist.
    async def test_tampered_list_is_refused(self) -> None:
        header, payload, signature = rawjwt.strip().split(".")
        tampered = ".".join((header, payload[:-4] + "AAAA", signature))
        self.inv_checker._federation_list = None
        with (
            patch.object(
                self.inv_checker,
                "_raw_federation_list_fetch",
                AsyncMock(return_value=tampered),
            ),
            pytest.raises(InvalidJWSSignature),
        ):
            await self.inv_checker._fetch_federation_list()

        # Nothing of it was kept
        assert await self.inv_checker.is_domain_allowed(DOMAIN_IN_LIST)

    ##= docs/requirements/gemSpec_TI-M_Basis.md#a-25632
    ##= type=test
    ##% Der Messenger-Proxy MUSS zur Prüfung der Signatur der Föderationsliste das im
    ##% Signatur-Header enthaltene Signaturzertifikat (öffentliche Schlüssel) und das
    ##% X.509-Root-CA Zertifikat der TI verwenden.
    async def test_list_signed_outside_the_ti_is_refused(self) -> None:
        other_root = x509.load_der_x509_certificate(
            base64.b64decode(json.loads(raw_ca_list)[0]["cert"])
        )
        self.inv_checker._federation_list = None
        with (
            # roots.json still lists the root of the signer, but this one does not vouch
            # for it
            patch.object(self.inv_checker, "trusted_roots", [other_root]),
            patch.object(self.inv_checker, "roots_checked_ts", None),
            pytest.raises(X509StoreContextError),
        ):
            await self.inv_checker._fetch_federation_list()

    async def test_common_fed_domain(self):
        # First test the most common FederationDomain entry
        # {
        #     "domain": "timo.staging.famedly.de",
        #     "telematikID": "1-SMC-B-Testkarte--883110000147435",
        #     "timAnbieter": "ORG-0217:BT-0158",
        #     "isInsurance": false
        # },
        test_entry = await self.extract_entry_from_domainList("timo.staging.famedly.de")
        assert test_entry.domain == "timo.staging.famedly.de"
        assert test_entry.telematikID == "1-SMC-B-Testkarte--883110000147435"
        assert test_entry.timAnbieter == "ORG-0217:BT-0158"
        assert test_entry.isInsurance is False

    async def test_insurance_fed_domain(self):
        # Then test an insurance FederationDomain entry. Want isInsurance to be True
        # {
        #     "domain": "ti-messengertest.dev.ccs.gematik.solutions",
        #     "telematikID": "5-2-KHAUS-Kornfeld01",
        #     "timAnbieter": "ORG-0001:BT-0001",
        #     "isInsurance": true
        # },

        test_entry = await self.extract_entry_from_domainList(
            "ti-messengertest.dev.ccs.gematik.solutions"
        )
        assert test_entry.domain == "ti-messengertest.dev.ccs.gematik.solutions"
        assert test_entry.telematikID == "5-2-KHAUS-Kornfeld01"
        assert test_entry.timAnbieter == "ORG-0001:BT-0001"
        assert test_entry.isInsurance is True

    async def test_illegal_fed_domain(self):
        # This test is against a FederationDomain entry with data that is counter to
        # what the schema says. In this case, 'timAnbieter' should be required but is
        # reflected as `null`
        # {
        #     "domain": "messenger.spilikin.dev",
        #     "telematikID": "1-SMC-B-Testkarte-883110000096089",
        #     "timAnbieter": null,
        #     "isInsurance": false
        # },

        test_entry = await self.extract_entry_from_domainList("messenger.spilikin.dev")
        assert test_entry.domain == "messenger.spilikin.dev"
        assert test_entry.telematikID == "1-SMC-B-Testkarte-883110000096089"
        assert test_entry.timAnbieter is None
        assert test_entry.isInsurance is False


class FederationListValidationTestCase(unittest.TestCase):
    """
    Test validating the federation list. The schema for such is declared at:
    https://github.com/gematik/api-vzd/blob/main/src/schema/FederationList.json

    """

    def test_federation_list_schema_complete(self) -> None:
        json_str = """
            {
                "domainList": [
                    {
                        "domain": "hs1",
                        "iks": [
                            "012345678"
                        ],
                        "isInsurance": false,
                        "telematikID": "fake_tid",
                        "timAnbieter": "placeholder"
                    }
                ],
                "version": 0
            }
        """
        FederationList.model_validate_json(json_str)

    def test_federation_list_schema_missing_domain(self) -> None:
        json_str = """
            {
                "domainList": [
                    {
                        "iks": [
                            "012345678"
                        ],
                        "isInsurance": false,
                        "telematikID": "fake_tid",
                        "timAnbieter": "placeholder"
                    }
                ],
                "version": 0
            }
        """
        with pytest.raises(ValidationError):
            FederationList.model_validate_json(json_str)

    def test_federation_list_schema_missing_telematik_id(self) -> None:
        json_str = """
            {
                "domainList": [
                    {
                        "domain": "hs1",
                        "iks": [
                            "012345678"
                        ],
                        "isInsurance": false,
                        "timAnbieter": "placeholder"
                    }
                ],
                "version": 0
            }
        """
        with pytest.raises(ValidationError):
            FederationList.model_validate_json(json_str)

    def test_federation_list_schema_missing_tim_anbieter(self) -> None:
        json_str = """
            {
                "domainList": [
                    {
                        "domain": "hs1",
                        "iks": [
                            "012345678"
                        ],
                        "isInsurance": false,
                        "telematikID": "fake_tid"
                    }
                ],
                "version": 0
            }
        """
        FederationList.model_validate_json(json_str)

    def test_federation_list_schema_missing_ik(self) -> None:
        json_str = """
            {
                "domainList": [
                    {
                        "domain": "hs1",
                        "isInsurance": false,
                        "telematikID": "fake_tid",
                        "timAnbieter": "placeholder"
                    }
                ],
                "version": 0
            }
        """
        FederationList.model_validate_json(json_str)

    def test_federation_list_schema_empty_ik(self) -> None:
        json_str = """
            {
                "domainList": [
                    {
                        "domain": "hs1",
                        "iks": [],
                        "isInsurance": false,
                        "telematikID": "fake_tid",
                        "timAnbieter": "placeholder"
                    }
                ],
                "version": 0
            }
        """
        FederationList.model_validate_json(json_str)

    def test_federation_list_schema_missing_is_insurance(self) -> None:
        json_str = """
            {
                "domainList": [
                    {
                        "domain": "hs1",
                        "iks": [
                            "012345678"
                        ],
                        "telematikID": "fake_tid",
                        "timAnbieter": "placeholder"
                    }
                ],
                "version": 0
            }
        """
        with pytest.raises(ValidationError):
            FederationList.model_validate_json(json_str)

    def test_federation_list_schema_minimal(self) -> None:
        """
        The Federation List schema declares that only 3 fields are required
        """
        json_str = """
            {
                "domainList": [
                    {
                        "domain": "hs1",
                        "isInsurance": false,
                        "telematikID": "fake_tid"
                    }
                ],
                "version": 0
            }
        """
        FederationList.model_validate_json(json_str)

    def test_federation_list_iks_from_gematik(self) -> None:
        """
        Entries as in gematik's real list (api-vzd FHIR_VZD_HOWTO_Provider.adoc,
        version 1650): `iks`, a null `timAnbieter`, an empty `iks`
        """
        json_str = """
            {
                "domainList": [
                    {
                        "domain": "arvato-rohdaten.ru.test",
                        "telematikID": "3-SMCB-Testkarte-arvato-rohdatentest",
                        "timAnbieter": null,
                        "iks": ["109991908"],
                        "isInsurance": true
                    },
                    {
                        "domain": "epa-proxy.tim-pro.tim.fg1.ffm.osc.live",
                        "telematikID": "10-SMC-B-Testkarte-883110000141899",
                        "timAnbieter": "ORG-0012:BT-0158",
                        "iks": ["104940000"],
                        "isInsurance": true
                    },
                    {
                        "domain": "one-bob.ujumbelabs.com",
                        "telematikID": "1-SMC-B-Testkarte--883110000153155",
                        "timAnbieter": "ORG-0058:BT-0158",
                        "iks": [],
                        "isInsurance": false,
                        "unknownKey": "ignored"
                    }
                ],
                "version": 1650
            }
        """
        fed_list = FederationList.model_validate_json(json_str)
        assert (
            fed_list.get_domain_from_ik("104940000")
            == "epa-proxy.tim-pro.tim.fg1.ffm.osc.live"
        )
        assert fed_list.get_domain_from_ik("109991908") == "arvato-rohdaten.ru.test"
        assert fed_list.get_domain_from_ik("000000000") is None
        assert fed_list.allowed("one-bob.ujumbelabs.com")

    def test_federation_list_legacy_ik(self) -> None:
        """
        The VZD's /federation API still names the field `ik`
        """
        json_str = """
            {
                "domainList": [
                    {
                        "domain": "hs1",
                        "ik": ["012345678"],
                        "isInsurance": true,
                        "telematikID": "fake_tid"
                    }
                ],
                "version": 0
            }
        """
        fed_list = FederationList.model_validate_json(json_str)
        assert fed_list.get_domain_from_ik("012345678") == "hs1"


def _mock_federation_list_http(test: FederatingModuleApiTestCase) -> AsyncMock:
    """
    Run the real `_raw_federation_list_fetch()` against a mocked http client and
    return the mocked `get_raw()`
    """
    get_raw = AsyncMock(return_value=rawjwt.encode())
    for patcher in (
        patch.object(
            test.inv_checker,
            "_raw_federation_list_fetch",
            types.MethodType(_real_raw_federation_list_fetch, test.inv_checker),
        ),
        patch.object(test.inv_checker.federation_list_client, "get_raw", get_raw),
    ):
        patcher.start()
        test.addCleanup(patcher.stop)
    # The list was already fetched (from the class-wide mock) during startup
    test.inv_checker._federation_list = None
    return get_raw


class FederationListTokenTest(FederatingModuleApiTestCase):
    """`federation_list_token_path`: send the token file as a bearer token"""

    def default_config(self) -> dict[str, Any]:
        conf = super().default_config()
        token_dir = tempfile.TemporaryDirectory()
        self.addCleanup(token_dir.cleanup)
        self.token_path = Path(token_dir.name) / "token"
        self.token_path.write_text("first-token\n")
        conf["modules"][0]["config"]["federation_list_token_path"] = str(
            self.token_path
        )
        return conf

    async def test_token_is_sent(self) -> None:
        get_raw = _mock_federation_list_http(self)

        fed_list = await self.inv_checker._fetch_federation_list()

        assert fed_list.allowed(DOMAIN_IN_LIST)
        get_raw.assert_called_once_with(
            self.inv_checker.config.federation_list_url,
            headers={b"Authorization": [b"Bearer first-token"]},
        )

    async def test_token_is_reread_for_each_fetch(self) -> None:
        """The kubelet rotates the token file, so it must never be cached"""
        get_raw = _mock_federation_list_http(self)
        await self.inv_checker._fetch_federation_list()

        self.token_path.write_text("second-token")
        self.inv_checker._federation_list = None
        await self.inv_checker._fetch_federation_list()

        assert get_raw.call_count == 2
        assert get_raw.call_args.kwargs["headers"] == {
            b"Authorization": [b"Bearer second-token"]
        }

    async def test_unreadable_token_fails_the_fetch(self) -> None:
        get_raw = _mock_federation_list_http(self)
        self.token_path.unlink()

        with pytest.raises(OSError, match="No such file"):
            await self.inv_checker._fetch_federation_list()
        get_raw.assert_not_called()

        # Nothing broken was cached: the next fetch works once the file is back
        self.token_path.write_text("first-token")
        assert await self.inv_checker.is_domain_allowed(DOMAIN_IN_LIST)


class FederationListNoTokenTest(FederatingModuleApiTestCase):
    async def test_no_authorization_header_without_token_path(self) -> None:
        get_raw = _mock_federation_list_http(self)

        await self.inv_checker._fetch_federation_list()

        get_raw.assert_called_once()
        assert get_raw.call_args.kwargs.get("headers") is None


class FederationListClientTest(FederatingModuleApiTestCase):
    async def test_a_client_certificate_goes_directly_to_the_source(self) -> None:
        """A proxy that terminates TLS could not present it"""
        assert isinstance(
            self.inv_checker.federation_list_client, FederationAllowListClient
        )


class FederationListProxiedClientTest(FederatingModuleApiTestCase):
    """Without one, the list takes the way of every other request of Synapse"""

    def default_config(self) -> dict[str, Any]:
        conf = super().default_config()
        module_config = conf["modules"][0]["config"]
        del module_config["federation_list_client_cert"]
        module_config["federation_list_require_mtls"] = False
        return conf

    async def test_goes_through_the_proxy(self) -> None:
        assert (
            self.inv_checker.federation_list_client is self.hs.get_proxied_http_client()
        )
