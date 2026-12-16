# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
from http import HTTPStatus
from typing import ClassVar

from parameterized import parameterized
from synapse.rest.client import openid
from synapse.server import HomeServer
from synapse.util.clock import Clock
from twisted.internet.testing import MemoryReactor

import tests.unittest as synapse_test
from tests.base import (
    TEST_CLIENT_CERT,
    TEST_OCSP_URL,
    TEST_TRUST_ANCHOR,
    FederatingModuleApiTestCase,
)
from tests.server import FakeChannel


class MessengerInfoTestCase(FederatingModuleApiTestCase):
    def prepare(self, reactor: MemoryReactor, clock: Clock, homeserver: HomeServer):
        super().prepare(reactor, clock, homeserver)
        self.user_a = self.register_user("a", "password")
        self.access_token = self.login("a", "password")

    ##= docs/requirements/gemSpec_TI-M_Basis.md#a-25301
    ##= type=test
    ##% Server MÜSSEN Clients authentifizieren, bevor Ihnen - den Clients - Zugriff auf
    ##% Ressourcen gewährt wird, die nicht frei zur Verfügung stehen.
    def test_no_access_token_is_denied(self) -> None:
        channel = self.make_request(
            method="GET",
            path="/tim-information",
            shorthand=False,
        )

        assert (
            channel.code == HTTPStatus.UNAUTHORIZED
        ), "Request should fail with no access token"

    def test_default_operator_contact_info_resource(self) -> None:
        """Tests that the messenger operator contact info resource is accessible"""

        channel = self.make_request(
            method="GET",
            path="/tim-information",
            access_token=self.access_token,
            shorthand=False,
        )

        assert channel.code == HTTPStatus.OK, channel.result
        assert channel.json_body["title"] == "Invite Checker module by Famedly"
        assert channel.json_body["description"] == "Invite Checker module by Famedly"
        assert channel.json_body["contact"] == "info@famedly.com"
        assert channel.json_body["version"], "Version returned"

    @synapse_test.override_config(
        {
            "modules": [
                {
                    "module": "synapse_invite_checker.InviteChecker",
                    "config": {
                        "title": "abc",
                        "description": "def",
                        "contact": "ghi",
                        "federation_list_url": "https://localhost:8080",
                        "federation_list_client_cert": TEST_CLIENT_CERT,
                        "gematik_ca_baseurl": "https://download-ref.tsl.ti-dienste.de/",
                        "gematik_trust_anchor_path": TEST_TRUST_ANCHOR,
                        "gematik_ocsp_url": TEST_OCSP_URL,
                        "allowed_room_versions": ["9", "10"],
                    },
                }
            ]
        }
    )
    def test_custom_operator_contact_info_resource(self) -> None:
        """Tests that the registered info resource is accessible and has the configured values"""

        channel = self.make_request(
            method="GET",
            path="/tim-information",
            access_token=self.access_token,
            shorthand=False,
        )

        assert channel.code == HTTPStatus.OK, channel.result
        assert channel.json_body["title"] == "abc"
        assert channel.json_body["description"] == "def"
        assert channel.json_body["contact"] == "ghi"
        assert channel.json_body["version"], "Version returned"


class MessengerInformationSchemaTest(FederatingModuleApiTestCase):
    """What gematik's TiMessengerInformation.yaml says about tokens and errors"""

    servlets: ClassVar[list] = [
        *FederatingModuleApiTestCase.servlets,
        openid.register_servlets,
    ]

    def prepare(self, reactor: MemoryReactor, clock: Clock, homeserver: HomeServer):
        super().prepare(reactor, clock, homeserver)
        self.user_a = self.register_user("a", "password")
        self.access_token = self.login("a", "password")

    def get(self, path: str, token: str | None) -> FakeChannel:
        return self.make_request(
            "GET", f"/tim-information{path}", access_token=token, shorthand=False
        )

    ##= docs/requirements/gemSpec_TI-M_Pro.md#a-26445-01
    ##= type=test
    ##% Der Messenger-Proxy Pro SOLL eine Schnittstelle auf Basis von
    ##% [api-messenger/src/openapi/TiMessengerInformation.yaml] implementieren.
    @parameterized.expand(
        [
            ("/",),
            ("/v1/server/isInsurance?serverName=cirosec.de",),
            ("/v1/server/findByIk?ikNumber=1",),
        ]
    )
    def test_openid_token(self, path: str) -> None:
        channel = self.make_request(
            "POST",
            f"/user/{self.user_a}/openid/request_token",
            {},
            access_token=self.access_token,
        )
        openid_token = channel.json_body["access_token"]

        with_access_token = self.get(path, self.access_token)
        with_openid_token = self.get(path, openid_token)
        assert with_openid_token.code != HTTPStatus.UNAUTHORIZED
        assert with_openid_token.code == with_access_token.code
        assert with_openid_token.json_body == with_access_token.json_body

        self.reactor.advance(channel.json_body["expires_in"] + 1)
        assert self.get(path, openid_token).code == HTTPStatus.UNAUTHORIZED
        assert self.get(path, "unknown").code == HTTPStatus.UNAUTHORIZED

    @parameterized.expand(
        [
            ("/v1/server/isInsurance", True, HTTPStatus.BAD_REQUEST),
            ("/v1/server/findByIk?ikNumber=1", True, HTTPStatus.NOT_FOUND),
            ("/", False, HTTPStatus.UNAUTHORIZED),
        ]
    )
    def test_errors(self, path: str, authenticated: bool, code: int) -> None:
        channel = self.get(path, self.access_token if authenticated else None)
        assert channel.code == code, channel.result
        body = channel.json_body
        assert body["errorCode"] == body["errcode"]
        assert body["errorMessage"] == body["error"]


