#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
"""Fails unless every requirement is accounted for.

Run after `duvet report`. A requirement passes when it is cited by code and
by a test, or scope.toml lists it as an exception or a todo. An annotation in
test code must say `type=test`: without it Duvet counts the test as the
implementation. gate_test.py checks the gate itself.

It also writes the table of products with their counts into README.md; with
`--ci` it fails instead when they are stale. In Duvet's HTML report it removes
the requirements Duvet counts twice, so page and README show the same counts.

Like generate.py it works on the repository it is run in, see README.md.
"""

import json
import pathlib
import re
import sys
import tomllib

ROOT = pathlib.Path.cwd()
HERE = ROOT / "scripts" / "requirements"
README = ROOT / "README.md"
START, END = "<!-- requirements:start -->", "<!-- requirements:end -->"


def bound_only(snapshot, registered):
    """The snapshot without the requirements generate.py did not register: Duvet
    also takes an English MUST in a requirement that no sheet binds."""
    kept = []
    spec = section = ""
    for line in snapshot.split("\n"):
        title = re.match(r"SPECIFICATION: \[.+?\]\(docs/requirements/(.+?)\.md\)", line)
        heading = re.match(r"\s*SECTION: \[.+?\]\(#(.+?)\)", line)
        if title:
            spec = title.group(1)
        if heading:
            section = heading.group(1)
        if not re.match(r"\s*TEXT\[", line) or (spec, section) in registered:
            kept.append(line)
    return "\n".join(kept)


def snapshot_problems(snapshot, registered):
    """What is wrong with the requirements in Duvet's snapshot, of which
    generate.py registered `registered`."""
    problems = []
    section = ""
    found = 0
    for line in snapshot.split("\n"):
        heading = re.match(r"\s*SECTION: \[(.+?)\]", line)
        if heading:
            section = heading.group(1)
        text = re.match(r"\s*TEXT\[(.*?)\]", line)
        if not text:
            continue
        found += 1
        kinds = set(text.group(1).split(","))
        if kinds & {"exception", "todo"}:
            if kinds & {"implementation", "test"}:
                problems.append(f"{section}: cited by code or a test and listed in scope.toml")
        elif not {"implementation", "test"} <= kinds:
            missing = {"implementation", "test"} - kinds
            problems.append(f"{section}: no {' and no '.join(sorted(missing))}")
    # Nothing matched would pass silently, e.g. after Duvet changed its format.
    if found == 0 or found != registered:
        problems.append(f"the snapshot has {found} requirement(s), generated/ registers {registered}")
    return problems


def without_duplicates(report):
    """Duvet's report data without the requirements it extracted itself (German
    text that names an English MUST or SHOULD): generate.py registers those too."""
    own = {i for i, a in enumerate(report["annotations"]) if a["source"].startswith(".duvet/")}
    for spec in report["specifications"].values():
        for part in (spec, *spec["sections"]):
            part["requirements"] = [i for i in part.get("requirements", []) if i not in own]
    return report


def clean_page(registered):
    """Rewrites the data in report.html; returns what is wrong with it."""
    path = ROOT / ".duvet" / "reports" / "report.html"
    start, end = '<script type="application/json" id=result>', "</script>"
    before, rest = path.read_text(encoding="utf-8").split(start, 1)
    data, after = rest.split(end, 1)
    report = without_duplicates(json.loads(data))
    # No "</" in the data, or it could end the script element.
    data = json.dumps(report, ensure_ascii=False).replace("</", "<\\/")
    path.write_text(before + start + data + end + after, encoding="utf-8")
    shown = sum(len(spec["requirements"]) for spec in report["specifications"].values())
    return [] if shown == registered else [f"report.html shows {shown} requirement(s), generated/ registers {registered}"]


