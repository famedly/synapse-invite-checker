# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
from dataclasses import dataclass, field

from synapse_invite_checker.types import DefaultPermissionConfig, TimType


@dataclass
class InsuredOnlyRoomScanConfig:
    grace_period_ms: int = 0
    invites_grace_period_ms: int = 0
    enabled: bool = False


@dataclass
class StateOnlyRoomPurgeConfig:
    grace_period_ms: int = 0
    enabled: bool = False


@dataclass
class InviteCheckerConfig:
    default_permissions: DefaultPermissionConfig
    title: str = "Invite Checker module by Famedly"
    description: str = "Invite Checker module by Famedly"
    contact: str = "info@famedly.com"
    federation_list_url: str = ""
    federation_list_client_cert: str = ""
    federation_list_require_mtls: bool = True
    federation_list_token_path: str = ""
    gematik_ca_baseurl: str = ""
    gematik_trust_anchor_path: str = ""
    gematik_ocsp_url: str = ""
    tim_type: TimType = TimType.PRO
    allowed_room_versions: list[str] = field(default_factory=list)
    room_scan_run_interval_ms: int = 0
    insured_room_scan_options: InsuredOnlyRoomScanConfig = field(
        default_factory=InsuredOnlyRoomScanConfig
    )
    state_only_room_purge_options: StateOnlyRoomPurgeConfig = field(
        default_factory=StateOnlyRoomPurgeConfig
    )
    override_public_room_federation: bool = True
    prohibit_world_readable_rooms: bool = False
    block_invites_into_dms: bool = True
    limit_reactions: bool = True
    redaction_max_age_ms: int = 24 * 60 * 60 * 1000
    disable_epa_communication: bool = False
