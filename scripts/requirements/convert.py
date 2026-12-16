#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
"""Turns a gematik page (the HTML from gemspec.gematik.de) into the file
generate.py reads.

A specification becomes the markdown Duvet traces: one section per
requirement, its text word for word:

    python3 scripts/requirements/convert.py <spec.html> <source-url> > docs/requirements/<spec>.md

A product sheet (gemProdT, "Produkttypsteckbrief") or provider sheet (gemAnbT,
"Anbietertypsteckbrief") becomes the list of the TI-M requirements it binds:

    python3 scripts/requirements/convert.py <sheet.html> <source-url> > docs/requirements/product-types/<sheet>.toml

Run it again for a new version of a specification; the diff of the markdown
is then the diff of the requirements.
"""

import re
import sys
from html.parser import HTMLParser

REQUIREMENT_ID = re.compile(r"^(A|AF|GS-A|TIP1-A|ML)_\d+(-\d+)?$")
HEADINGS = {"h1", "h2", "h3", "h4", "h5", "h6"}
BLOCKS = {"p", "li", "tr", "pre"}
# Tags that end an open <p> (HTML5's implied end tag); html.parser does not.
CLOSE_P = {"div", "ol", "p", "pre", "table", "ul"}
END_MARK = "[<=]"
# A sheet links every requirement it binds to its specification.
BOUND = re.compile(r'href="[^"]*/gemSpec_TI-M_[^"]*#(A_\d+(?:-\d+)?)"')


def clean(text):
    return re.sub(r"\s+", " ", text.replace(" ", " ")).strip()


class Spec(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.requirements = []
        self.chapter = ""
        self._heading = None  # (id, text parts) while inside a heading
        self._current = None  # the requirement being read
        self._depth = 0  # div depth inside the requirement
        self._open = []  # open block tags inside the requirement
        self._buffer = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if self._current is None:
            if tag in HEADINGS and attrs.get("id"):
                self._heading = (attrs["id"], [])
            if tag == "div" and REQUIREMENT_ID.match(attrs.get("id", "")) and "severity" in attrs:
                self._current = {
                    "id": attrs["id"],
                    "severity": attrs["severity"],
                    "updated": attrs.get("lastupdate", ""),
                    "chapter": self.chapter,
                    "lines": [],
                }
                self._depth = 1
            return
        if tag in CLOSE_P and self._open and self._open[-1] == "p":
            self._open.pop()
            if not self._open:
                self._flush("")
        if tag == "div":
            self._depth += 1
        if tag in BLOCKS:
            self._open.append(tag)
        if tag in {"td", "th"} and self._buffer:
            self._buffer.append(" | ")

    def handle_endtag(self, tag):
        if self._current is None:
            if self._heading and tag in HEADINGS:
                number, parts = self._heading
                text = clean("".join(parts))
                self.chapter = text if text.startswith(number) else f"{number} {text}"
                self._heading = None
            return
        if tag in BLOCKS and self._open and self._open[-1] == tag:
            self._open.pop()
            # A paragraph inside a list item or a table row belongs to that line.
            if not self._open:
                self._flush("- " if tag == "li" else "")
        if tag == "div":
            self._depth -= 1
            if self._depth == 0:
                self._flush("")
                self.requirements.append(self._current)
                self._current = None
                self._open = []

    def handle_data(self, data):
        if self._heading is not None:
            self._heading[1].append(data)
        if self._current is not None:
            self._buffer.append(data)

    def _flush(self, prefix):
        text = clean("".join(self._buffer).replace(END_MARK, ""))
        self._buffer = []
        if text:
            self._current["lines"].append(prefix + text)


def product_type(page, url):
    """The TOML of a product or provider sheet."""
    name = re.search(r"gem(ProdT_[^/]+?_PTV|AnbT_[^/]+?_ATV)_[\d.]+(-\d+)?", url)
    ids = sorted(set(BOUND.findall(page)))
    if not name or not ids:
        sys.exit("not a product or provider sheet that binds TI-M requirements")
    lines = [f'name = "{name.group(0)}"', f'source = "{url}"', "ids = [", *(f'  "{i}",' for i in ids), "]"]
    return "\n".join(lines) + "\n"


def main():
    path, url = sys.argv[1], sys.argv[2]
    with open(path, encoding="utf-8") as source:
        page = source.read()
    if re.search(r"/gem(ProdT|AnbT)_", url):
        sys.stdout.write(product_type(page, url))
        return
    spec = Spec()
    spec.feed(page)
    name = re.search(r"gemSpec_[A-Za-z0-9_-]+?(?=_V\d)", url)
    version = re.search(r"_V(\d+\.\d+\.\d+)", url)
    if not name or not version:
        sys.exit("the URL must name the specification and its version, e.g. …/gemSpec_TI-M_Basis_V1.2.0/")
    out = [
        f"# {name.group(0)} V{version.group(1)}",
        "",
        "> **Wortlaut der gematik, wird wörtlich zitiert.** Code und Tests zitieren die Sätze",
        "> dieser Datei über Duvet. Nichts umformulieren, glätten oder übersetzen: die Datei",
        "> wird von `scripts/requirements/convert.py` aus der veröffentlichten Spezifikation",
        "> erzeugt, siehe [README](../../scripts/requirements/README.md).",
        "",
        f"Quelle: <{url}>",
        "",
    ]
    seen = set()
    for requirement in spec.requirements:
        identifier = requirement["id"]
        if identifier in seen:
            sys.exit(f"{identifier} appears twice")
        seen.add(identifier)
        lines = requirement["lines"]
        heading = re.match(rf"^{re.escape(identifier)} - (.+)$", lines[0]) if lines else None
        if not heading:
            sys.exit(f"{identifier}: no title line")
        out += [
            f"### {identifier}",
            "",
            f"- Titel: {heading.group(1)}",
            f"- Verbindlichkeit: {requirement['severity']}",
            f"- Kapitel: {requirement['chapter']}",
            f"- Stand: {requirement['updated']}",
            "",
        ]
        for line in lines[1:]:
            # A line that started a markdown heading or quote would change the structure.
            out += [line.lstrip("#> ") if not line.startswith("- ") else line, ""]
    sys.stdout.write("\n".join(out))


if __name__ == "__main__":
    main()
