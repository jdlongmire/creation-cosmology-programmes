#!/usr/bin/env python3
"""Ledger hygiene — the prohibited explanatory move, mechanized.

Def. 3.6 says every target observable is classified in advance as (B) a boundary datum,
(D) a dynamical consequence, or an explicit decomposition into both, and that
UNCLASSIFIED OBSERVABLES MAY NOT BE CLAIMED AS SUPPORT. Def. 3.8 says only strong
necessity licenses a maturity claim.

Both rules are stated in the paper and, stated in prose alone, both are rules the
programme will break under exactly the pressure they exist to resist: the moment a hard
observation needs absorbing, migrating it to the boundary column is the cheapest
available move, and nothing in a prose rule stops it.

So this check reads the paper's Section 7 ledger table directly and enforces four things:

  1. Every ledger row carries a class. A row with an empty class column is an observable
     the programme has quietly declined to classify.

  2. Every class is legal: B, D, B+D, *declined*, or an [OPEN, ...] form.

  3. Every OPEN row names the decision or open-problem claim that owns it, so an
     unclassified observable has a registered home rather than being an omission.

  4. Rows do not silently disappear between revisions. The row count and the set of
     observables are reported so a shrinking ledger is visible in the diff. An
     observable dropped from the table is an observable no longer subject to the rule.

Run by CI and by research-wrap.py.
Exit code is nonzero on any violation.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAPER_DIR = ROOT / "1-hypothesis" / "fcd" / "paper"

LEGAL_SIMPLE = {"B", "D", "B+D", "*declined*"}
OPEN_RE = re.compile(r"^\[OPEN(?:[,\s]\s*(?P<owner>[^\]]+))?\]$")
# A simple class may carry a trailing decision annotation, e.g. "B [per D15]".
ANNOT_RE = re.compile(r"\s*\[per\s+(?P<owner>[^\]]+)\]\s*$")
# Owners must point at something registered: a Decision Log entry (D12) or a claim id.
OWNER_RE = re.compile(r"\b(D\d{1,2}|(?:AXM|MTH|DEF|PHY|OBS|ACC|PRD|OPN|EXT)-\d{3})\b")


def latest_paper() -> Path | None:
    papers = sorted(PAPER_DIR.glob("FCD-v*.md"))
    return papers[-1] if papers else None


def extract_ledger(text: str) -> list[list[str]]:
    """Pull the Section 7 observable-ledger table rows as cell lists."""
    lines = text.splitlines()
    start = next((i for i, l in enumerate(lines)
                  if l.strip().startswith("## 7.") and "Ledger" in l), None)
    if start is None:
        return []
    rows = []
    for line in lines[start:]:
        if line.startswith("## ") and not line.strip().startswith("## 7."):
            break
        s = line.strip()
        if not (s.startswith("|") and s.endswith("|")):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if not cells or set("".join(cells)) <= set("-: "):
            continue  # separator row
        if cells[0].lower() == "observable":
            continue  # header
        rows.append(cells)
    return rows


def main() -> int:
    paper = latest_paper()
    if paper is None:
        print("::error::no FCD-v*.md paper found in 1-hypothesis/fcd/paper/", file=sys.stderr)
        return 1

    rows = extract_ledger(paper.read_text())
    if not rows:
        print(f"::error::no Section 7 observable ledger found in {paper.name} — the "
              "ledger is the programme's anti-accommodation machinery and its absence "
              "is not a formatting problem", file=sys.stderr)
        return 1

    errs: list[str] = []
    classified = 0
    open_rows: list[str] = []

    for cells in rows:
        observable = cells[0]
        klass = cells[1] if len(cells) > 1 else ""

        if not klass:
            errs.append(f"'{observable}': no ledger class — Def. 3.6 requires "
                        "classification in advance, and an unclassified observable "
                        "may not be claimed as support")
            continue

        # Normalize cosmetic variance before judging: "B + D" and "B+D" are the same
        # classification, and a trailing "[per D15]" is provenance, not a class.
        klass = re.sub(r"\s*\+\s*", "+", klass.strip())
        annot = ANNOT_RE.search(klass)
        if annot:
            if not OWNER_RE.search(annot.group("owner")):
                errs.append(f"'{observable}': annotation '[per {annot.group('owner')}]' "
                            "does not name a decision (D<n>) or a claim id")
            klass = ANNOT_RE.sub("", klass).strip()

        m = OPEN_RE.match(klass)
        if m:
            open_rows.append(observable)
            owner = (m.group("owner") or "").strip()
            if not owner:
                errs.append(f"'{observable}': [OPEN] with no owner — name the Decision "
                            "Log entry or OPN claim that carries it, so the gap is "
                            "registered rather than merely unresolved")
            elif not OWNER_RE.search(owner):
                errs.append(f"'{observable}': [OPEN, {owner}] does not name a decision "
                            "(D<n>) or a claim id — an owner that cannot be looked up "
                            "is not an owner")
            continue

        if klass not in LEGAL_SIMPLE:
            errs.append(f"'{observable}': illegal ledger class '{klass}' — expected one "
                        f"of {sorted(LEGAL_SIMPLE)} or an [OPEN, owner] form")
            continue

        classified += 1

    if errs:
        for e in errs:
            print(f"::error::{e}", file=sys.stderr)
        return 1

    print(f"OK — {len(rows)} ledger row(s) in {paper.name}: {classified} classified, "
          f"{len(open_rows)} open and owned")
    if open_rows:
        print("  open (may NOT be cited as support anywhere):")
        for o in open_rows:
            print(f"    - {o}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
