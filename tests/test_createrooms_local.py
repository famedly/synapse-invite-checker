# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
from http import HTTPStatus
from typing import Any

from parameterized import parameterized, parameterized_class
from synapse.api.constants import EventTypes, HistoryVisibility, JoinRules
from synapse.server import HomeServer
from synapse.util.clock import Clock
from twisted.internet.testing import MemoryReactor

from tests.base import FederatingModuleApiTestCase
from tests.test_utils import INSURANCE_DOMAIN_IN_LIST_FOR_LOCAL


@parameterized_class(
    ("DEFAULT_ROOM_VERSION",),
    [
        ("9",),
        ("10",),
        ("11",),
        ("12",),
    ],
)
class LocalProModeCreateRoomTest(FederatingModuleApiTestCase):
    """
    These PRO server tests are for room creation process, including invite checking for
    local users and special cases that should be allowed or prevented.
    """

    def prepare(self, reactor: MemoryReactor, clock: Clock, homeserver: HomeServer):
        super().prepare(reactor, clock, homeserver)
        self.pro_user_a = self.register_user("a", "password")
        self.access_token_a = self.login("a", "password")
        self.pro_user_b = self.register_user("b", "password")
        self.access_token_b = self.login("b", "password")
        self.pro_user_c = self.register_user("c", "password")
        self.pro_user_d = self.register_user("d", "password")
        self.access_token_d = self.login("d", "password")

    def default_config(self) -> dict[str, Any]:
        conf = super().default_config()
        assert "modules" in conf, "modules missing from config dict during construction"

        # There should only be a single item in the 'modules' list, since this tests that module
        assert len(conf["modules"]) == 1, "more than one module found in config"

        conf["modules"][0].setdefault("config", {}).update(
            {"default_permissions": {"defaultSetting": "allow all"}}
        )
        conf["server_notices"] = {"system_mxid_localpart": "server", "auto_join": True}
        return conf

    # 'label' as first parameter names the test clearly for failures
    @parameterized.expand([("public", True), ("private", False)])
    def test_create_room(self, label: str, is_public: bool) -> None:
        """Tests room creation with a local user can be created"""
        for invitee in [
            self.pro_user_b,
            self.pro_user_c,
            self.pro_user_d,
        ]:
            room_id = self.create_local_room(
                self.pro_user_a,
                is_public=is_public,
                invitee_list=[invitee],
            )
            assert (
                room_id
            ), f"{label} room from {self.pro_user_a} should be created with invite to: {invitee}"
        for invitee in [
            self.pro_user_a,
            self.pro_user_c,
            self.pro_user_d,
        ]:
            room_id = self.create_local_room(
                self.pro_user_b,
                is_public=is_public,
                invitee_list=[invitee],
            )
            assert (
                room_id
            ), f"{label} room from {self.pro_user_b} should be created with invite to: {invitee}"
        for invitee in [
            self.pro_user_b,
            self.pro_user_c,
            self.pro_user_a,
        ]:
            room_id = self.create_local_room(
                self.pro_user_d,
                is_public=is_public,
                invitee_list=[invitee],
            )
            assert (
                room_id
            ), f"{label} room from {self.pro_user_d} should be created with invite to: {invitee}"

    ##= docs/requirements/gemSpec_TI-M_Basis.md#a-25368-01
    ##= type=test
    ##% Der TI-M Fachdienst MUSS beim Anlegen eines Raumes mittels /createRoom
    ##% sicherstellen, dass der Parameter invite mit maximal einer MXID befüllt ist und
    ##% die Anfrage andernfalls mit HTTP 400 und dem Fehlercode M_FORBIDDEN ablehen.
    @parameterized.expand([("public", True), ("private", False)])
    def test_create_room_with_two_invites_fails(
        self, label: str, is_public: bool
    ) -> None:
        """
        Tests that a room can NOT be created when more than one additional member is
        invited during creation
        """
        for invitee_list in [
            [self.pro_user_b, self.pro_user_c],
            [self.pro_user_d, self.pro_user_c],
        ]:
            room_id = self.create_local_room(
                self.pro_user_a,
                is_public=is_public,
                invitee_list=invitee_list,
            )
            assert (
                room_id is None
            ), f"{label} room should not be created with invites to: {invitee_list}"

        channel = self.make_request(
            "POST",
            "/createRoom",
            {"invite": [self.pro_user_b, self.pro_user_c]},
            access_token=self.map_user_id_to_token[self.pro_user_a],
        )
        assert channel.code == 400, channel.result
        assert channel.json_body["errcode"] == "M_FORBIDDEN"

    def test_create_server_notices_room(self) -> None:
        """
        Test that a server notices room works as expected on pro mode servers
        """
        # send_notice() will automatically create a server notices room and then invite
        # the user it is directed towards. The server notices manager has no method to
        # invite a user during creation of the room
        room_id = self.get_success_or_raise(
            self.hs.get_server_notices_manager().send_notice(
                self.pro_user_d, {"body": "Server Notice message", "msgtype": "m.text"}
            )
        )
        # Retrieving the room_id is a sign that the room was created, the user was
        # invited, and the message was sent
        assert room_id, "Server notices room should have been found"

    ##= docs/requirements/gemSpec_TI-M_Pro.md#a-26515-01
    ##= type=test
    ##% Der TI-M FD MUSS in Räumen mit der Join Rule public sicherstellen, dass diese
    ##% immer mit m.federate=false erzeugt werden.
    @parameterized.expand([("true", True), ("null", None), ("zero", 0)])
    def test_create_public_room_never_federates(self, _: str, federate: Any) -> None:
        """
        Test that a public room gets `m.federate: false`, whatever the client asks for
        """
        room_id = self.create_local_room(
            self.pro_user_a,
            is_public=True,
            override_content={"creation_content": {"m.federate": federate}},
        )
        assert room_id, "Public room should be created"
        create_event = self.helper.get_state(
            room_id, EventTypes.Create, tok=self.access_token_a
        )
        assert create_event["m.federate"] is False

    ##= docs/requirements/gemSpec_TI-M_Pro.md#a-28271
    ##= type=test
    ##% Der TI-M FD MUSS Anfragen am Endpunkt
    ##% /rooms/{roomId}/state/{eventType}/{stateKey} mit HTTP 400 und
    ##% M_INVALID_ROOM_STATE ablehnen wenn die Anfrage die Join Rule im Raum auf
    ##% public setzt.
    @parameterized.expand(
        [
            ("private", False, True),
            ("private_not_federated", False, False),
            ("public", True, False),
        ]
    )
    def test_create_room_then_modify_join_rules(
        self, label: str, is_public: bool, federated: bool
    ) -> None:
        """
        Test that no room can be made public after it was created, whether it federates
        or not
        """
        room_id = self.create_local_room(
            self.pro_user_a,
            is_public=is_public,
            override_content={"creation_content": {"m.federate": federated}},
        )
        assert room_id, f"{label} room should be created"
        body = self.helper.send_state(
            room_id,
            EventTypes.JoinRules,
            {"join_rule": JoinRules.PUBLIC},
            tok=self.access_token_a,
            expect_code=HTTPStatus.BAD_REQUEST,
        )
        assert body["errcode"] == "M_INVALID_ROOM_STATE"

    @parameterized.expand([("private", False), ("public", True)])
    def test_create_room_then_modify_history_visibility(
        self, label: str, is_public: bool
    ) -> None:
        """
        Test that a misbehaving client can not accidentally make their room visible
        after the room was created
        """
        room_id = self.create_local_room(self.pro_user_a, is_public=is_public)
        assert room_id, f"{label} room should be created"
        # Public rooms, by their nature, are not allowed to be federated. Borrow that signal instead of burrowing into
        # state calls
        if is_public:
            expected_code = HTTPStatus.OK
        else:
            expected_code = HTTPStatus.BAD_REQUEST

        self.helper.send_state(
            room_id,
            EventTypes.RoomHistoryVisibility,
            {"history_visibility": HistoryVisibility.WORLD_READABLE},
            tok=self.access_token_a,
            expect_code=expected_code,
        )

    def test_create_room_default_history_visibility_invited(self) -> None:
        """
        Test that rooms are created with history visibility "invited" by default (A_25481),
        but users can override this setting during room creation
        """
        # Test 1: Private room created without explicit history_visibility should default to "invited"
        room_id_private = self.create_local_room(self.pro_user_a, is_public=False)
        assert room_id_private, "Private room should be created"

        # Get the history visibility state event
        state_events = self.helper.get_state(
            room_id_private,
            EventTypes.RoomHistoryVisibility,
            tok=self.access_token_a,
        )
        assert (
            state_events["history_visibility"] == HistoryVisibility.INVITED
        ), "Default history visibility should be 'invited'"

        # Test 2: Public room created without explicit history_visibility should default to "invited"
        room_id_public = self.create_local_room(self.pro_user_a, is_public=True)
        assert room_id_public, "Public room should be created"

        # Get the history visibility state event
        state_events = self.helper.get_state(
            room_id_public,
            EventTypes.RoomHistoryVisibility,
            tok=self.access_token_a,
        )
        assert (
            state_events["history_visibility"] == HistoryVisibility.INVITED
        ), "Default history visibility should be 'invited'"

        # Test 3: User can override history visibility during private room creation
        custom_history_visibility = {
            "type": EventTypes.RoomHistoryVisibility,
            "state_key": "",
            "content": {"history_visibility": HistoryVisibility.SHARED},
        }
        override_content = {"initial_state": [custom_history_visibility]}

        room_id_private_custom = self.create_local_room(
            self.pro_user_a, is_public=False, override_content=override_content
        )
        assert (
            room_id_private_custom
        ), "Private room with custom history visibility should be created"

        # Get the history visibility state event for the custom room
        state_events_custom = self.helper.get_state(
            room_id_private_custom,
            EventTypes.RoomHistoryVisibility,
            tok=self.access_token_a,
        )
        assert (
            state_events_custom["history_visibility"] == HistoryVisibility.SHARED
        ), "Custom history visibility should be respected"

        # Test 4: User can override history visibility during public room creation
        custom_history_visibility = {
            "type": EventTypes.RoomHistoryVisibility,
            "state_key": "",
            "content": {"history_visibility": HistoryVisibility.SHARED},
        }
        override_content = {"initial_state": [custom_history_visibility]}

        room_id_public_custom = self.create_local_room(
            self.pro_user_a, is_public=True, override_content=override_content
        )
        assert (
            room_id_public_custom
        ), "Public room with custom history visibility should be created"

        # Get the history visibility state event for the custom room
        state_events_custom = self.helper.get_state(
            room_id_public_custom,
            EventTypes.RoomHistoryVisibility,
            tok=self.access_token_a,
        )
        assert (
            state_events_custom["history_visibility"] == HistoryVisibility.SHARED
        ), "Custom history visibility should be respected"

    ##= docs/requirements/gemSpec_TI-M_Basis.md#a-28596
    ##= type=test
    ##% Der TI-M Fachdienst MUSS die Verwendung vom Raumtyp
    ##% de.gematik.tim.roomtype.default.v2 verhindern, z. B. indem er entsprechende
    ##% Requests an den Endpunkt /createRoom mit einer HTTP 400 Response ablehnt.
    def test_create_room_with_v2_room_type_rejected(self) -> None:
        channel = self.make_request(
            "POST",
            "/createRoom",
            {"creation_content": {"type": "de.gematik.tim.roomtype.default.v2"}},
            access_token=self.access_token_a,
        )
        assert channel.code == HTTPStatus.BAD_REQUEST, channel.result
        assert "roomtype.default.v2" in channel.json_body["error"]


