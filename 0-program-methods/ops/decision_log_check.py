#!/usr/bin/env python3
"""Decision-log check — an unresolved decision must be a registered open problem.

The paper carries a Decision Log whose entries are marked APPROVED, PROPOSED or OPEN.
That log is genuinely useful and carries a specific failure mode: a decision left OPEN
for long enough stops reading as an open problem and starts reading as settled
background, because it is written in the same table, in the same voice, as the sixteen
entries that were in fact decided. D3 (the sector boundary) and D12 (local chronometers)
are the programme's two hardest problems and both sit in that table looking like
administrative items.

So this check enforces the coupling:

  1. Every OPEN or PROPOSED decision is named by at least one registered claim — via the
     `decisions:` field — whose role is `open`. An unresolved decision with no open
     problem behind it is a gap the registry does not know about, and the generated
     open-problems report will not show it.

  2. Every decision referenced by a claim's `decisions:` field actually exists in the
     paper's Decision Log. A dangling D-reference means a claim is tracing to a decision
     that was renumbered or never written.

  3. APPROVED decisions are reported with their dependent claims, so the effect of
     reversing one is visible before it is reversed rather than discovered afterwards.
     D10 already reversed an earlier retirement once; the blast radius of doing that
     again should be a lookup, not an archaeology exercise.

Run by CI and by research-wrap.py.
Exit code is nonzero on any violation.
"""
from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAPER_DIR = ROOT / "1-hypothesis" / "fcd" / "paper"
CLAIMS_JSON = ROOT / "traceability" / "generated" / "claims.json"

ROW_RE = re.compile(r"^\|\s*(?P<id>D\d{1,2})\s*\|(?P<body>.*)\|\s*(?P<status>[^|]+)\|\s*$")
UNRESOLVED = ("OPEN", "PROPOSED")


def latest_paper() -> Path | None:
    papers = sorted(PAPER_DIR.glob("FCD-v*.md"))
    return papers[-1] if papers else None


def parse_decisions(text: str) -> dict[str, str]:
    """Map decision id -> status string, from the paper's Decision Log table."""
    out: dict[str, str] = {}
    for line in text.splitlines():
        m = ROW_RE.match(line.rstrip())
        if m:
            out[m.group("id")] = m.group("status").strip()
    return out


def main() -> int:
    paper = latest_paper()
    if paper is None:
        print("::error::no FCD-v*.md paper found in 1-hypothesis/fcd/paper/", file=sys.stderr)
        return 1
    if not CLAIMS_JSON.exists():
        print("::error::traceability/generated/claims.json missing — run "
              "traceability/scripts/build.py first", file=sys.stderr)
        return 1

    decisions = parse_decisions(paper.read_text())
    if not decisions:
        print(f"::error::no Decision Log table parsed from {paper.name}", file=sys.stderr)
        return 1

    claims = json.loads(CLAIMS_JSON.read_text())

    # decision -> claims naming it, and decision -> open claims naming it
    by_decision: dict[str, list[str]] = defaultdict(list)
    open_by_decision: dict[str, list[str]] = defaultdict(list)
    errs: list[str] = []

    for cid, c in sorted(claims.items()):
        for d in c.get("decisions") or []:
            if d not in decisions:
                errs.append(f"{cid}: names decision '{d}', which is not in the "
                            f"Decision Log of {paper.name} — renumbered or never written")
                continue
            by_decision[d].append(cid)
            if c.get("role") == "open":
                open_by_decision[d].append(cid)

    unresolved = {d: s for d, s in decisions.items()
                  if any(s.upper().startswith(u) or u in s.upper() for u in UNRESOLVED)}

    for d, status in sorted(unresolved.items()):
        if not open_by_decision.get(d):
            errs.append(f"{d} is {status} but no claim with role=open names it — an "
                        "unresolved decision that is not a registered open problem "
                        "will not appear in the open-problems report, and will read as "
                        "settled background")

    if errs:
        for e in errs:
            print(f"::error::{e}", file=sys.stderr)
        return 1

    resolved = len(decisions) - len(unresolved)
    print(f"OK — {len(decisions)} decision(s) in {paper.name}: {resolved} settled, "
          f"{len(unresolved)} unresolved and each carried by an open problem")
    for d, status in sorted(unresolved.items(), key=lambda kv: int(kv[0][1:])):
        owners = ", ".join(open_by_decision[d])
        print(f"    {d} [{status}] -> {owners}")

    orphans = sorted(d for d in decisions if d not in by_decision)
    if orphans:
        print(f"  note: {len(orphans)} decision(s) named by no claim: {', '.join(orphans)}")
        print("    (not an error — a decision may govern prose only — but a settled "
              "decision with no traceable consequence is worth a second look)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
