#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
"""Checks that convert.py reads what gematik publishes."""

import convert

# gematik leaves the first <p> open before a nested <p> or <table>; the quoted
# first paragraph must end there.
spec = convert.Spec()
spec.feed(
    '<h3 id="1.1">1.1 X</h3><div id="A_1" severity="MUSS" lastupdate="d">'
    "<p><b>A_1 - T</b></p><p>Satz.<br><p>Tabelle</p>"
    "<table><tr><td>a</td><td>b</td></tr></table></p><ul><li>x</li></ul></div>"
)
lines = spec.requirements[0]["lines"]
assert lines == ["A_1 - T", "Satz.", "Tabelle", "a | b", "- x"], lines

# A product sheet binds what it links, not the specification's version table.
sheet = '<a href="../x/gemSpec_TI-M_Basis_V1.3.0.html#A_2-01">A_2-01</a><a href="../x/gemSpec_OM_V1.html#A_3">A_3</a>'
assert 'ids = [\n  "A_2-01",\n]' in convert.product_type(sheet, "https://x/gemProdT_TI-M_FD_Pro_PTV_1.0.1-2_V1.0.0/")

print("convert.py reads gematik's pages")