@parameterized_class(
    ("DEFAULT_ROOM_VERSION",),
    [
        ("9",),
        ("10",),
        ("11",),
        ("12",),
    ],
)
class LocalEpaModeCreateRoomTest(FederatingModuleApiTestCase):
    """
    These EPA server tests are for room creation process, including invite checking for
    local users and special cases that should be allowed or prevented.
    """

    server_name_for_this_server = INSURANCE_DOMAIN_IN_LIST_FOR_LOCAL

    def prepare(self, reactor: MemoryReactor, clock: Clock, homeserver: HomeServer):
        super().prepare(reactor, clock, homeserver)
        self.epa_user_d = self.register_user("d", "password")
        self.access_token = self.login("d", "password")

        self.epa_user_e = self.register_user("e", "password")
        self.epa_user_f = self.register_user("f", "password")

    def default_config(self) -> dict[str, Any]:
        conf = super().default_config()
        assert "modules" in conf, "modules missing from config dict during construction"

        # There should only be a single item in the 'modules' list, since this tests that module
        assert len(conf["modules"]) == 1, "more than one module found in config"

        conf["modules"][0].setdefault("config", {}).update({"tim-type": "epa"})
        conf["modules"][0].setdefault("config", {}).update(
            {"default_permissions": {"defaultSetting": "allow all"}}
        )
        conf["server_notices"] = {"system_mxid_localpart": "server", "auto_join": True}
        return conf

    @parameterized.expand([("public", True), ("private", False)])
    def test_create_room_fails(self, label: str, is_public: bool) -> None:
        """Tests room creation with a local user will be denied"""
        for invitee in [
            self.epa_user_e,
            self.epa_user_f,
        ]:
            room_id = self.create_local_room(
                self.epa_user_d,
                is_public=is_public,
                invitee_list=[invitee],
            )
            assert (
                room_id is None
            ), f"{label} room should not be created with invite to: {invitee}"

    @parameterized.expand([("public", True), ("private", False)])
    def test_create_room_with_two_invites_fails(
        self, label: str, is_public: bool
    ) -> None:
        """
        Tests that a room can NOT be created when more than one additional member is
        invited during creation
        """
        invitee_list = [self.epa_user_e, self.epa_user_f]
        room_id = self.create_local_room(
            self.epa_user_d,
            is_public=is_public,
            invitee_list=invitee_list,
        )
        assert (
            room_id is None
        ), f"{label} room should not be created with invites to: {invitee_list}"

    @parameterized.expand(
        [
            (JoinRules.PUBLIC,),
            (JoinRules.KNOCK,),
            (JoinRules.RESTRICTED,),
            (JoinRules.KNOCK_RESTRICTED,),
        ]
    )
    def test_create_room_with_modified_join_rules(self, join_rule: str) -> None:
        """
        Test that a misbehaving insurance client can not set forbidden join rules
        during room creation
        """
        join_rule_event = {
            "type": EventTypes.JoinRules,
            "state_key": "",
            "content": {"join_rule": join_rule},
        }
        initial_state = {"initial_state": [join_rule_event]}

        room_id = self.create_local_room(
            self.epa_user_d, is_public=False, override_content=initial_state
        )
        assert (
            room_id is None
        ), f"Room with join_rule '{join_rule}' should NOT have been created"

    def test_create_room_with_modified_history_visibility(self) -> None:
        """
        Test that a misbehaving insurance client can not accidentally make their room visible
        """
        history_visibility = {
            "type": EventTypes.RoomHistoryVisibility,
            "state_key": "",
            "content": {"history_visibility": HistoryVisibility.WORLD_READABLE},
        }
        initial_state = {"initial_state": [history_visibility]}

        room_id = self.create_local_room(
            self.epa_user_d, is_public=False, override_content=initial_state
        )
        # Without the blocking put in place, this fails for private rooms
        assert room_id is None, "Private room should NOT have been created"

    @parameterized.expand(
        [
            ("public", JoinRules.PUBLIC),
            ("knock", JoinRules.KNOCK),
            ("restricted", JoinRules.RESTRICTED),
            ("knock_restricted", JoinRules.KNOCK_RESTRICTED),
        ]
    )
    def test_create_room_then_modify_join_rules(
        self, label: str, join_rule: str
    ) -> None:
        """
        Test that a misbehaving insurance client can not set forbidden join rules
        after room was created
        """
        room_id = self.create_local_room(self.epa_user_d, is_public=False)
        assert room_id, "Private room should be created"
        # This should be BAD_REQUEST
        self.helper.send_state(
            room_id,
            EventTypes.JoinRules,
            {"join_rule": join_rule},
            tok=self.access_token,
            expect_code=HTTPStatus.BAD_REQUEST,
        )

    def test_create_room_then_modify_history_visibility(self) -> None:
        """
        Test that a misbehaving insurance client can not accidentally make their room
        world_readable after room was created. Expects 400 M_INVALID_ROOM_STATE.
        """
        room_id = self.create_local_room(self.epa_user_d, is_public=False)
        assert room_id, "Private room should be created"
        # This should be BAD_REQUEST
        self.helper.send_state(
            room_id,
            EventTypes.RoomHistoryVisibility,
            {"history_visibility": HistoryVisibility.WORLD_READABLE},
            tok=self.access_token,
            expect_code=HTTPStatus.BAD_REQUEST,
        )

    ##= docs/requirements/gemSpec_TI-M_ePA.md#a-25996-01
    ##= type=test
    ##% Der TI-M Fachdienst ePA MUSS Anfragen an den Endpunkten /createRoom,
    ##% /rooms/{roomId}/state/{eventType}/{stateKey} und /directory/list/room/{roomId}
    ##% mit HTTP 400 und M_INVALID_ROOM_STATE ablehnen wenn im resultierenden Raum eine
    ##% oder mehrere der folgenden Einstellungen zutreffen würden:
    @parameterized.expand(
        [
            (EventTypes.JoinRules, "join_rule", JoinRules.PUBLIC),
            (EventTypes.JoinRules, "join_rule", JoinRules.KNOCK),
            (EventTypes.JoinRules, "join_rule", JoinRules.RESTRICTED),
            (EventTypes.JoinRules, "join_rule", JoinRules.KNOCK_RESTRICTED),
            (
                EventTypes.RoomHistoryVisibility,
                "history_visibility",
                HistoryVisibility.WORLD_READABLE,
            ),
        ]
    )
    def test_public_settings_are_invalid_room_state(
        self, event_type: str, key: str, value: str
    ) -> None:
        room_id = self.create_local_room(self.epa_user_d, is_public=False)
        event = {"type": event_type, "state_key": "", "content": {key: value}}

        for method, path, content in (
            ("POST", "createRoom", {"initial_state": [event]}),
            ("PUT", f"rooms/{room_id}/state/{event_type}/", event["content"]),
        ):
            channel = self.make_request(
                method,
                f"/_matrix/client/v3/{path}",
                content,
                access_token=self.access_token,
            )
            assert channel.code == HTTPStatus.BAD_REQUEST, channel.result
            assert channel.json_body["errcode"] == "M_INVALID_ROOM_STATE"

    def test_create_server_notices_room(self) -> None:
        """
        Test that a server notices room ignores epa restriction rules. This is important
        because server notice rooms are created by a "fake" user on the local server and
        inviting another local server user is supposed to be forbidden. The server
        notice user is considered a system admin account and is therefor exempt from
        this restriction
        """
        # send_notice() will automatically create a server notices room and then invite
        # the user it is directed towards. The server notices manager has no method to
        # invite a user during creation of the room
        room_id = self.get_success_or_raise(
            self.hs.get_server_notices_manager().send_notice(
                self.epa_user_d, {"body": "Server Notice message", "msgtype": "m.text"}
            )
        )
        # Retrieving the room_id is a sign that the room was created, the user was
        # invited, and the message was sent
        assert room_id, "Server notices room should have been found"

    def test_create_room_default_history_visibility_invited(self) -> None:
        """
        Test that rooms are created with history visibility "invited" by default (A_25481),
        but users can override this setting during room creation
        """
        # Test 1: Room created without explicit history_visibility should default to "invited"
        room_id = self.create_local_room(self.epa_user_d, is_public=False)
        assert room_id, "Room should be created"

        # Get the history visibility state event
        state_events = self.helper.get_state(
            room_id,
            EventTypes.RoomHistoryVisibility,
            tok=self.access_token,
        )
        assert (
            state_events["history_visibility"] == HistoryVisibility.INVITED
        ), "Default history visibility should be 'invited'"

        # Test 2: User can override history visibility during room creation
        custom_history_visibility = {
            "type": EventTypes.RoomHistoryVisibility,
            "state_key": "",
            "content": {"history_visibility": HistoryVisibility.SHARED},
        }
        override_content = {"initial_state": [custom_history_visibility]}

        room_id_custom = self.create_local_room(
            self.epa_user_d, is_public=False, override_content=override_content
        )
        assert room_id_custom, "Room with custom history visibility should be created"

        # Get the history visibility state event for the custom room
        state_events_custom = self.helper.get_state(
            room_id_custom,
            EventTypes.RoomHistoryVisibility,
            tok=self.access_token,
        )
        assert (
            state_events_custom["history_visibility"] == HistoryVisibility.SHARED
        ), "Custom history visibility should be respected"

    ##= docs/requirements/gemSpec_TI-M_Basis.md#a-28596
    ##= type=test
    ##% Der TI-M Fachdienst MUSS die Verwendung vom Raumtyp
    ##% de.gematik.tim.roomtype.default.v2 verhindern, z. B. indem er entsprechende
    ##% Requests an den Endpunkt /createRoom mit einer HTTP 400 Response ablehnt.
    def test_create_room_with_v2_room_type_rejected(self) -> None:
        channel = self.make_request(
            "POST",
            "/createRoom",
            {"creation_content": {"type": "de.gematik.tim.roomtype.default.v2"}},
            access_token=self.access_token,
        )
        assert channel.code == HTTPStatus.BAD_REQUEST, channel.result
        assert "roomtype.default.v2" in channel.json_body["error"]