class MessengerIsInsuranceResourceTest(FederatingModuleApiTestCase):
    def prepare(self, reactor: MemoryReactor, clock: Clock, homeserver: HomeServer):
        super().prepare(reactor, clock, homeserver)
        self.user_a = self.register_user("a", "password")
        self.access_token = self.login("a", "password")

    def test_pro_isInsurance_returns_expected(self) -> None:
        """Tests that Pro mode returns expected response"""
        channel = self.make_request(
            method="GET",
            path="/tim-information/v1/server/isInsurance?serverName=cirosec.de",
            shorthand=False,
        )

        assert (
            channel.code == HTTPStatus.UNAUTHORIZED
        ), "Request should fail with no access token"

        channel = self.make_request(
            method="GET",
            path="/tim-information/v1/server/isInsurance",
            access_token=self.access_token,
            shorthand=False,
        )

        assert (
            channel.code == HTTPStatus.BAD_REQUEST
        ), "Request should have a parameter missing"

        channel = self.make_request(
            method="GET",
            path="/tim-information/v1/server/isInsurance?serverName=cirosec.de",
            access_token=self.access_token,
            shorthand=False,
        )

        assert channel.code == HTTPStatus.OK, channel.result
        assert channel.json_body[
            "isInsurance"
        ], "isInsurance is FALSE when it should be TRUE"

        channel = self.make_request(
            method="GET",
            path="/tim-information/v1/server/isInsurance?serverName=timo.staging.famedly.de",
            access_token=self.access_token,
            shorthand=False,
        )

        assert channel.code == HTTPStatus.OK, channel.result
        assert not channel.json_body[
            "isInsurance"
        ], "isInsurance is TRUE when it should be FALSE"

    @synapse_test.override_config(
        {
            "modules": [
                {
                    "module": "synapse_invite_checker.InviteChecker",
                    "config": {
                        "tim-type": "epa",
                        "title": "abc",
                        "description": "def",
                        "contact": "ghi",
                        "federation_list_url": "https://localhost:8080",
                        "federation_list_client_cert": TEST_CLIENT_CERT,
                        "gematik_ca_baseurl": "https://download-ref.tsl.ti-dienste.de/",
                        "gematik_trust_anchor_path": TEST_TRUST_ANCHOR,
                        "gematik_ocsp_url": TEST_OCSP_URL,
                        "allowed_room_versions": ["9", "10"],
                    },
                }
            ]
        }
    )
    def test_epa_isInsurance_returns_expected(self) -> None:
        """Tests that ePA mode returns expected response"""

        channel = self.make_request(
            method="GET",
            path="/tim-information/v1/server/isInsurance?serverName=cirosec.de",
            shorthand=False,
        )

        assert channel.code == HTTPStatus.NOT_FOUND, "Endpoint shouldn't exist"

        channel = self.make_request(
            method="GET",
            path="/tim-information/v1/server/isInsurance?serverName=timo.staging.famedly.de",
            shorthand=False,
        )

        assert channel.code == HTTPStatus.NOT_FOUND, "Endpoint shouldn't exist"


class MessengerFindByIkResourceTestCase(FederatingModuleApiTestCase):
    def prepare(self, reactor: MemoryReactor, clock: Clock, homeserver: HomeServer):
        super().prepare(reactor, clock, homeserver)
        self.user_a = self.register_user("a", "password")
        self.access_token = self.login("a", "password")

    def test_no_auth(self) -> None:
        channel = self.make_request(
            method="GET",
            path="/tim-information/v1/server/findByIk?ikNumber=1",
            shorthand=False,
        )

        assert (
            channel.code == HTTPStatus.UNAUTHORIZED
        ), "Request should fail with no access token"

    def test_not_found(self) -> None:
        channel = self.make_request(
            method="GET",
            path="/tim-information/v1/server/findByIk?ikNumber=1",
            access_token=self.access_token,
            shorthand=False,
        )

        assert channel.code == HTTPStatus.NOT_FOUND, channel.result

    def test_no_parameter(self) -> None:
        channel = self.make_request(
            method="GET",
            path="/tim-information/v1/server/findByIk",
            access_token=self.access_token,
            shorthand=False,
        )

        assert channel.code == HTTPStatus.BAD_REQUEST, channel.result

    @synapse_test.override_config(
        {
            "modules": [
                {
                    "module": "synapse_invite_checker.InviteChecker",
                    "config": {
                        "tim-type": "epa",
                        "title": "abc",
                        "description": "def",
                        "contact": "ghi",
                        "federation_list_url": "https://localhost:8080",
                        "federation_list_client_cert": TEST_CLIENT_CERT,
                        "gematik_ca_baseurl": "https://download-ref.tsl.ti-dienste.de/",
                        "gematik_trust_anchor_path": TEST_TRUST_ANCHOR,
                        "gematik_ocsp_url": TEST_OCSP_URL,
                        "allowed_room_versions": ["9", "10"],
                    },
                }
            ]
        }
    )
    def test_unavailable_for_epa(self) -> None:
        # In EPA mode, it shouldn't matter what we do, should always be a 404
        channel = self.make_request(
            method="GET",
            path="/tim-information/v1/server/findByIk?ikNumber=1",
            access_token=self.access_token,
            shorthand=False,
        )

        assert channel.code == HTTPStatus.NOT_FOUND, channel.result
