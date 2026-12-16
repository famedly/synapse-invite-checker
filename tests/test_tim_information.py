# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
from http import HTTPStatus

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


class MessengerInfoTestCase(FederatingModuleApiTestCase):
    def prepare(self, reactor: MemoryReactor, clock: Clock, homeserver: HomeServer):
        super().prepare(reactor, clock, homeserver)
        self.user_a = self.register_user("a", "password")
        self.access_token = self.login("a", "password")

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
