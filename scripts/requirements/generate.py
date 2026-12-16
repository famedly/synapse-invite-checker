#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
"""Registers the requirements of docs/requirements/*.md with Duvet that a
sheet of docs/requirements/product-types/ binds.

Duvet only recognises English MUST/SHOULD/MAY, so every requirement is
written out as a TOML file under generated/. scope.toml says which
requirements this repository does not implement (exception) or not yet
(todo); each becomes an [[exception]] or [[TODO]] entry in that file.

    python3 scripts/requirements/generate.py          # write
    python3 scripts/requirements/generate.py --check  # fail if the files are stale
"""

import json
import pathlib
import re
import sys
import tomllib

# The repository it is run in, see README.md.
ROOT = pathlib.Path.cwd()
HERE = ROOT / "scripts" / "requirements"
SPECS = sorted((ROOT / "docs" / "requirements").glob("*.md"))
SHEETS = sorted((ROOT / "docs" / "requirements" / "product-types").glob("*.toml"))
LEVELS = {"MUSS": "MUST", "DARF NICHT": "MUST", "SOLL": "SHOULD", "KANN": "MAY"}


def anchor(identifier):
    """The anchor Duvet gives the heading `### <identifier>`."""
    return re.sub(r"[^a-z0-9-]", "-", identifier.lower())


def requirements(spec):
    """(id, level, quote) of every requirement. Use cases (AF_) describe a
    flow and are not registered; nothing has to cite them."""
    found = []
    sections = re.split(r"^### (\S+)\n", spec.read_text(encoding="utf-8"), flags=re.M)
    for identifier, body in zip(sections[1::2], sections[2::2]):
        if identifier.startswith("AF_"):
            continue
        level = re.search(r"^- Verbindlichkeit: (.+)$", body, flags=re.M)
        text = [line for line in body.split("\n") if line and not line.startswith("- ")]
        if not level or not text:
            sys.exit(f"{identifier}: no Verbindlichkeit or no text")
        if "'''" in text[0]:
            sys.exit(f"{identifier}: the text contains ''' and cannot be quoted")
        found.append((identifier, LEVELS[level.group(1)], text[0]))
    return found


def render():
    files = {}
    bound = {}
    for path in SHEETS:
        sheet = tomllib.loads(path.read_text(encoding="utf-8"))
        bound |= dict.fromkeys(sheet["ids"], sheet["name"])
    for spec in SPECS:
        target = spec.relative_to(ROOT).as_posix()
        for identifier, level, quote in requirements(spec):
            if identifier not in bound:
                continue
            path = HERE / "generated" / spec.stem / f"{anchor(identifier)}.toml"
            files[(spec.stem, identifier)] = (path, quote, (
                f'target = "{target}#{anchor(identifier)}"\n\n'
                f'[[spec]]\nlevel = "{level}"\nquote = \'\'\'\n{quote}\n\'\'\'\n'
            ))

    missing = bound.keys() - {identifier for _, identifier in files}
    if missing:
        sys.exit("\n".join(f"{bound[i]} binds {i}, which is in no file of docs/requirements" for i in sorted(missing)))

    scope = tomllib.loads((HERE / "scope.toml").read_text(encoding="utf-8"))
    seen = set()
    for kind, table in (("exception", "exception"), ("todo", "TODO")):
        for group in scope.get(kind, []):
            for identifier in group["ids"]:
                key = (group["spec"], identifier)
                if key not in files:
                    sys.exit(f"scope.toml: {group['spec']} has no requirement {identifier} that a sheet binds")
                if key in seen:
                    sys.exit(f"scope.toml: {identifier} is listed twice")
                seen.add(key)
                path, quote, text = files[key]
                text += f"\n[[{table}]]\nquote = \'\'\'\n{quote}\n\'\'\'\n"
                if kind == "exception":
                    # A JSON string is a TOML basic string.
                    text += f"reason = {json.dumps(group['reason'], ensure_ascii=False)}\n"
                files[key] = (path, quote, text)
    return {path: text for path, _, text in files.values()}


def main():
    files = render()
    generated = HERE / "generated"
    stale = [p for p in generated.rglob("*.toml") if p not in files] if generated.exists() else []
    if "--check" in sys.argv:
        wrong = [p for p, text in files.items() if not p.exists() or p.read_text(encoding="utf-8") != text]
        if wrong or stale:
            for path in wrong + stale:
                print(f"stale: {path.relative_to(ROOT)}")
            sys.exit("run generate.py")
        return
    for path in stale:
        path.unlink()
    for path, text in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    print(f"{len(files)} requirements registered")


if __name__ == "__main__":
    main()
