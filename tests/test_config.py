# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
import re
from datetime import timedelta
from typing import Any, ClassVar
from unittest import TestCase

import pytest
from parameterized import parameterized
from synapse.config import ConfigError

from synapse_invite_checker import InviteChecker
from synapse_invite_checker.types import DefaultPermissionConfig, TimType
from tests.base import (
    TEST_CLIENT_CERT,
    TEST_OCSP_URL,
    TEST_TRUST_ANCHOR,
)


class ConfigParsingTestCase(TestCase):
    """
    Test that parsing the config can generate Exceptions.

    We start with a basic configuration, and copy it for each test. That is then
    modified to generate the Exceptions.

    An empty string was chosen to represent a 'falsy' value, but removing the
    key has the same effect. May use either interchangeably
    """

    config: ClassVar[dict[str, Any]] = {
        "tim-type": "pro",
        "federation_list_url": "https://localhost:8080",
        "federation_list_client_cert": TEST_CLIENT_CERT,
        "gematik_ca_baseurl": "https://download-ref.tsl.ti-dienste.de/",
        "gematik_trust_anchor_path": TEST_TRUST_ANCHOR,
        "gematik_ocsp_url": TEST_OCSP_URL,
        "allowed_room_versions": ["9", "10"],
    }

    def test_tim_type_is_not_case_sensitive(self) -> None:
        test_config = self.config.copy()
        test_config.update({"tim-type": "ePA"})
        assert InviteChecker.parse_config(test_config).tim_type == TimType.EPA

    def test_incorrect_tim_type_raises(self) -> None:
        test_config = self.config.copy()
        test_config.update({"tim-type": "fake"})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

    @parameterized.expand([("pro", False), ("epa", True)])
    def test_room_scan_defaults(self, tim_type: str, insured_scan: bool) -> None:
        config = InviteChecker.parse_config({**self.config, "tim-type": tim_type})
        assert config.state_only_room_purge_options.enabled
        assert config.insured_room_scan_options.enabled is insured_scan

    def test_missing_fed_list_or_gematik_ca_url_raises(self) -> None:
        test_config = self.config.copy()
        test_config.update({"federation_list_url": ""})
        with pytest.raises(Exception, match="Incomplete federation list config"):
            InviteChecker.parse_config(test_config)

        test_config = self.config.copy()
        test_config.update({"gematik_ca_baseurl": ""})
        with pytest.raises(Exception, match="Incomplete federation list config"):
            InviteChecker.parse_config(test_config)

    @parameterized.expand(
        [("tim_version", "1.1"), ("inactive_room_scan", {"enabled": True})]
    )
    def test_removed_setting_raises(self, key: str, value: Any) -> None:
        """Ignoring it would silently replace the rules of TI-M 1.1"""
        with pytest.raises(ConfigError, match=key):
            InviteChecker.parse_config({**self.config, key: value})

    @parameterized.expand([("gematik_trust_anchor_path",), ("gematik_ocsp_url",)])
    def test_missing_signature_check_config_raises(self, key: str) -> None:
        with pytest.raises(ConfigError, match=key):
            InviteChecker.parse_config({**self.config, key: ""})

    def test_state_only_room_grace_period(self) -> None:
        config = InviteChecker.parse_config(self.config)
        assert (
            config.state_only_room_purge_options.grace_period_ms
            == 14 * 24 * 60 * 60 * 1000
        )

    def test_missing_fed_list_client_certs_raises(self) -> None:
        """
        Test that missing client certs for the Federation List raises an exception
        when using HTTPS with default mTLS settings (required)
        """
        test_config = self.config.copy()
        test_config.update({"federation_list_client_cert": ""})
        with pytest.raises(
            Exception,
            match=re.escape(
                "Federation list config requires an mtls (PEM) cert for https connections when mTLS is required"
            ),
        ):
            InviteChecker.parse_config(test_config)

    def test_missing_fed_list_client_certs_with_mtls_disabled(self) -> None:
        """
        Test that missing client certs for the Federation List is accepted
        when using HTTPS but mTLS is disabled
        """
        test_config = self.config.copy()
        test_config.update(
            {
                "federation_list_client_cert": "",
                "federation_list_require_mtls": False,
            }
        )
        # Should not raise an exception
        assert InviteChecker.parse_config(test_config)

    def test_federation_list_require_mtls_defaults_to_true(self) -> None:
        """
        Test that federation_list_require_mtls defaults to True for backward compatibility
        """
        test_config = self.config.copy()
        config = InviteChecker.parse_config(test_config)
        assert (
            config.federation_list_require_mtls
        ), "federation_list_require_mtls should default to True"

    def test_missing_fed_list_client_certs_is_accepted_if_fed_scheme_is_http(
        self,
    ) -> None:
        """
        'federation_list_url' must be 'http' if Federation List Client certs are missing.
        """
        test_config = self.config.copy()
        test_config.update(
            {
                "federation_list_client_cert": "",
                "federation_list_url": "http://localhost:8080",
            }
        )

        assert InviteChecker.parse_config(test_config), "Exception maybe?"

    def test_allowed_room_versions_is_not_a_list(self) -> None:
        test_config = self.config.copy()

        assert InviteChecker.parse_config(test_config)

        # Nope, not a list
        test_config.update({"allowed_room_versions": "9"})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

        # Nope, not a list
        test_config.update({"allowed_room_versions": "{9}"})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

        # Nope, not a recognized list
        test_config.update({"allowed_room_versions": "9, 10"})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

        # Nope, not a list
        test_config.update({"allowed_room_versions": "9 10"})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

        # This one is okay, these are integers and can be coerced into strings
        test_config.update({"allowed_room_versions": [9, 10]})
        assert InviteChecker.parse_config(test_config)

        # This is allowed
        test_config.update({"allowed_room_versions": ["8"]})
        assert InviteChecker.parse_config(test_config)

    ##= docs/requirements/gemSpec_TI-M_ePA.md#a-26349
    ##= type=test
    ##% Der TI-M Fachdienst MUSS das Intervall für die periodische Entfernung von
    ##% lokalen Nutzern aus Räumen, in denen sich nur Versicherte befinden,
    ##% konfigurierbar gestalten.
    def test_room_scan_interval_is_configurable(self) -> None:
        config = InviteChecker.parse_config(
            {**self.config, "room_scan_run_interval": "2h"}
        )
        assert (
            config.room_scan_run_interval_ms
            == timedelta(hours=2).total_seconds() * 1000
        )

    def test_parse_duration_parameters(self) -> None:
        test_config = self.config.copy()
        test_config.update({"room_scan_run_interval": "bad value"})
        # After Synapse release 1.124.0, this became a TypeError
        with pytest.raises((ValueError, TypeError)):
            InviteChecker.parse_config(test_config)

        test_config = self.config.copy()
        # Specifically use a word that has a final letter that matches one recognized
        # by parse_duration()
        test_config.update({"room_scan_run_interval": "why"})
        with pytest.raises(
            ValueError, match=re.escape("invalid literal for int() with base 10: 'wh'")
        ):
            InviteChecker.parse_config(test_config)

    def test_dict_unexpectedly_is_something_else_raises(self) -> None:
        test_config = self.config.copy()
        # Shouldn't work if set to a string
        test_config.update({"insured_only_room_scan": "bad value"})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

        # Shouldn't work if set to a list of strings
        test_config.update({"insured_only_room_scan": ["what", "is", "a", "list?"]})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

        test_config = self.config.copy()
        # Shouldn't work if set to a string
        test_config.update({"state_only_room_purge": "not a dict"})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

        # Shouldn't work if set to a list of strings
        test_config.update(
            {
                "state_only_room_purge": [
                    "lists",
                    "are",
                    "never",
                    "good",
                    "before",
                    "weekends",
                ]
            }
        )
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

    def test_public_room_override_defaults_to_true(self) -> None:
        test_config = self.config.copy()
        config = InviteChecker.parse_config(test_config)
        assert (
            config.override_public_room_federation
        ), "`override_public_room_federation` should default to 'True'"

    def test_public_room_override_can_be_disabled(self) -> None:
        test_config = self.config.copy()
        test_config.update({"override_public_room_federation": False})
        config = InviteChecker.parse_config(test_config)
        assert (
            config.override_public_room_federation is False
        ), "`override_public_room_federation` should be `False`'"

    def test_public_room_override_raises(self) -> None:
        test_config = self.config.copy()
        # Although a boolean is an int, an int is not a boolean
        test_config.update({"override_public_room_federation": "0"})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

        # No silly strings. Shame, really....
        test_config = self.config.copy()
        test_config.update({"override_public_room_federation": "nope"})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

    def test_prohibit_world_readable_rooms_override_defaults_to_false(self) -> None:
        test_config = self.config.copy()
        config = InviteChecker.parse_config(test_config)
        assert (
            config.prohibit_world_readable_rooms is False
        ), "`prohibit_world_readable_rooms` should default to 'False'"

    def test_prohibit_world_readable_rooms_override_can_be_enabled(self) -> None:
        test_config = self.config.copy()
        test_config.update({"prohibit_world_readable_rooms": True})
        config = InviteChecker.parse_config(test_config)
        assert (
            config.prohibit_world_readable_rooms is True
        ), "`prohibit_world_readable_rooms` should be `True`'"

    def test_prohibit_world_readable_rooms_override_raises(self) -> None:
        test_config = self.config.copy()
        # Although a boolean is an int, an int is not a boolean
        test_config.update({"prohibit_world_readable_rooms": "1"})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

        # No silly strings. Shame, really....
        test_config = self.config.copy()
        test_config.update({"prohibit_world_readable_rooms": "hi_mom!"})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

    def test_federation_list_require_mtls_raises_for_non_boolean(self) -> None:
        """Verify that non-boolean values for federation_list_require_mtls raise ConfigError"""
        test_config = self.config.copy()
        # String that's not a boolean
        test_config.update({"federation_list_require_mtls": "maybe"})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

        # Integer is not a boolean
        test_config = self.config.copy()
        test_config.update({"federation_list_require_mtls": 1})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

    def test_invalid_url_scheme_raises(self) -> None:
        """The federation list comes over http or https, nothing else"""
        for url in ("ftp://localhost:8080", "ws://localhost", "file:///etc/passwd"):
            with pytest.raises(ConfigError, match="must be an http or https URL"):
                InviteChecker.parse_config({**self.config, "federation_list_url": url})

    def test_mtls_policy_creator_for_netloc_bytes_hostname(self) -> None:
        """
        Test that creatorForNetloc correctly handles bytes hostname by encoding url.hostname to UTF-8
        """
        from synapse_invite_checker.config import InviteCheckerConfig
        from synapse_invite_checker.invite_checker import MtlsPolicy

        # Create a config with valid URL
        config = InviteCheckerConfig(DefaultPermissionConfig())
        config.federation_list_url = "https://example.com:8443"
        config.federation_list_client_cert = TEST_CLIENT_CERT

        policy = MtlsPolicy(config)

        # Test with matching bytes hostname (that corresponds to the encoded url.hostname) and port
        options = policy.creatorForNetloc(b"example.com", 8443)
        assert options == policy.options

        # Test with non-matching bytes hostname
        with pytest.raises(Exception, match="Invalid connection attempt"):
            policy.creatorForNetloc(b"other.com", 8443)

        # Test with invalid bytes hostname
        invalid_bytes = b"\xff\xfe\xfd\xfc"  # Not valid UTF-8
        with pytest.raises(Exception, match="Invalid connection attempt"):
            policy.creatorForNetloc(invalid_bytes, 8443)

    def test_mtls_policy_defaults_to_the_https_port(self) -> None:
        """A federation list URL without a port means port 443"""
        from synapse_invite_checker.config import InviteCheckerConfig
        from synapse_invite_checker.invite_checker import MtlsPolicy

        config = InviteCheckerConfig(DefaultPermissionConfig())
        config.federation_list_url = "https://example.com/v1/federation-list"
        config.federation_list_client_cert = TEST_CLIENT_CERT

        policy = MtlsPolicy(config)

        assert policy.creatorForNetloc(b"example.com", 443) == policy.options
        with pytest.raises(Exception, match="Invalid connection attempt"):
            policy.creatorForNetloc(b"example.com", 8443)

    def test_disable_epa_communication_defaults_to_false(self) -> None:
        config = InviteChecker.parse_config(self.config)
        assert (
            config.disable_epa_communication is False
        ), "`disable_epa_communication` should default to False"

    def test_disable_epa_communication_can_be_enabled(self) -> None:
        test_config = self.config.copy()
        test_config.update({"disable_epa_communication": True})
        config = InviteChecker.parse_config(test_config)
        assert (
            config.disable_epa_communication is True
        ), "`disable_epa_communication` should be True when set"

    def test_disable_epa_communication_rejects_non_bool(self) -> None:
        for bad_value in ("true", 1, "yes"):
            test_config = self.config.copy()
            test_config.update({"disable_epa_communication": bad_value})
            with pytest.raises(ConfigError):
                InviteChecker.parse_config(test_config)

    def test_unexpected_non_booleans(self) -> None:
        test_config = self.config.copy()
        # Although a boolean is an int, an int is not a boolean
        test_config.update({"limit_reactions": "1"})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

        test_config = self.config.copy()
        # Although a boolean is an int, an int is not a boolean
        test_config.update({"limit_reactions": 1})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)
        test_config = self.config.copy()

        # Although a boolean is an int, an int is not a boolean
        test_config.update({"limit_reactions": "hi mom!"})
        with pytest.raises(ConfigError):
            InviteChecker.parse_config(test_config)

    @parameterized.expand(
        [
            ({"state_only_room_purge": {"enabled": "false"}},),
            ({"block_invites_into_dms": "false"},),
        ]
    )
    def test_quoted_false_raises(self, setting: dict[str, Any]) -> None:
        """It would count as true"""
        with pytest.raises(ConfigError, match="must be a boolean"):
            InviteChecker.parse_config({**self.config, **setting})
