#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
"""Checks that gate.py fails where it must."""

import pathlib

from gate import bound_only, snapshot_problems, summary, untagged_test_citations, without_duplicates

HEAD = "SPECIFICATION: [s](docs/requirements/s.md)\n  SECTION: [A_1](#a-1)\n"
CITED = HEAD + "    TEXT[!MUST,implementation,test]: Der Dienst MUSS.\n"

assert snapshot_problems(CITED, 1) == []
assert snapshot_problems(HEAD + "    TEXT[!MUST,exception]: Der Dienst MUSS.\n", 1) == []
assert snapshot_problems(HEAD + "    TEXT[!MUST]: Der Dienst MUSS.\n", 1) == ["A_1: no implementation and no test"]
assert snapshot_problems(HEAD + "    TEXT[!MUST,implementation]: Der Dienst MUSS.\n", 1) == ["A_1: no test"]
assert snapshot_problems(HEAD + "    TEXT[!MUST,todo,test]: Der Dienst MUSS.\n", 1)
assert snapshot_problems("", 0), "no requirement at all must fail"
UNBOUND = "  SECTION: [A_9](#a-9)\n    TEXT[!MUST]: Der Client MUST.\n"
assert snapshot_problems(bound_only(CITED + UNBOUND, {("s", "a-1")}), 1) == []
assert snapshot_problems(CITED, 2), "a requirement missing from the snapshot must fail"
SHEETS = [
    {"name": "gemProdT_TI-M_FD_Pro_PTV_1.0.2-1", "source": "u", "ids": ["A_1", "A_2"]},
    {"name": "gemAnbT_TI-M_Pro_ATV_1.1.7", "source": "u", "ids": ["A_2", "A_3"]},
]
COUNTED = summary(CITED + "".join(
    f"  SECTION: [A_{i}](#a-{i})\n    TEXT[!MUST,{state}]: b\n" for i, state in ((2, "exception"), (3, "todo"), (4, "todo"))
), SHEETS, {"docs/requirements/s.md": "v"}, "https://page")
ROWS = [[cell.strip() for cell in line.split("|")[1:-1]] for line in COUNTED.split("\n") if line.startswith("| ")]
assert ROWS[-1][:3] == ["**TI-M Pro 1.0.2**", "[Fachdienst PTV 1.0.2-1](u), [Provider ATV 1.1.7](u)", "[s](v)"]
assert "1_implemented-1_open-yellow" in ROWS[-1][3] and ROWS[-1][3].endswith("(https://page)")
REPORT = {
    "annotations": [{"source": ".duvet/requirements/a.toml"}, {"source": "scripts/requirements/generated/a.toml"}],
    "specifications": {"s": {"requirements": [0, 1], "sections": [{"requirements": [0, 1]}, {}]}},
}
CLEAN = without_duplicates(REPORT)["specifications"]["s"]
assert CLEAN == {"requirements": [1], "sections": [{"requirements": [1]}, {"requirements": []}]}

CITATION = ["//= docs/requirements/x.md#a-1", "//# Satz."]
TAGGED = ["//= docs/requirements/x.md#a-1", "//= type=test", "//# Satz."]
SOURCE = pathlib.Path("crates/c/src/lib.rs")
# Code before the test module needs no type=test; a test inside it does.
assert untagged_test_citations(SOURCE, [*CITATION, "#[cfg(test)]", "mod tests {", *CITATION]) == [5]
assert untagged_test_citations(SOURCE, [*CITATION, "#[cfg(test)]", *TAGGED]) == []
# An indented #[cfg(test)] gates one item, not the rest of the file.
assert untagged_test_citations(SOURCE, ["\t#[cfg(test)]", *CITATION]) == []
assert untagged_test_citations(pathlib.Path("crates/c/tests/t.rs"), CITATION) == [1]
PYTHON = ["    ##= docs/requirements/x.md#a-1", "    ##% Satz."]
assert untagged_test_citations(pathlib.Path("tests/test_x.py"), PYTHON, "##=") == [1]
assert untagged_test_citations(pathlib.Path("module/x.py"), PYTHON, "##=") == []

print("gate.py fails where it must")
