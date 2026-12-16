# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
from http import HTTPStatus
from typing import Any
from unittest.mock import AsyncMock, Mock, patch

from parameterized import parameterized
from synapse.api.constants import EventTypes
from synapse.server import HomeServer
from synapse.util.clock import Clock
from twisted.internet.testing import MemoryReactor
from typing_extensions import override

from synapse_invite_checker.types import PermissionConfig, PermissionDefaultSetting
from tests.base import FederatingModuleApiTestCase
from tests.test_utils import (
    DOMAIN_IN_LIST,
    INSURANCE_DOMAIN_IN_LIST,
    INSURANCE_DOMAIN_IN_LIST_FOR_LOCAL,
)


class IncomingRemoteJoinTestCase(FederatingModuleApiTestCase):
    """
    Test incoming remote joins(from federation) behave as expected.
    Unlike tests in test_createrooms_remote.py, these have rooms created with no invites
    """

    # By default, we are SERVER_NAME_FROM_LIST
    # server_name_for_this_server = "tim.test.gematik.de"
    # This test case will model being an PRO server on the federation list

    remote_pro_user = f"@mxid:{DOMAIN_IN_LIST}"
    remote_epa_user = f"@alice:{INSURANCE_DOMAIN_IN_LIST}"
    # The default "fake" remote server name that has its server signing keys auto-injected
    OTHER_SERVER_NAME = DOMAIN_IN_LIST

    def prepare(self, reactor: MemoryReactor, clock: Clock, homeserver: HomeServer):
        super().prepare(reactor, clock, homeserver)
        self.user_a = self.register_user("a", "password")
        self.user_b = self.register_user("b", "password")
        self.user_c = self.register_user("c", "password")
        self.user_d = self.register_user("d", "password")
        self.access_token_a = self.login("a", "password")
        self.access_token_b = self.login("b", "password")
        self.access_token_c = self.login("c", "password")
        self.access_token_d = self.login("d", "password")

        # OTHER_SERVER_NAME already has it's signing key injected into our database so
        # our server doesn't have to make that request. Add the other servers we will be
        # using as well
        self.inject_servers_signing_key(INSURANCE_DOMAIN_IN_LIST)

    def default_config(self) -> dict[str, Any]:
        conf = super().default_config()
        assert "modules" in conf, "modules missing from config dict during construction"

        # There should only be a single item in the 'modules' list, since this tests that module
        assert len(conf["modules"]) == 1, "more than one module found in config"

        conf["modules"][0].setdefault("config", {}).update({"tim-type": "pro"})
        conf["modules"][0].setdefault("config", {}).update(
            {"default_permissions": {"defaultSetting": "allow all"}}
        )
        return conf

    @parameterized.expand([("public", True), ("private", False)])
    def test_local_room_remote_epa_no_invites(self, _: str, is_public: bool) -> None:
        """
        Test _with no invites_ behavior for public and private rooms when there is an
        incoming remote user
        """
        room_id = self.create_local_room(self.user_a, is_public=is_public)
        assert room_id is not None, "Room should have been created"

        # public should not succeed
        # private should also not succeed
        # Since no invites occurred, we never get past make_join
        self.send_join(
            self.remote_epa_user,
            room_id,
            make_join_expected_code=HTTPStatus.FORBIDDEN,
        )

    @parameterized.expand([("public", True), ("private", False)])
    def test_local_room_remote_epa_with_invites(self, _: str, is_public: bool) -> None:
        """
        Test _with invites_ behavior for public and private rooms when there is an
        incoming remote user
        """
        # Try with user "d", make a fresh room
        room_id = self.create_local_room(self.user_d, is_public=is_public)
        assert room_id is not None, "Room should have been created"

        # for a public room this should fail
        # for a private room this should succeed
        self.helper.invite(
            room_id,
            self.user_d,
            self.remote_epa_user,
            expect_code=HTTPStatus.FORBIDDEN if is_public else HTTPStatus.OK,
            tok=self.access_token_d,
        )

        # public room should be forbidden
        # private room should be allowed, because invite
        self.send_join(
            self.remote_epa_user,
            room_id,
            make_join_expected_code=(
                HTTPStatus.FORBIDDEN if is_public else HTTPStatus.OK
            ),
        )

    ##= docs/requirements/gemSpec_TI-M_Pro.md#a-26515-01
    ##= type=test
    ##% Der TI-M FD MUSS in Räumen mit der Join Rule public sicherstellen, dass diese
    ##% immer mit m.federate=false erzeugt werden.
    @parameterized.expand([("public", True), ("private", False)])
    def test_local_room_remote_pro_no_invites(self, _: str, is_public: bool) -> None:
        """
        Test with no invites behavior for public and private rooms when there is an
        incoming remote user
        """
        room_id = self.create_local_room(self.user_a, is_public=is_public)
        assert room_id is not None, "Room should have been created"

        # public should not succeed
        # private should also not succeed
        # Since no invites occurred, we never get past make_join
        self.send_join(
            self.remote_pro_user,
            room_id,
            make_join_expected_code=HTTPStatus.FORBIDDEN,
        )

    @parameterized.expand([("public", True), ("private", False)])
    def test_local_room_remote_pro_with_invites(self, _: str, is_public: bool) -> None:
        """
        Test with invites behavior for public and private rooms when there is an
        incoming remote user
        """
        room_id = self.create_local_room(self.user_a, is_public=is_public)
        assert room_id is not None, "Room should have been created"

        # Private rooms, this should be allowed without permission
        # Public rooms, should be denied because public room
        self.helper.invite(
            room_id,
            self.user_a,
            self.remote_pro_user,
            expect_code=HTTPStatus.FORBIDDEN if is_public else HTTPStatus.OK,
            tok=self.access_token_a,
        )

        # make_join should only succeed for private rooms, and be forbidden for public
        # send_join should only succeed for private rooms
        self.send_join(
            self.remote_pro_user,
            room_id,
            make_join_expected_code=(
                HTTPStatus.FORBIDDEN if is_public else HTTPStatus.OK
            ),
        )


