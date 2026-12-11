"""Refresh the "Latest posts" section of README.md from the blog's Atom feed.

    python scripts/update_posts.py
"""

from __future__ import annotations

import urllib.request
import xml.etree.ElementTree as ET

from readme_blocks import md_escape, replace_block

FEED = "https://cupid-blog.pages.dev/feed.xml"
LIMIT = 5
NS = {"a": "http://www.w3.org/2005/Atom"}


def fetch() -> bytes:
    req = urllib.request.Request(FEED, headers={"User-Agent": "profile-readme-updater"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def build(xml: bytes) -> str:
    root = ET.fromstring(xml)
    posts = []
    for entry in root.findall("a:entry", NS):
        title = (entry.findtext("a:title", default="", namespaces=NS) or "").strip()
        link = next(
            (l.get("href") for l in entry.findall("a:link", NS) if l.get("rel", "alternate") == "alternate"),
            None,
        )
        date = entry.findtext("a:published", default="", namespaces=NS) or entry.findtext(
            "a:updated", default="", namespaces=NS
        )
        if title and link:
            posts.append((date, title, link))
    posts.sort(key=lambda p: (p[0], p[2]), reverse=True)
    if not posts:
        raise SystemExit("feed has no entries; leaving README.md alone")
    return "\n".join(f"- `{d[:10]}` [{md_escape(t)}]({u})" for d, t, u in posts[:LIMIT])


def main() -> None:
    changed = replace_block("POSTS", build(fetch()))
    print("README.md updated" if changed else "README.md unchanged")


if __name__ == "__main__":
    main()
