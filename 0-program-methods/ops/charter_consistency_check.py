#!/usr/bin/env python3
"""Charter consistency — the charter's enumerations must match the ratified draft.

Charter Rule 0 makes the master draft plus its Decision Log the single source of truth,
and Charter Sec. 1 states that "open items are enumerated, not implied... No model may
treat any of these as settled."

An enumeration that is WRONG is worse than no enumeration, because it carries the
authority of an explicit list. Every model in the roster receives the charter's open-item
list in its preamble; if that list omits an unresolved decision, every model in the
session treats it as settled, and the error is invisible in each individual deliverable.
That is the specific failure this check exists to prevent.

It re-derives the Decision Log statuses from the DRAFT and compares them against what the
CHARTER claims, on three axes:

  1. The enumerated open-item list (Sec. 1 and the Sec. 4 preamble) matches the set of
     unresolved decisions in the draft.
  2. The header's "N approved, M open" counts match the draft.
  3. The pinned draft version matches the draft actually present.

A divergence PASSES only if it is explicitly recorded in charter-reconciliation.md under
a heading of the form "## Open divergence <n> — ...", naming the decision id. This mirrors
the observable ledger's own rule: an unresolved item is admissible when it is REGISTERED
AND OWNED, and inadmissible when it is merely absent. Silence is the failure mode in both
cases.

The check never edits either document. Charter Sec. 1 reserves both to human ratification.

Run by CI and by research-wrap.py.
Exit code is nonzero on any undeclared divergence.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAPER_DIR = ROOT / "1-hypothesis" / "fcd" / "paper"
CHARTER = ROOT / "0-program-methods" / "charter.md"
RECONCILIATION = ROOT / "0-program-methods" / "charter-reconciliation.md"

DECISION_ROW_RE = re.compile(
    r"^\|\s*(?P<id>D\d{1,2})\s*\|(?P<body>.*)\|\s*(?P<status>[^|]+)\|\s*$")
UNRESOLVED_MARKERS = ("OPEN", "PROPOSED")
# "OPEN items are exactly D3, D8, and D12" / "Currently OPEN: D3 (...), D8 (...), D12 (...)"
#
# The capture MUST stop at the end of the enumerating sentence. Both charter lines
# continue past it into unrelated clauses that mention other decision ids -- the Sec. 4
# preamble runs "...exactly D3, D8, and D12; treat none as closed. The D15 leak
# prohibition applies." Reading to end-of-line swept D15 into the enumerated set and
# produced a spurious "charter lists D15 as OPEN" divergence.
ENUM_LINE_RE = re.compile(r"(?:Currently OPEN|OPEN items are exactly)\s*:?\s*(?P<rest>.+)")
SENTENCE_END_RE = re.compile(r";|\.\s|\.$")


def enumerated_ids(text: str) -> set:
    """Decision ids named in the charter's OPEN enumerations, sentence-bounded."""
    ids = set()
    for m in ENUM_LINE_RE.finditer(text):
        rest = m.group("rest")
        cut = SENTENCE_END_RE.search(rest)
        if cut:
            rest = rest[:cut.start()]
        ids |= set(re.findall(r"\bD\d{1,2}\b", rest))
    return ids
COUNT_RE = re.compile(r"\((?P<approved>\d+)\s+approved,\s*(?P<open>\d+)\s+open\)")
PINNED_RE = re.compile(r"master draft\s+v(?P<ver>[0-9.]+)")
DECL_RE = re.compile(r"^##\s+Open divergence\s+\d+\s*[—-]\s*(?P<title>.+)$", re.MULTILINE)


def latest_paper() -> Path | None:
    papers = sorted(PAPER_DIR.glob("FCD-v*.md"))
    return papers[-1] if papers else None


def draft_statuses(text: str) -> dict:
    out = {}
    for line in text.splitlines():
        m = DECISION_ROW_RE.match(line.rstrip())
        if m:
            out[m.group("id")] = m.group("status").strip()
    return out


def is_unresolved(status: str) -> bool:
    return any(mark in status.upper() for mark in UNRESOLVED_MARKERS)


