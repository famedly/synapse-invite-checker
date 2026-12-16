# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
import functools
import re
from collections.abc import Awaitable, Callable
from http import HTTPStatus

from synapse.api.auth.base import BaseAuth
from synapse.api.errors import SynapseError
from synapse.http.servlet import RestServlet, parse_string
from synapse.http.site import SynapseRequest
from synapse.module_api import ModuleApi, errors
from synapse.types import JsonDict

from synapse_invite_checker.config import InviteCheckerConfig
from synapse_invite_checker.rest.base import invite_checker_pattern
from synapse_invite_checker.types import FederationList

# Version of TiMessengerInformation interface. See:
# https://github.com/gematik/api-ti-messenger/blob/main/src/openapi/TiMessengerInformation.yaml
_TMI_schema_version = "1.0.0"

INFO_API_PREFIX = "/tim-information"


def tim_info_patterns(path_regex: str) -> list[re.Pattern]:
    return invite_checker_pattern(INFO_API_PREFIX, path_regex)


async def authenticate(api: ModuleApi, request: SynapseRequest) -> None:
    """
    Accept the Matrix OpenID token gematik's schema asks for, and the access token the
    Famedly app sends. This only verifies that the requester is one of our users.
    """
    ##= docs/requirements/gemSpec_TI-M_Basis.md#a-25301
    ##% Server MÜSSEN Clients authentifizieren, bevor Ihnen - den Clients - Zugriff
    ##% auf Ressourcen gewährt wird, die nicht frei zur Verfügung stehen.
    token = BaseAuth.get_access_token_from_request(request)
    user_id = await api._store.get_user_id_for_open_id_token(
        token, api._hs.get_clock().time_msec()
    )
    if user_id is None:
        await api.get_user_by_req(request)


def _gematik_errors(on_get):
    """Name an error like gematik's schema does, next to the names Matrix uses"""

    @functools.wraps(on_get)
    async def wrapper(self, request: SynapseRequest) -> tuple[int, JsonDict]:
        try:
            return await on_get(self, request)
        except SynapseError as e:
            return e.code, {
                **e.error_dict(None),
                "errorCode": e.errcode,
                "errorMessage": e.msg,
            }

    return wrapper


##= docs/requirements/gemSpec_TI-M_Pro.md#a-26445-01
##% Der Messenger-Proxy Pro SOLL eine Schnittstelle auf Basis von
##% [api-messenger/src/openapi/TiMessengerInformation.yaml] implementieren.
class MessengerInfoResource(RestServlet):
    def __init__(self, api: ModuleApi, config: InviteCheckerConfig):
        super().__init__()
        self.api = api
        self.config = config
        self.version = _TMI_schema_version

        self.PATTERNS = tim_info_patterns("/$")

    @_gematik_errors
    async def on_GET(self, request: SynapseRequest) -> tuple[int, JsonDict]:
        await authenticate(self.api, request)
        return HTTPStatus.OK, {
            "title": self.config.title,
            "description": self.config.description,
            "contact": self.config.contact,
            "version": self.version,
        }


class MessengerIsInsuranceResource(RestServlet):
    def __init__(
        self,
        api: ModuleApi,
        is_insurance_cb: Callable[[str], Awaitable[bool]],
    ):
        super().__init__()
        self.api = api
        self.is_insurance_cb = is_insurance_cb

        self.PATTERNS = tim_info_patterns("/v1/server/isInsurance$")

    @_gematik_errors
    async def on_GET(self, request: SynapseRequest) -> tuple[int, JsonDict]:
        await authenticate(self.api, request)
        server_name = parse_string(request, "serverName", required=True)
        is_insurance = await self.is_insurance_cb(server_name)
        return HTTPStatus.OK, {
            "isInsurance": is_insurance,
        }


class MessengerFindByIkResource(RestServlet):
    def __init__(
        self,
        api: ModuleApi,
        fed_list_cb: Callable[..., Awaitable[FederationList]],
    ):
        super().__init__()
        self.api = api
        self.fed_list_cb = fed_list_cb

        self.PATTERNS = tim_info_patterns("/v1/server/findByIk$")

    @_gematik_errors
    async def on_GET(self, request: SynapseRequest) -> tuple[int, JsonDict]:
        await authenticate(self.api, request)

        ik_num = parse_string(request, "ikNumber", required=True)
        fed_list = await self.fed_list_cb()
        server_name = fed_list.get_domain_from_ik(ik_num)
        if server_name is None:
            raise SynapseError(
                HTTPStatus.NOT_FOUND, "ikNumber was not found", errors.Codes.NOT_FOUND
            )
        return HTTPStatus.OK, {
            "serverName": server_name,
        }
