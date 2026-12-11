"""Replace the text between a pair of marker comments in README.md.

    <!-- NAME:START -->
    ...generated...
    <!-- NAME:END -->

Everything outside the markers is left byte-for-byte unchanged.
"""

from __future__ import annotations

import os
import re
from pathlib import Path

README = Path(__file__).resolve().parent.parent / "README.md"


def replace_block(name: str, body: str, path: Path = README) -> bool:
    """Write `body` between the NAME markers. Returns True if the file changed."""
    text = path.read_text(encoding="utf-8")
    start, end = f"<!-- {name}:START -->", f"<!-- {name}:END -->"
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    if len(pattern.findall(text)) != 1:
        raise SystemExit(f"README.md must contain exactly one {start} ... {end} pair")
    new = pattern.sub(lambda _: f"{start}\n{body.strip()}\n{end}", text)
    if new == text:
        return False
    path.write_text(new, encoding="utf-8")
    return True


def github_token() -> str:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if not token:
        raise SystemExit("Set GITHUB_TOKEN (in Actions it is provided; locally: GITHUB_TOKEN=$(gh auth token))")
    return token


def md_escape(text: str) -> str:
    """Escape characters that would break inline Markdown / HTML in a title."""
    text = " ".join(text.split())
    parts = text.split("`")
    special = "[]*_<>|"
    if len(parts) % 2 == 0:  # unbalanced backticks: treat them as plain text
        parts, special = [text], special + "`"
    for i in range(0, len(parts), 2):  # even parts are outside `code spans`
        seg = parts[i].replace("\\", "\\\\")
        for ch in special:
            seg = seg.replace(ch, "\\" + ch)
        parts[i] = seg
    return "`".join(parts)