class DisableOverridePublicRoomFederationTestCase(FederatingModuleApiTestCase):
    """
    Test that disabling 'override_public_room_federation' allows federation to function
    Unlike tests in test_createrooms_remote.py, these have rooms created with no invites
    """

    # By default, we are SERVER_NAME_FROM_LIST
    # server_name_for_this_server = "tim.test.gematik.de"
    # This test case will model being an PRO server on the federation list

    remote_pro_user = f"@mxid:{DOMAIN_IN_LIST}"
    remote_epa_user = f"@alice:{INSURANCE_DOMAIN_IN_LIST}"
    # The default "fake" remote server name that has its server signing keys auto-injected
    OTHER_SERVER_NAME = DOMAIN_IN_LIST

    def prepare(self, reactor: MemoryReactor, clock: Clock, homeserver: HomeServer):
        super().prepare(reactor, clock, homeserver)
        self.user_a = self.register_user("a", "password")
        self.access_token_a = self.login("a", "password")
        self.user_d = self.register_user("d", "password")
        self.access_token_d = self.login("d", "password")

        # OTHER_SERVER_NAME already has it's signing key injected into our database so
        # our server doesn't have to make that request. Add the other servers we will be
        # using as well
        self.inject_servers_signing_key(INSURANCE_DOMAIN_IN_LIST)

    def default_config(self) -> dict[str, Any]:
        conf = super().default_config()

        assert "modules" in conf, "modules missing from config dict during construction"

        # There should only be a single item in the 'modules' list, since this tests that module
        assert len(conf["modules"]) == 1, "more than one module found in config"

        conf["modules"][0].setdefault("config", {}).update(
            {"override_public_room_federation": False}
        )

        return conf

    def test_room_federation(self) -> None:
        """
        Test that the local server can successfully allow joining a remote room when
        there are no invites
        """
        room_id = self.create_local_room(self.user_a, is_public=True)
        assert room_id is not None, "Room should have been created"

        # make_join should succeed, as the override was blocked
        self.send_join(
            self.remote_pro_user,
            room_id,
        )


