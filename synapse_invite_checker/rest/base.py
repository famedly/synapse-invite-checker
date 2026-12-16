# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
import re


def invite_checker_pattern(root_prefix: str, path_regex: str):
    path = path_regex.removeprefix("/")
    root = root_prefix.removesuffix("/")
    raw_regex = f"^{root}/{path}"

    # The root of the prefix answers with and without the slash gematik's schema has
    if raw_regex.endswith("/$"):
        raw_regex = raw_regex.removesuffix("/$") + "/?$"

    return [re.compile(raw_regex)]
