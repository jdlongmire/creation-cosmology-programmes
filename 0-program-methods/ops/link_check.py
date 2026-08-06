#!/usr/bin/env python3
"""Link check — every relative markdown link must resolve.

Added because the FCD/CAC merge broke 535 of them in one commit and nothing noticed. That
is the whole argument for the check: relative links rot silently on any reorganization,
they rot in exactly the documents a reader arrives through, and a repository whose
traceability claims are meticulous while its cross-references 404 is not credible about
either.

Checks relative targets only. External URLs are not fetched: that would make the gate
depend on other people's uptime, and a gate that fails for reasons outside the repository
teaches you to ignore it.

Anchors (`#section`) are stripped rather than verified. Verifying them means reproducing
GitHub's heading-slug algorithm, which is a different and less useful job than confirming
the file exists.

Run by CI and by research-wrap.py.
Exit code is nonzero if any relative link is dead.
"""
from __future__ import annotations
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LINK = re.compile(r'\[[^\]]*\]\(([^)]+)\)')
SKIP_DIRS = (".git/", "sessions/records/", "__pycache__")


def main() -> int:
    broken: list[tuple[str, str]] = []
    checked = 0
    for p in sorted(ROOT.rglob("*.md")):
        rel = str(p.relative_to(ROOT))
        if any(s in rel or rel.startswith(s) for s in SKIP_DIRS):
            continue
        for m in LINK.finditer(p.read_text(errors="ignore")):
            target = m.group(1).split("#")[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            checked += 1
            if not (p.parent / target).exists():
                broken.append((rel, target))

    if broken:
        print(f"::error::{len(broken)} dead relative link(s):", file=sys.stderr)
        for f, t in broken:
            print(f"  - {f} -> {t}", file=sys.stderr)
        return 1
    print(f"OK — {checked} relative link(s) resolve across the tree")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
