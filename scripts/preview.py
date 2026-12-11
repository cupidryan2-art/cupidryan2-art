"""Render README.md the way GitHub does, for a local look before pushing.

    python scripts/preview.py

Uses `gh api markdown` (GitHub's own renderer) and github-markdown-css, and
writes preview/preview-dark.html and preview/preview-light.html (git-ignored).
The snake lives on the `output` branch only after the workflow has run; if
preview/snake-*.svg exist (from `npx generate-snake-animation@3`), they are
used instead.
"""

from __future__ import annotations

import subprocess
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "preview"
CSS = "https://cdn.jsdelivr.net/npm/github-markdown-css@5/github-markdown-{}.css"
SNAKE = "https://raw.githubusercontent.com/cupidryan2-art/cupidryan2-art/output/"


def main() -> None:
    OUT.mkdir(exist_ok=True)
    body = subprocess.run(
        ["gh", "api", "markdown", "-f", "mode=gfm", "-f", "context=cupidryan2-art/cupidryan2-art",
         "-F", f"text=@{ROOT / 'README.md'}"],
        check=True, capture_output=True, text=True,
    ).stdout
    body = body.replace('srcset="assets/', 'srcset="../assets/').replace('src="assets/', 'src="../assets/')
    for name in ("snake-dark.svg", "snake-light.svg"):
        if (OUT / name).exists():
            body = body.replace(SNAKE + name, name)
    for mode in ("dark", "light"):
        css_file = OUT / f"github-markdown-{mode}.css"
        if not css_file.exists():
            with urllib.request.urlopen(CSS.format(mode), timeout=30) as resp:
                css_file.write_bytes(resp.read())
        bg = "#0d1117" if mode == "dark" else "#ffffff"
        html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="{mode}">
<title>Profile README preview ({mode})</title>
<link rel="stylesheet" href="github-markdown-{mode}.css">
<style>
  body {{ background: {bg}; margin: 0; }}
  .markdown-body {{ box-sizing: border-box; max-width: 1012px; margin: 0 auto; padding: 24px; }}
  @media (max-width: 767px) {{ .markdown-body {{ padding: 16px; }} }}
</style></head>
<body><article class="markdown-body">
{body}
</article></body></html>
"""
        (OUT / f"preview-{mode}.html").write_text(html, encoding="utf-8")
    print("wrote preview/preview-dark.html and preview/preview-light.html")


if __name__ == "__main__":
    main()