def summary(snapshot, sheets, sources, page):
    """The README block: per product its sheets, its specifications (`sources`:
    file to URL) and a badge with what is implemented and open, linked to the
    published report `page`."""
    states = {}
    specs = {}
    for line in snapshot.split("\n"):
        title = re.match(r"SPECIFICATION: \[(.+?)\]\((.+?)\)", line)
        if title:
            spec = f"[{title.group(1)}]({sources[title.group(2)]})"
        section = re.match(r"\s*SECTION: \[(.+?)\]", line)
        if section:
            identifier = section.group(1)
        text = re.match(r"\s*TEXT\[(.*?)\]", line)
        if text:
            kinds = text.group(1).split(",")
            states[identifier] = next((k for k in ("exception", "todo") if k in kinds), "implementation")
            specs[identifier] = spec

    def badge(ids):
        found = [states[i] for i in ids]
        done, todo = found.count("implementation"), found.count("todo")
        colour = "yellow" if todo else "brightgreen"
        return (
            f"[![{done} implemented, {todo} open]"
            f"(https://img.shields.io/badge/{done}_implemented-{todo}_open-{colour})]({page})"
        )

    products = {}
    for sheet in sheets:
        product, version = re.fullmatch(r"gem(?:ProdT|AnbT)_TI-M_(.+)_([AP]TV_.+)", sheet["name"]).groups()
        role, _, product = product.rpartition("_")
        entry = products.setdefault(product, {"links": [], "ids": set()})
        if role == "FD":
            entry["version"] = re.search(r"[\d.]+", version).group()
        role = {"": "Provider", "FD": "Fachdienst", "Client": "Client"}[role]
        entry["links"].append(f"[{role} {version.replace('_', ' ')}]({sheet['source']})")
        entry["ids"] |= set(sheet["ids"])
    rows = [
        [f"**TI-M {name} {p['version']}**", ", ".join(sorted(p["links"])), ", ".join(sorted({specs[i] for i in p["ids"]})), badge(p["ids"])]
        for name, p in sorted(products.items())
    ]
    rows = [["Product", "gematik's sheets", "Specifications", "Requirements"], *rows]
    widths = [max(len(row[i]) for row in rows) for i in range(4)]
    rows.insert(1, ["-" * width for width in widths])
    # Padded as treefmt formats tables, so formatting does not make it stale.
    table = ["| " + " | ".join(v.ljust(w) for v, w in zip(row, widths)) + " |" for row in rows]
    return "\n".join([START, "", *table, "", END])


def untagged_test_citations(path, lines, mark="//="):
    """Line numbers of the citations in test code whose next line does not say
    `type=test`. Test code is a file under tests/, or what follows a Rust
    file's first unindented `#[cfg(test)]`. `mark` is Duvet's comment-style."""
    if "tests" in path.parts:
        start = 0
    else:
        start = next((i for i, line in enumerate(lines) if line.startswith("#[cfg(test)]")), len(lines))
    return [
        number + 1
        for number in range(start, len(lines))
        if lines[number].lstrip().startswith(f"{mark} docs/requirements/")
        and "type=test" not in (lines[number + 1] if number + 1 < len(lines) else "")
    ]


def main():
    sections = {(path.parent.name, path.stem) for path in (HERE / "generated").rglob("*.toml")}
    snapshot = bound_only((ROOT / ".duvet" / "snapshot.txt").read_text(encoding="utf-8"), sections)
    registered = len(sections)
    problems = snapshot_problems(snapshot, registered) + clean_page(registered)

    config = tomllib.loads((ROOT / ".duvet" / "config.toml").read_text(encoding="utf-8"))
    for source in config["source"]:
        mark = source.get("comment-style", {}).get("meta", "//=")
        for path in sorted(ROOT.glob(source["pattern"])):
            relative = path.relative_to(ROOT)
            for number in untagged_test_citations(relative, path.read_text(encoding="utf-8").split("\n"), mark):
                problems.append(f"{relative}:{number}: a citation in test code without type=test")

    sheets = [
        tomllib.loads(path.read_text(encoding="utf-8"))
        for path in sorted((ROOT / "docs" / "requirements" / "product-types").glob("*.toml"))
    ]
    sources = {
        path.relative_to(ROOT).as_posix(): re.search(r"^Quelle: <(.+)>$", path.read_text(encoding="utf-8"), flags=re.M).group(1)
        for path in (ROOT / "docs" / "requirements").glob("*.md")
    }
    page = tomllib.loads((HERE / "scope.toml").read_text(encoding="utf-8"))["report"]
    readme = README.read_text(encoding="utf-8")
    before, rest = readme.split(START, 1)
    fresh = before + summary(snapshot, sheets, sources, page) + rest.split(END, 1)[1]
    if fresh != readme:
        if "--ci" in sys.argv:
            problems.append("README.md: the requirement counts are stale, run gate.py")
        else:
            README.write_text(fresh, encoding="utf-8")

    for problem in problems:
        print(problem)
    if problems:
        sys.exit(f"{len(problems)} requirement problem(s)")
    print("every requirement is accounted for")


if __name__ == "__main__":
    main()
