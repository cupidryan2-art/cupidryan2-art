"""Build the static SVG assets of the profile README.

    python scripts/build_assets.py

Writes assets/banner-{dark,light}.svg and assets/stack-{dark,light}.svg.
The SVGs are self-contained: no scripts, no external fonts or images, only
inline CSS / SMIL animation, so GitHub's image proxy shows and plays them.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

from theme import DARK, LIGHT, MONO, SANS

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

# ---------------------------------------------------------------- banner ----

W, H = 1280, 360

# A small "data + agents" graph on the right: (x, y, radius, role)
NODES = [
    (842, 92, 4, "n"), (930, 58, 3, "n"), (1004, 118, 7, "hub"), (1100, 70, 4, "n"),
    (1196, 120, 3, "n"), (888, 178, 5, "n"), (980, 226, 4, "spark"), (1080, 186, 8, "hub"),
    (1178, 228, 4, "n"), (860, 276, 3, "n"), (1010, 300, 5, "n"), (1130, 300, 3, "accent"),
    (1226, 176, 3, "n"), (790, 194, 3, "n"),
]
EDGES = [
    (0, 1), (1, 2), (0, 2), (2, 3), (3, 4), (2, 5), (5, 6), (2, 7), (3, 7), (7, 4),
    (7, 8), (6, 7), (5, 9), (6, 10), (10, 11), (7, 11), (8, 11), (4, 12), (8, 12),
    (13, 5), (13, 0), (9, 10),
]
# Edges that carry a travelling light pulse, with (duration s, delay s).
PULSES = {1: (5.5, 0.0), 2: (7.0, 1.2), 7: (4.8, 0.6), 9: (6.2, 2.0), 11: (5.2, 3.1),
          15: (6.8, 1.7), 17: (5.9, 2.6), 19: (7.4, 0.9)}


def _len(a, b):
    return math.hypot(NODES[a][0] - NODES[b][0], NODES[a][1] - NODES[b][1])


def banner(c: dict, dark: bool) -> str:
    edges, pulses, nodes, frames = [], [], [], []
    for i, (a, b) in enumerate(EDGES):
        (x1, y1, *_), (x2, y2, *_) = NODES[a], NODES[b]
        L = _len(a, b)
        d = f"M{x1} {y1}L{x2} {y2}"
        edges.append(
            f'<path class="e" d="{d}" style="stroke-dasharray:{L:.1f};stroke-dashoffset:{L:.1f};'
            f'animation-delay:{0.15 + i * 0.07:.2f}s"/>'
        )
        if i in PULSES:
            dur, delay = PULSES[i]
            seg = 18
            pulses.append(
                f'<path class="p" d="{d}" style="stroke-dasharray:{seg} {L + seg:.1f};'
                f'stroke-dashoffset:{seg};animation-name:p{i};animation-duration:{dur}s;animation-delay:{2 + delay}s"/>'
            )
            frames.append(
                f"@keyframes p{i} {{ 0% {{ stroke-dashoffset: {seg}; opacity: 0; }} 8%, 85% {{ opacity: .95; }} "
                f"100% {{ stroke-dashoffset: {-L:.1f}; opacity: 0; }} }}"
            )
    for i, (x, y, r, role) in enumerate(NODES):
        fill = {"hub": c["line"], "spark": c["spark"], "accent": c["accent"]}.get(role, c["muted"])
        if role in ("hub", "spark", "accent"):
            nodes.append(
                f'<circle class="ring" cx="{x}" cy="{y}" r="{r + 7}" stroke="{fill}" '
                f'style="animation-delay:{1.5 + i * 0.4:.1f}s"/>'
            )
        nodes.append(
            f'<circle class="n" cx="{x}" cy="{y}" r="{r}" fill="{fill}" '
            f'style="animation-delay:{0.2 + i * 0.06:.2f}s"/>'
        )

    edge_op = 0.42 if dark else 0.28
    grid_op = 0.10 if dark else 0.10
    glow_op = 0.30 if dark else 0.16
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Cupid</title>
<desc id="d">Data Science at Xiamen University. AI applications, data and agents.</desc>
<defs>
  <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{c['bg']}"/>
    <stop offset=".62" stop-color="{c['bg2']}"/>
    <stop offset="1" stop-color="{c['bg3']}"/>
  </linearGradient>
  <radialGradient id="glow" cx="0.78" cy="0.5" r="0.42">
    <stop offset="0" stop-color="{c['line']}" stop-opacity="{glow_op}"/>
    <stop offset="1" stop-color="{c['line']}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="flow" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="520" y2="0" spreadMethod="repeat">
    <stop offset="0" stop-color="{c['accent']}"/>
    <stop offset=".33" stop-color="{c['line']}"/>
    <stop offset=".66" stop-color="{c['magenta']}"/>
    <stop offset="1" stop-color="{c['accent']}"/>
    <animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="520 0" dur="9s" repeatCount="indefinite"/>
  </linearGradient>
  <pattern id="dots" width="24" height="24" patternUnits="userSpaceOnUse">
    <circle cx="2" cy="2" r="1" fill="{c['line']}" fill-opacity="{grid_op}"/>
  </pattern>
</defs>
<style>
  .e {{ fill: none; stroke: {c['line']}; stroke-opacity: {edge_op}; stroke-width: 1.2;
        animation: draw 1.4s cubic-bezier(.6,.1,.2,1) forwards; }}
  .p {{ fill: none; stroke: {c['accent']}; stroke-width: 2; stroke-linecap: round; opacity: 0;
        animation-timing-function: linear; animation-iteration-count: infinite; }}
  .n {{ opacity: 0; animation: pop .6s ease-out forwards; }}
  .ring {{ fill: none; stroke-width: 1; opacity: 0; transform-box: fill-box; transform-origin: center;
           animation: ring 4.8s ease-out infinite; }}
  .glow {{ animation: breathe 8s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
  .cursor {{ animation: blink 1.1s steps(1) infinite; }}
  @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
  @keyframes pop {{ to {{ opacity: 1; }} }}
  {chr(10).join(frames)}
  @keyframes ring {{ 0% {{ opacity: .7; transform: scale(.45); }} 70%, 100% {{ opacity: 0; transform: scale(1.6); }} }}
  @keyframes breathe {{ 0%, 100% {{ opacity: .75; }} 50% {{ opacity: 1; }} }}
  @keyframes blink {{ 0%, 55% {{ opacity: 1; }} 56%, 100% {{ opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{
    .e {{ animation: none; stroke-dashoffset: 0 !important; }}
    .n {{ animation: none; opacity: 1; }}
    .p, .ring {{ display: none; }}
    .glow, .cursor {{ animation: none; }}
  }}
</style>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect width="{W}" height="{H}" fill="url(#dots)"/>
<rect class="glow" width="{W}" height="{H}" fill="url(#glow)"/>
<g>{''.join(edges)}</g>
<g>{''.join(pulses)}</g>
<g>{''.join(nodes)}</g>
<g font-family="{MONO}">
  <text x="72" y="96" font-size="22" fill="{c['muted']}" textLength="330" lengthAdjust="spacingAndGlyphs">~/cupidryan2-art $ whoami</text>
  <rect class="cursor" x="412" y="78" width="12" height="22" fill="{c['accent']}"/>
</g>
<text x="66" y="190" font-family="{SANS}" font-size="108" font-weight="800" letter-spacing="-3" fill="{c['ink']}">Cupid<tspan fill="{c['accent']}">.</tspan></text>
<rect x="72" y="216" width="470" height="3" rx="1.5" fill="url(#flow)"/>
<text x="72" y="266" font-family="{SANS}" font-size="34" font-weight="600" fill="{c['ink']}" fill-opacity=".92">Data Science @ Xiamen University</text>
<text x="72" y="310" font-family="{MONO}" font-size="24" fill="{c['accent']}">AI applications · data + agents</text>
</svg>
"""


