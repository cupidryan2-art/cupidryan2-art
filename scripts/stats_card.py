"""Generate assets/stats-{dark,light}.svg from public GitHub data.

    GITHUB_TOKEN=... python scripts/stats_card.py

Counts only public data (public, non-fork repositories you own; public
issues and pull requests), so the numbers are the same whatever token runs it.
"""

from __future__ import annotations

import json
import urllib.request
from html import escape
from pathlib import Path

from readme_blocks import github_token
from update_oss import external, search
from theme import DARK, LIGHT, MONO, SANS

USER = "cupidryan2-art"
ASSETS = Path(__file__).resolve().parent.parent / "assets"

QUERY = """
query($login: String!, $prs: String!, $issues: String!) {
  user(login: $login) {
    followers { totalCount }
    repositories(ownerAffiliations: OWNER, isFork: false, privacy: PUBLIC, first: 100) {
      totalCount
      nodes { languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name } } } }
    }
  }
  prs: search(query: $prs, type: ISSUE, first: 1) { issueCount }
  issues: search(query: $issues, type: ISSUE, first: 1) { issueCount }
}
"""


def fetch(token: str) -> dict:
    variables = {
        "login": USER,
        "prs": f"author:{USER} is:pr is:public",
        "issues": f"author:{USER} is:issue is:public",
    }
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": variables}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-readme-updater"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    if "errors" in data:
        raise SystemExit(f"GraphQL error: {data['errors']}")
    result = data["data"]
    # Same list (and the same exclusions) as the Open source section of the README.
    result["merged"] = len(external(search(f"author:{USER} is:public -user:{USER} is:pr is:merged", token)))
    return result


def summarise(d: dict) -> dict:
    repos = d["user"]["repositories"]
    langs: dict[str, int] = {}
    for r in repos["nodes"]:
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    total = sum(langs.values()) or 1
    ranked = sorted(langs.items(), key=lambda kv: (-kv[1], kv[0]))
    top = [(name, size / total) for name, size in ranked[:5]]
    rest = 1 - sum(share for _, share in top)
    if rest > 0.005:
        top.append(("Other", rest))
    return {
        "stats": [
            ("Public repos", repos["totalCount"]),
            ("Pull requests", d["prs"]["issueCount"]),
            ("Merged upstream", d["merged"]),
            ("Issues opened", d["issues"]["issueCount"]),
            ("Followers", d["user"]["followers"]["totalCount"]),
        ],
        "langs": top,
    }


def render(s: dict, c: dict, dark: bool) -> str:
    W, H = 600, 344
    colors = [c["accent"], c["line"], c["magenta"], c["spark"], c["violet"], c["faint"]]
    bg = "#0a1040" if dark else "#ffffff"
    out = [
        f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="16" fill="{bg}" stroke="{c["border"]}"/>',
        f'<text x="32" y="44" font-family="{MONO}" font-size="16" fill="{c["muted"]}">github.com/{USER}</text>',
    ]
    col = (W - 64) / 3
    for i, (label, value) in enumerate(s["stats"]):
        x, y = 32 + (i % 3) * col, 104 + (i // 3) * 92
        out.append(f'<g class="s" style="animation-delay:{0.1 + i * 0.1:.1f}s">')
        out.append(
            f'<text x="{x:.1f}" y="{y}" font-family="{SANS}" font-size="44" font-weight="700" fill="{c["ink"]}">{value}</text>'
        )
        out.append(f'<text x="{x:.1f}" y="{y + 28}" font-family="{SANS}" font-size="17" fill="{c["muted"]}">{label}</text>')
        out.append("</g>")
    # language bar
    bx, by, bw = 32, 252, W - 64
    x = bx
    out.append(f'<clipPath id="bar"><rect x="{bx}" y="{by}" width="{bw}" height="8" rx="4"/></clipPath>')
    out.append(f'<g clip-path="url(#bar)"><g class="bar">')
    for i, (name, share) in enumerate(s["langs"]):
        w = bw * share
        out.append(f'<rect x="{x:.1f}" y="{by}" width="{w + 0.5:.1f}" height="8" fill="{colors[i % len(colors)]}"/>')
        x += w
    out.append("</g></g>")
    for i, (name, share) in enumerate(s["langs"]):
        label = f"{escape(name)} {share * 100:.1f}%"
        lx, ly = bx + (i % 3) * col, by + 34 + (i // 3) * 26
        out.append(f'<circle cx="{lx + 6}" cy="{ly - 5}" r="6" fill="{colors[i % len(colors)]}"/>')
        out.append(f'<text x="{lx + 20}" y="{ly}" font-family="{SANS}" font-size="15" fill="{c["muted"]}">{label}</text>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="GitHub stats for {USER}: {', '.join(f'{v} {k.lower()}' for k, v in s['stats'])}">
<style>
  .s {{ opacity: 0; animation: up .6s ease-out forwards; }}
  .bar {{ transform-box: view-box; transform-origin: {bx}px 0; transform: scaleX(0); animation: grow 1.4s .4s cubic-bezier(.6,.1,.2,1) forwards; }}
  @keyframes up {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: none; }} }}
  @keyframes grow {{ to {{ transform: scaleX(1); }} }}
  @media (prefers-reduced-motion: reduce) {{ .s, .bar {{ animation: none; opacity: 1; transform: none; }} }}
</style>
{''.join(out)}
</svg>
"""


def main() -> None:
    s = summarise(fetch(github_token()))
    for name, c, dark in (("dark", DARK, True), ("light", LIGHT, False)):
        (ASSETS / f"stats-{name}.svg").write_text(render(s, c, dark), encoding="utf-8")
    print(json.dumps(s, ensure_ascii=False))


if __name__ == "__main__":
    main()
