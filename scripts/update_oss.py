"""Refresh the "Open source" section of README.md.

Lists pull requests by USER in repositories owned by someone else:
  * Merged     - merged pull requests
  * In review  - open pull requests and open issues

    GITHUB_TOKEN=... python scripts/update_oss.py

Only public data is queried; the default Actions GITHUB_TOKEN is enough.
"""

from __future__ import annotations

import json
import urllib.request
from pathlib import Path

from readme_blocks import github_token, md_escape, replace_block

USER = "cupidryan2-art"
CONFIG = json.loads((Path(__file__).with_name("oss_config.json")).read_text(encoding="utf-8"))
EXCLUDE = {r.lower() for r in CONFIG.get("exclude_repos", [])}
MAX_ITEMS = 12

QUERY = """
query($q: String!, $cursor: String) {
  search(query: $q, type: ISSUE, first: 100, after: $cursor) {
    pageInfo { hasNextPage endCursor }
    nodes {
      __typename
      ... on PullRequest { number title url mergedAt createdAt repository { nameWithOwner owner { login } } }
      ... on Issue { number title url createdAt repository { nameWithOwner owner { login } } }
    }
  }
}
"""


def search(q: str, token: str) -> list[dict]:
    items, cursor = [], None
    while True:
        payload = json.dumps({"query": QUERY, "variables": {"q": q, "cursor": cursor}}).encode()
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=payload,
            headers={"Authorization": f"bearer {token}", "User-Agent": "profile-readme-updater"},
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.load(resp)
        if "errors" in data:
            raise SystemExit(f"GraphQL error: {data['errors']}")
        page = data["data"]["search"]
        items += [n for n in page["nodes"] if n]
        if not page["pageInfo"]["hasNextPage"]:
            return items
        cursor = page["pageInfo"]["endCursor"]


def external(items: list[dict]) -> list[dict]:
    out = []
    for it in items:
        repo = it["repository"]
        if repo["owner"]["login"].lower() == USER.lower():
            continue
        if repo["nameWithOwner"].lower() in EXCLUDE:
            continue
        out.append(it)
    return out


def line(it: dict, kind: str = "") -> str:
    repo = it["repository"]["nameWithOwner"]
    tag = f" <sub>{kind}</sub>" if kind else ""
    return (
        f"- [**{repo}**](https://github.com/{repo}) · {md_escape(it['title'])} "
        f"[#{it['number']}]({it['url']}){tag}"
    )


def build(token: str) -> str:
    base = f"author:{USER} is:public -user:{USER}"
    merged = external(search(f"{base} is:pr is:merged", token))
    open_prs = external(search(f"{base} is:pr is:open", token))
    open_issues = external(search(f"{base} is:issue is:open", token))

    merged.sort(key=lambda x: (x["mergedAt"], x["repository"]["nameWithOwner"], x["number"]), reverse=True)
    review = [(i, "PR") for i in open_prs] + [(i, "issue") for i in open_issues]
    review.sort(key=lambda x: (x[0]["createdAt"], x[0]["repository"]["nameWithOwner"], x[0]["number"]), reverse=True)

    parts = ["**Merged**", ""]
    parts += [line(i) for i in merged[:MAX_ITEMS]] or ["- Nothing merged yet."]
    parts += ["", "**In review**", ""]
    parts += [line(i, k) for i, k in review[:MAX_ITEMS]] or ["- Nothing open right now."]
    return "\n".join(parts)


def main() -> None:
    changed = replace_block("OSS", build(github_token()))
    print("README.md updated" if changed else "README.md unchanged")


if __name__ == "__main__":
    main()