# ----------------------------------------------------------- tech stack ----

STACK = ["python", "SQL", "duckdb", "pandas", "typescript", "react", "git",
         "modelcontextprotocol", "claude", "deepseek"]


def stack(c: dict, dark: bool) -> str:
    icons = json.loads((ROOT / "scripts" / "icons.json").read_text())["icons"]
    tile, gap, pad_x, top, per_row, row_h = 64, 30, 12, 6, 5, 112
    rows = math.ceil(len(STACK) / per_row)
    width = pad_x * 2 + per_row * tile + (per_row - 1) * gap
    height = top + rows * row_h - 12
    tile_bg = "#0a1040" if dark else "#ffffff"
    tile_border = c["border"]
    out = []
    for i, key in enumerate(STACK):
        x = pad_x + (i % per_row) * (tile + gap)
        y0 = top + (i // per_row) * row_h
        label = "SQL" if key == "SQL" else icons[key]["label"]
        out.append(f'<g class="t" style="animation-delay:{i * 0.08:.2f}s">')
        out.append(f'<title>{label}</title>')
        out.append(f'<rect x="{x}" y="{y0}" width="{tile}" height="{tile}" rx="14" fill="{tile_bg}" stroke="{tile_border}"/>')
        if key == "SQL":
            out.append(
                f'<text x="{x + tile / 2}" y="{y0 + tile / 2 + 8}" text-anchor="middle" font-family="{MONO}" '
                f'font-size="22" font-weight="700" fill="{c["line"]}">SQL</text>'
            )
        else:
            s = 34 / 24
            ox, oy = x + (tile - 34) / 2, y0 + (tile - 34) / 2
            out.append(f'<path transform="translate({ox} {oy}) scale({s:.4f})" fill="{c["line"]}" d="{icons[key]["path"]}"/>')
        out.append(
            f'<text x="{x + tile / 2}" y="{y0 + tile + 24}" text-anchor="middle" font-family="{SANS}" '
            f'font-size="15" fill="{c["muted"]}">{label}</text>'
        )
        out.append("</g>")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-label="Tech stack: Python, SQL, DuckDB, pandas, TypeScript, React, Git, MCP, Claude, DeepSeek">
<style>
  .t {{ opacity: 0; animation: in .5s ease-out forwards; }}
  @keyframes in {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: none; }} }}
  @media (prefers-reduced-motion: reduce) {{ .t {{ animation: none; opacity: 1; }} }}
</style>
{''.join(out)}
</svg>
"""


def main() -> None:
    ASSETS.mkdir(exist_ok=True)
    for name, c, dark in (("dark", DARK, True), ("light", LIGHT, False)):
        (ASSETS / f"banner-{name}.svg").write_text(banner(c, dark), encoding="utf-8")
        (ASSETS / f"stack-{name}.svg").write_text(stack(c, dark), encoding="utf-8")
    print("wrote", sorted(p.name for p in ASSETS.glob("*.svg")))


if __name__ == "__main__":
    main()