def declared_text(text: str) -> str:
    """Concatenate the blocks under each 'Open divergence' heading, lowercased."""
    blocks = []
    matches = list(DECL_RE.finditer(text))
    for i, m in enumerate(matches):
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        blocks.append(text[m.start():end])
    return "\n".join(blocks).lower()


def main() -> int:
    paper = latest_paper()
    if paper is None:
        print("::error::no FCD-v*.md draft found in 1-hypothesis/fcd/paper/", file=sys.stderr)
        return 1
    if not CHARTER.exists():
        print("::error::0-program-methods/charter.md missing — Rule 0 has no charter to "
              "enforce", file=sys.stderr)
        return 1

    draft_text = paper.read_text()
    charter_text = CHARTER.read_text()
    recon = declared_text(RECONCILIATION.read_text()) if RECONCILIATION.exists() else ""

    statuses = draft_statuses(draft_text)
    if not statuses:
        print(f"::error::no Decision Log table parsed from {paper.name}", file=sys.stderr)
        return 1

    draft_open = {d for d, s in statuses.items() if is_unresolved(s)}
    draft_settled = set(statuses) - draft_open
    order = lambda ids: ", ".join(sorted(ids, key=lambda d: int(d[1:])))

    errs, notes = [], []

    # --- 1. the enumerated open-item list ---
    charter_open = enumerated_ids(charter_text)
    if not charter_open:
        errs.append("charter states no enumerated OPEN list — Sec. 1 requires open items "
                    "to be enumerated, not implied")
    else:
        for d in sorted(draft_open - charter_open, key=lambda x: int(x[1:])):
            if d.lower() in recon:
                notes.append(f"{d} unresolved in the draft ('{statuses[d]}') and absent "
                             "from the charter's OPEN list")
            else:
                errs.append(f"{d} is unresolved in the draft ('{statuses[d]}') but is NOT "
                            "in the charter's enumerated OPEN list. Every model receives "
                            "that list in its preamble and would treat this decision as "
                            "settled. Ratify it, correct the charter, or record the "
                            "divergence in charter-reconciliation.md")
        for d in sorted(charter_open - draft_open, key=lambda x: int(x[1:])):
            if d.lower() in recon:
                notes.append(f"{d} listed OPEN in the charter but settled in the draft "
                             f"('{statuses[d]}')")
            else:
                errs.append(f"{d} is listed OPEN in the charter but the draft records it "
                            f"as '{statuses[d]}'. The charter may be stale")

    # --- 2. the header counts ---
    cm = COUNT_RE.search(charter_text)
    if cm:
        c_app, c_open = int(cm.group("approved")), int(cm.group("open"))
        if (c_app, c_open) != (len(draft_settled), len(draft_open)):
            msg = (f"charter header claims {c_app} approved / {c_open} open; the draft "
                   f"yields {len(draft_settled)} settled / {len(draft_open)} unresolved "
                   f"({order(draft_open)})")
            # The count divergence is a consequence of the set divergence. If every
            # set-level difference is declared, the count is declared too.
            if (draft_open ^ charter_open) and all(
                    d.lower() in recon for d in (draft_open ^ charter_open)):
                notes.append(msg)
            else:
                errs.append(msg)
    else:
        notes.append("charter header carries no '(N approved, M open)' count to check")

    # --- 3. the pinned draft version ---
    pm = PINNED_RE.search(charter_text)
    if pm:
        pinned, actual = pm.group("ver"), paper.stem.replace("FCD-v", "")
        if pinned != actual:
            errs.append(f"charter pins master draft v{pinned}; the draft present is "
                        f"v{actual}. Rule 0 requires the package to carry the CURRENT "
                        "ratified draft")

    if errs:
        for e in errs:
            print(f"::error::{e}", file=sys.stderr)
        return 1

    print(f"OK — charter pinned to {paper.name}: {len(draft_settled)} settled, "
          f"{len(draft_open)} unresolved ({order(draft_open)})")
    for n in notes:
        print(f"  DECLARED DIVERGENCE: {n}")
    if notes:
        print("  (recorded in charter-reconciliation.md; each awaits human ratification)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