class OutgoingEPARemoteJoinTestCase(FederatingModuleApiTestCase):
    """
    Test for behavior when joining a remote room
    """

    server_name_for_this_server = INSURANCE_DOMAIN_IN_LIST_FOR_LOCAL
    # This test case will model being an EPA server on the federation list
    # By default we are SERVER_NAME_FROM_LIST

    # Test with one other remote PRO server and one EPA server
    remote_pro_user = f"@mxid:{DOMAIN_IN_LIST}"
    remote_epa_user = f"@alice:{INSURANCE_DOMAIN_IN_LIST}"
    # The default "fake" remote server name that has its server signing keys auto-injected
    OTHER_SERVER_NAME = DOMAIN_IN_LIST

    @override
    def make_homeserver(self, reactor: MemoryReactor, clock: Clock) -> HomeServer:
        # Mock out the calls over federation.
        self.fed_transport_client = Mock(spec=["send_transaction"])
        self.fed_transport_client.send_transaction = AsyncMock(return_value={})

        return self.setup_test_homeserver(
            # Masquerade as a domain found on the federation list, then we can pass
            # tests that verify that fact
            self.server_name_for_this_server,
            federation_transport_client=self.fed_transport_client,
        )

    def prepare(self, reactor: MemoryReactor, clock: Clock, homeserver: HomeServer):
        super().prepare(reactor, clock, homeserver)
        self.user_a = self.register_user("a", "password")
        self.user_d = self.register_user("d", "password")
        self.login("a", "password")
        self.login("d", "password")

        # OTHER_SERVER_NAME already has it's signing key injected into our database so
        # our server doesn't have to make that request. Add the other servers we will be
        # using as well
        self.inject_servers_signing_key(INSURANCE_DOMAIN_IN_LIST)

    def default_config(self) -> dict[str, Any]:
        conf = super().default_config()
        assert "modules" in conf, "modules missing from config dict during construction"

        # There should only be a single item in the 'modules' list, since this tests that module
        assert len(conf["modules"]) == 1, "more than one module found in config"

        conf["modules"][0].setdefault("config", {}).update({"tim-type": "epa"})
        conf["modules"][0].setdefault("config", {}).update(
            {"default_permissions": {"defaultSetting": "allow all"}}
        )
        return conf

    @parameterized.expand([("public", True), ("private", False)])
    def test_remote_room_pro_no_invites(self, _: str, is_public: bool) -> None:
        """
        Test that the local server can successfully block joining a remote room when
        there are no invites
        """
        remote_room_id = self.create_remote_room(self.remote_pro_user, "10", is_public)
        assert remote_room_id is not None

        # Public rooms should fail.
        # Private rooms should also fail because no invite. Should be a 403
        self.do_remote_join(
            remote_room_id, self.user_a, expected_code=HTTPStatus.FORBIDDEN
        )

    @parameterized.expand([("public", True), ("private", False)])
    def test_remote_room_pro_with_invites(self, _: str, is_public: bool) -> None:
        """
        Test that the local server can successfully join a remote PRO server room, when
        appropriate, if there are invites
        """
        remote_room_id = self.create_remote_room(self.remote_pro_user, "10", is_public)
        assert remote_room_id is not None

        # This should be enough to inject the "fact" we got an invite, and should
        # allow private room joining
        self.do_remote_invite(self.user_a, self.remote_pro_user, remote_room_id)

        # Public rooms should fail with a 403. Private rooms should succeed, because of
        # the invite
        self.do_remote_join(
            remote_room_id,
            self.user_a,
            expected_code=HTTPStatus.FORBIDDEN if is_public else None,
        )

    @parameterized.expand([("public", True), ("private", False)])
    def test_remote_room_pro_with_epa_invite_second_epa_user_fails_join_with_no_invite(
        self, _: str, is_public: bool
    ) -> None:
        """
        Test that the local EPA server can successfully join a remote PRO server room,
        when appropriate. The first local user gets an invite. The second doesn't and
        the join fails correctly
        """
        remote_room_id = self.create_remote_room(self.remote_pro_user, "10", is_public)
        assert remote_room_id is not None

        # This should be enough to inject the "fact" we got an invite, and should
        # allow private room joining
        self.do_remote_invite(self.user_a, self.remote_pro_user, remote_room_id)

        # Public rooms should fail with a 403. Private rooms should succeed, because of
        # the invite
        self.do_remote_join(
            remote_room_id,
            self.user_a,
            expected_code=HTTPStatus.FORBIDDEN if is_public else None,
        )
        # Now try and join the room with our second local user, should fail because no invite
        self.do_remote_join(
            remote_room_id,
            self.user_d,
            expected_code=HTTPStatus.FORBIDDEN,
        )

    @parameterized.expand([("public", True), ("private", False)])
    def test_remote_room_epa_no_invites(self, _: str, is_public: bool) -> None:
        """
        Test that the local server can successfully block a remote EPA server room when
        there are no invites
        """
        remote_room_id = self.create_remote_room(self.remote_epa_user, "10", is_public)
        assert remote_room_id is not None

        # In both cases, this raises. Neither private nor public rooms are allowed.
        # Public, because they are denied without invites, and private because the
        # there was no invite
        self.do_remote_join(
            remote_room_id,
            self.user_a,
            expected_code=HTTPStatus.FORBIDDEN,
        )

        # Try with a different local user, one with no visibility
        # Public rooms should fail. Private rooms should also fail because no invite
        self.do_remote_join(
            remote_room_id,
            self.user_d,
            expected_code=HTTPStatus.FORBIDDEN,
        )

    @parameterized.expand([("public", True), ("private", False)])
    def test_remote_room_epa_with_invites_blocked(
        self, _: str, is_public: bool
    ) -> None:
        """
        Test that the local server can successfully block a remote EPA server room, when
        an invite is blocked from lack of permissions
        """
        remote_room_id = self.create_remote_room(self.remote_epa_user, "10", is_public)
        assert remote_room_id is not None

        self.set_permissions_for_user(
            self.user_a,
            PermissionConfig(defaultSetting=PermissionDefaultSetting.BLOCK_ALL),
        )

        # This should be enough to inject the "fact" we got an invite, and should
        # allow private room joining. However, user "a" has 'block all' permissions so
        # the invite should always fail
        self.do_remote_invite(
            self.user_a,
            self.remote_epa_user,
            remote_room_id,
            expect_code=HTTPStatus.FORBIDDEN,
        )

        # In both cases, this raises. Neither private nor public rooms are allowed.
        # Public, because they are denied without invites, and private because the
        # invite failed above
        self.do_remote_join(
            remote_room_id,
            self.user_a,
            expected_code=HTTPStatus.FORBIDDEN,
        )

    @parameterized.expand([("public", True), ("private", False)])
    def test_remote_room_epa_with_invites_allowed(
        self, _: str, is_public: bool
    ) -> None:
        """
        Test that the local server can successfully join a remote EPA server room, when
        an invite is allowed
        """
        remote_room_id = self.create_remote_room(self.remote_epa_user, "10", is_public)
        assert remote_room_id is not None

        # User 'd' must grant their permission
        self.set_permissions_for_user(
            self.user_d,
            PermissionConfig(
                defaultSetting=PermissionDefaultSetting.BLOCK_ALL,
                userExceptions={self.remote_epa_user: {}},
            ),
        )

        # This should be enough to inject the "fact" we got an invite, and should
        # fail both public and private room joining because two EPA servers
        self.do_remote_invite(
            self.user_d,
            self.remote_epa_user,
            remote_room_id,
            expect_code=HTTPStatus.FORBIDDEN,
        )

        # Both public and private should fail, because two EPA servers(and no invites)
        self.do_remote_join(
            remote_room_id,
            self.user_d,
            expected_code=HTTPStatus.FORBIDDEN,
        )


