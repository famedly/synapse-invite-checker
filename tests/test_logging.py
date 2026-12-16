# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
from typing import Any

from synapse.module_api import errors
from synapse.server import HomeServer
from synapse.util.clock import Clock
from twisted.internet.testing import MemoryReactor

from tests.base import FederatingModuleApiTestCase
from tests.test_utils import (
    INSURANCE_DOMAIN_IN_LIST,
    INSURANCE_DOMAIN_IN_LIST_FOR_LOCAL,
)


class LoggingTestCase(FederatingModuleApiTestCase):
    """The localpart of an insured user's MXID is their KVNR (A_25706-01)"""

    server_name_for_this_server = INSURANCE_DOMAIN_IN_LIST_FOR_LOCAL

    def default_config(self) -> dict[str, Any]:
        conf = super().default_config()
        conf["modules"][0]["config"]["tim-type"] = "epa"
        return conf

    def prepare(
        self, reactor: MemoryReactor, clock: Clock, homeserver: HomeServer
    ) -> None:
        super().prepare(reactor, clock, homeserver)
        self.user = self.register_user("x110000001", "password")
        self.login("x110000001", "password")

    ##= docs/requirements/gemSpec_TI-M_Basis.md#a-25317
    ##= type=test
    ##% Falls im TI-M FD eine Protokollierung zum Zwecke der Fehler- bzw.
    ##% Störungsbehebung erfolgt, MUSS der Fachdienst unter Berücksichtigung des Art. 25
    ##% Abs. 2 DSGVO sicherstellen, dass in den Protokolldaten entsprechend dem
    ##% Datenschutzgrundsatz nach Art. 5 DSGVO nur personenbezogene Daten in der Art und
    ##% dem Umfang enthalten sind, wie sie zur Behebung erforderlich sind und dass die
    ##% erzeugten Protokolldaten im Fachdienst nach der Behebung unverzüglich gelöscht
    ##% werden. Sofern andere gesetzliche Grundlagen wie §331 SGB V nicht überwiegen,
    ##% sind hierzu nur anonymisierte Daten zu protokollieren.
    def test_no_mxid_above_debug(self) -> None:
        room_id = self.create_local_room(self.user, is_public=False)
        assert room_id is not None
        checker = self.inv_checker
        remote = f"@x110000002:{INSURANCE_DOMAIN_IN_LIST}"

        with self.assertLogs("synapse_invite_checker", "INFO") as logs:
            # Between insured users, and to somebody who does not exist
            for inviter, invitee in (
                (self.user, remote),
                (remote, self.user),
                (
                    "@doctor:timo.staging.famedly.de",
                    f"@x110000003:{self.server_name_for_this_server}",
                ),
            ):
                assert (
                    self.get_success_or_raise(
                        checker.user_may_invite(inviter, invitee, room_id)
                    )
                    == errors.Codes.FORBIDDEN
                )
            # A join nobody was invited to
            self.get_success_or_raise(
                checker.user_may_join_room(self.user, "!other:cirosec.de", True)
            )
            # Permissions that can not be read
            self.get_success_or_raise(
                self.module_api.account_data_manager.put_global(
                    self.user,
                    checker.permissions_handler.permission_event_type().value,
                    {"defaultSetting": self.user},
                )
            )
            self.get_success_or_raise(
                checker.permissions_handler.get_permissions(self.user)
            )
            self.get_success_or_raise(checker.kick_all_local_users(room_id))

        output = "\n".join(logs.output)
        for expected in ("insured users", "non-existent", "join", "broken", "Kicking"):
            assert expected in output
        assert "x11000000" not in output
