# SPDX-FileCopyrightText: 2026 Famedly GmbH
#
# SPDX-License-Identifier: AGPL-3.0-only
"""Draws the invite checker and its neighbours, light and dark.

`python3 docs/diagrams/gen.py <dir>` writes system-overview.html and
system-overview-dark.html; docs/diagrams/README.md says how they become the PNG files.
"""
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

SKINS = {
    "": dict(paper="#f2f4f9", ink="#18202b", ink_rgb="24,32,43", muted="#525a68",
             soft="#636c7d", accent="#4f46e5", tint="rgba(79,70,229,0.08)", link="#0369a1", backend="#ffffff"),
    "-dark": dict(paper="#0b0e13", ink="#eaedf4", ink_rgb="234,237,244", muted="#b4bcc8",
                  soft="#9ca3af", accent="#818cf8", tint="rgba(129,140,248,0.12)", link="#38bdf8", backend="#18202b"),
}

SANS = "'IBM Plex Sans', system-ui, sans-serif"
MONO = "'IBM Plex Mono', ui-monospace, monospace"


def ink_a(s, a):
    return f"rgba({s['ink_rgb']},{a})"


def node(s, x, y, w, h, name, sub=None, kind="backend"):
    fill, stroke = {
        "backend": (s["backend"], s["ink"]),
        "focal": (s["tint"], s["accent"]),
    }[kind]
    cx = x + w // 2
    name_y = y + h // 2 + (-4 if sub else 4)
    out = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{s["paper"]}"/>',
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1"/>',
        f'<text x="{cx}" y="{name_y}" fill="{s["ink"]}" font-size="12" font-weight="600" font-family="{SANS}" text-anchor="middle">{name}</text>',
    ]
    if sub:
        out.append(f'<text x="{cx}" y="{name_y + 16}" fill="{s["soft"]}" font-size="10" font-family="{SANS}" text-anchor="middle">{sub}</text>')
    return "\n        ".join(out)


def caps_label(s, x, y, w, text, color=None):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="12" rx="2" fill="{s["paper"]}"/>\n        '
            f'<text x="{x + w / 2:g}" y="{y + 9}" fill="{color or s["soft"]}" font-size="8" font-family="{MONO}" '
            f'text-anchor="middle" letter-spacing="0.06em">{text}</text>')


def path(d, color, marker, width="1.2"):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" marker-end="url(#{marker})"/>'


def page(s, slug, w, h, title, desc, body):
    """The SVG alone on a page of its size, so a screenshot of the page is the picture."""
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>{title}</title>
  <link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <style>body {{ margin: 0; background: {s['paper']}; }} svg {{ display: block; }}</style>
</head>
<body>
  <svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="{slug}-title {slug}-desc">
    <title id="{slug}-title">{title}</title>
    <desc id="{slug}-desc">{desc}</desc>
    <defs>
      <marker id="arrow" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{s['muted']}"/></marker>
      <marker id="arrow-link" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto"><polygon points="0 0, 8 3, 0 6" fill="{s['link']}"/></marker>
    </defs>

    <rect width="100%" height="100%" fill="{s['paper']}"/>

    {body}
  </svg>
</body>
</html>
"""


TITLE = 'The invite checker and its neighbours'
DESC = (
    "The invite checker is a module inside Synapse, in the Synapse pod of a TI-M instance on a data cluster. "
    "TI-M clients and other homeservers reach Synapse through the tim-reverse-proxy. "
    "Synapse asks the invite checker before it accepts an invite, a join, a new room or an event. "
    "Through the tim-forward-proxy, like every request of Synapse, it fetches gematik's federation list from gematik-manager on the control cluster, with the instance's service-account token, "
    "and what its signature is checked against from the TI's PKI: roots, sub-CAs and the OCSP responder."
)
WIDTH, HEIGHT = 748, 500
# (x, y, width, height, text, width of the text)
ZONES = [(236, 40, 488, 240, 'SYNAPSE POD · DATA CLUSTER', 136),
 (236, 364, 244, 116, 'CONTROL CLUSTER', 84),
 (488, 364, 236, 116, 'TELEMATIKINFRASTRUKTUR', 118)]
# (x, y, width, height, name, subtitle, "focal" for this repository's own service)
NODES = [(24, 76, 180, 56, 'TI-M client', 'the Famedly app', 'backend'),
 (24, 196, 180, 56, 'Other homeserver', 'invites over federation', 'backend'),
 (256, 76, 200, 56, 'tim-reverse-proxy', 'checks client and origin', 'backend'),
 (500, 76, 200, 56, 'Synapse', 'the homeserver', 'backend'),
 (500, 196, 200, 56, 'invite checker', 'decides who may invite whom', 'focal'),
 (256, 196, 200, 56, 'tim-forward-proxy', 'the way out of the pod', 'backend'),
 (500, 400, 200, 56, 'TI PKI', 'roots, sub-CAs, OCSP', 'backend'),
 (256, 400, 200, 56, 'gematik-manager', "hands out gematik's list", 'backend')]
# (SVG path, "link" for the contract between the clusters)
EDGES = [('M 204,96 H 256', 'plain'),
 ('M 204,224 H 212 Q 220,224 220,216 V 124 Q 220,116 228,116 H 256', 'plain'),
 ('M 456,104 H 500', 'plain'),
 ('M 600,132 V 196', 'plain'),
 ('M 500,224 H 456', 'plain'),
 ('M 412,252 V 296 Q 412,304 420,304 H 652 Q 660,304 660,312 V 400', 'plain'),
 ('M 356,252 V 400', 'link')]
# (x, y, width, text, kind)
LABELS = [(208, 76, 44, 'GATEWAY', 'plain'),
 (140, 158, 72, 'FEDERATION', 'plain'),
 (458, 84, 40, 'HTTP', 'plain'),
 (568, 158, 64, 'CALLBACKS', 'plain'),
 (458, 204, 40, 'PROXY', 'plain'),
 (596, 334, 128, 'ROOTS · SUB-CA · OCSP', 'plain'),
 (296, 334, 120, 'LIST · SA TOKEN', 'link')]

def zone(s, x, y, w, h, text, lw):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="{ink_a(s, 0.10)}" stroke-width="0.8"/>\n        '
            f'<rect x="{x + 12}" y="{y + 4}" width="{lw}" height="12" rx="2" fill="{s["paper"]}"/>\n        '
            f'<text x="{x + 12 + lw / 2:g}" y="{y + 13}" fill="{s["soft"]}" font-size="7" font-family="{MONO}" '
            f'text-anchor="middle" letter-spacing="0.14em">{text}</text>')


def diagram(s):
    parts = [zone(s, *z) for z in ZONES]
    for d, kind in EDGES:
        parts.append(path(d, s["link"], "arrow-link", "1.4") if kind == "link" else path(d, s["muted"], "arrow"))
    for x, y, w, text, kind in LABELS:
        parts.append(caps_label(s, x, y, w, text, s["link"] if kind == "link" else None))
    parts += [node(s, *n) for n in NODES]
    return "\n\n        ".join(parts)


for suffix, skin in SKINS.items():
    slug = f"system-overview{suffix}"
    target = OUT / f"{slug}.html"
    target.write_text(page(skin, slug, WIDTH, HEIGHT, TITLE, DESC, diagram(skin)))
    print(target)