class OutgoingPRORemoteJoinTestCase(FederatingModuleApiTestCase):
    """
    Test for behavior when joining a remote room
    """

    # server_name_for_this_server = "tim.test.gematik.de"
    # This test case will model being an PRO server on the federation list
    # By default we are SERVER_NAME_FROM_LIST

    # Test with one other remote PRO server and one EPA server
    remote_pro_user = f"@mxid:{DOMAIN_IN_LIST}"
    remote_epa_user = f"@alice:{INSURANCE_DOMAIN_IN_LIST}"
    # The default "fake" remote server name that has its server signing keys auto-injected
    OTHER_SERVER_NAME = DOMAIN_IN_LIST

    @override
    def make_homeserver(self, reactor: MemoryReactor, clock: Clock) -> HomeServer:
        # Mock out the calls over federation.
        self.fed_transport_client = Mock(spec=["send_transaction"])
        self.fed_transport_client.send_transaction = AsyncMock(return_value={})

        return self.setup_test_homeserver(
            # Masquerade as a domain found on the federation list, then we can pass
            # tests that verify that fact
            self.server_name_for_this_server,
            federation_transport_client=self.fed_transport_client,
        )

    def prepare(self, reactor: MemoryReactor, clock: Clock, homeserver: HomeServer):
        super().prepare(reactor, clock, homeserver)
        self.user_a = self.register_user("a", "password")
        self.user_d = self.register_user("d", "password")
        self.login("a", "password")
        self.login("d", "password")

        # OTHER_SERVER_NAME already has it's signing key injected into our database so
        # our server doesn't have to make that request. Add the other servers we will be
        # using as well
        self.inject_servers_signing_key(INSURANCE_DOMAIN_IN_LIST)

    def default_config(self) -> dict[str, Any]:
        conf = super().default_config()
        assert "modules" in conf, "modules missing from config dict during construction"

        # There should only be a single item in the 'modules' list, since this tests that module
        assert len(conf["modules"]) == 1, "more than one module found in config"

        conf["modules"][0].setdefault("config", {}).update({"tim-type": "pro"})
        conf["modules"][0].setdefault("config", {}).update(
            {"default_permissions": {"defaultSetting": "allow all"}}
        )
        return conf

    def test_remote_invite_without_create_event(self) -> None:
        """
        Test that an invite whose `invite_room_state` lacks the `m.room.create` event
        can be received and accepted
        """
        remote_room_id = self.create_remote_room(self.remote_pro_user, "10", False)
        assert remote_room_id is not None
        remote_room = self.remote_rooms[remote_room_id]
        create_invite = remote_room.create_send_invite_request

        def without_create_event(sender: str, target: str) -> tuple:
            pdu, room_state, event_id = create_invite(sender, target)
            room_state = [e for e in room_state if e["type"] != EventTypes.Create]
            return pdu, room_state, event_id

        with patch.object(
            remote_room, "create_send_invite_request", without_create_event
        ):
            self.do_remote_invite(self.user_a, self.remote_pro_user, remote_room_id)

        self.do_remote_join(remote_room_id, self.user_a)

    @parameterized.expand([("public", True), ("private", False)])
    def test_remote_room_pro_no_invites(self, _: str, is_public: bool) -> None:
        """
        Test that the local server can successfully block joining a remote room when
        there are no invites
        """
        remote_room_id = self.create_remote_room(self.remote_pro_user, "10", is_public)
        assert remote_room_id is not None

        # Public rooms should fail.
        # Private rooms should also fail because no invite. Should be a 403
        self.do_remote_join(
            remote_room_id, self.user_a, expected_code=HTTPStatus.FORBIDDEN
        )

    @parameterized.expand([("public", True), ("private", False)])
    def test_remote_room_pro_with_invites(self, _: str, is_public: bool) -> None:
        """
        Test that the local server can successfully join a remote PRO server room, when
        appropriate, if there are invites
        """
        remote_room_id = self.create_remote_room(self.remote_pro_user, "10", is_public)
        assert remote_room_id is not None

        # This should be enough to inject the "fact" we got an invite, and should
        # allow private room joining
        self.do_remote_invite(self.user_a, self.remote_pro_user, remote_room_id)

        # Public rooms should fail with a 403. Private rooms should succeed, because of
        # the invite
        self.do_remote_join(
            remote_room_id,
            self.user_a,
            expected_code=HTTPStatus.FORBIDDEN if is_public else None,
        )

    @parameterized.expand([("public", True), ("private", False)])
    def test_remote_room_pro_with_pro_invite_second_pro_user_fails_join_with_no_invite(
        self, _: str, is_public: bool
    ) -> None:
        """
        Test that the local PRO server can successfully join a remote PRO server room,
        when appropriate. The first user gets an invite, the second user does not and
        the join fails correctly
        """
        remote_room_id = self.create_remote_room(self.remote_pro_user, "10", is_public)
        assert remote_room_id is not None

        # This should be enough to inject the "fact" we got an invite, and should
        # allow private room joining
        self.do_remote_invite(self.user_a, self.remote_pro_user, remote_room_id)

        # Public rooms should fail with a 403. Private rooms should succeed, because of
        # the invite
        self.do_remote_join(
            remote_room_id,
            self.user_a,
            expected_code=HTTPStatus.FORBIDDEN if is_public else None,
        )
        # Now try and join the room with our second local user, should fail:
        # public room: Because there is no state to access(the first user did not succeed)
        # private room: Because there was no invite
        self.do_remote_join(
            remote_room_id,
            self.user_d,
            expected_code=HTTPStatus.FORBIDDEN,
        )

    @parameterized.expand([("public", True), ("private", False)])
    def test_remote_room_epa_no_invites(self, _: str, is_public: bool) -> None:
        """
        Test that the local server can successfully block a remote EPA server room when
        there are no invites
        """
        remote_room_id = self.create_remote_room(self.remote_epa_user, "10", is_public)
        assert remote_room_id is not None

        # In both cases, this raises. Neither private nor public rooms are allowed.
        # Public, because they are denied without invites, and private because the
        # there was no invite
        self.do_remote_join(
            remote_room_id,
            self.user_a,
            expected_code=HTTPStatus.FORBIDDEN,
        )

        # Try with a different local user, one with no visibility
        # Public rooms should fail. Private rooms should also fail because no invite
        self.do_remote_join(
            remote_room_id,
            self.user_d,
            expected_code=HTTPStatus.FORBIDDEN,
        )

    @parameterized.expand([("public", True), ("private", False)])
    def test_remote_room_epa_with_invites_blocked(
        self, _: str, is_public: bool
    ) -> None:
        """
        Test that the local server can successfully block a remote EPA server room, when
        an invite is blocked from lack of permissions
        """
        remote_room_id = self.create_remote_room(self.remote_epa_user, "10", is_public)
        assert remote_room_id is not None

        self.set_permissions_for_user(
            self.user_a,
            PermissionConfig(defaultSetting=PermissionDefaultSetting.BLOCK_ALL),
        )

        # This should be enough to inject the "fact" we got an invite, and should
        # allow private room joining. However, user "a" has 'block all' permissions so
        # the invite should always fail
        self.do_remote_invite(
            self.user_a,
            self.remote_epa_user,
            remote_room_id,
            expect_code=HTTPStatus.FORBIDDEN,
        )

        # In both cases, this raises. Neither private nor public rooms are allowed.
        # Public, because they are denied without invites, and private because the
        # invite failed above
        self.do_remote_join(
            remote_room_id,
            self.user_a,
            expected_code=HTTPStatus.FORBIDDEN,
        )

    @parameterized.expand([("public", True), ("private", False)])
    def test_remote_room_epa_with_invites_allowed(
        self, _: str, is_public: bool
    ) -> None:
        """
        Test that the local server can successfully join a remote EPA server room, when
        an invite is allowed
        """
        remote_room_id = self.create_remote_room(self.remote_epa_user, "10", is_public)
        assert remote_room_id is not None

        # User 'd' must grant their permission
        self.set_permissions_for_user(
            self.user_d,
            PermissionConfig(
                defaultSetting=PermissionDefaultSetting.BLOCK_ALL,
                userExceptions={self.remote_epa_user: {}},
            ),
        )

        # This should be enough to inject the "fact" we got an invite, and should
        # allow private room joining.
        self.do_remote_invite(
            self.user_d,
            self.remote_epa_user,
            remote_room_id,
            expect_code=HTTPStatus.OK,
        )

        # Public rooms should fail. Private rooms should succeed, but only because of
        # the invite
        self.do_remote_join(
            remote_room_id,
            self.user_d,
            expected_code=HTTPStatus.FORBIDDEN if is_public else None,
        )
