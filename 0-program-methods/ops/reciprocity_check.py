#!/usr/bin/env python3
"""Reciprocity check — FCD measured by its own instrument.

Section 8.1 argues that the naturalist package carries explanatory burden that FCD's
concentrated, R-motivated priors avoid. Methodological reciprocity means FCD submits to
the same measure, and an argument that weighs a rival's burden while exempting its author
is a rhetorical device rather than a claim.

This reports FCD's own burden on every build: total claims, open problems, and how much
of the registry forbids anything. It is ADVISORY and always exits 0. A programme at
stand-up has no meaningful trajectory, and a gate that fails on day one teaches you to
ignore it. What makes it useful is that the number is printed in the same place the
programme asks the rival's to be.

ONE THING THIS INSTRUMENT CANNOT SEE, and it is specific to this programme. FCD shares
belt content with the sibling CAC programme (1-hypothesis/relation-to-cac.md, OPN-010).
An instrument that measures ONE repository is gameable by TWO: auxiliary structure
relocated to a sibling reduces the measured burden of both while increasing the actual
burden of the joint position, and neither repository's check would notice. Until OPN-010
declares an owner for each piece of shared content, read this number as a lower bound.

Run by CI and by research-wrap.py.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FORBIDS_NOTHING = {"none", "nothing", "n/a", "-", ""}

# Burden per unit of content. Above this, the programme is adding auxiliary structure
# faster than it is adding anything that could be wrong. Advisory only.
BURDEN_RATIO_WATCH = 20.0


def main() -> int:
    claims = json.loads((ROOT / "traceability/generated/claims.json").read_text())

    total = len(claims)
    opens = [c for c in claims.values() if c.get("role") == "open"]
    all_preds = [c for c in claims.values() if c.get("role") == "prediction"]
    # Sec. 8.2: a prediction the rival also makes carries no differential weight and is
    # not content. Counting it here would flatter the ratio by exactly the claims the
    # concession set exists to set aside.
    preds = [c for c in all_preds if c.get("discriminating") is not False]
    shared = [c for c in all_preds if c.get("discriminating") is False]
    forbidding_acc = [c for c in claims.values()
                      if c.get("role") == "accommodation"
                      and str(c.get("forbids") or "").strip().lower() not in FORBIDS_NOTHING]
    content = len(preds) + len(forbidding_acc)

    print("FCD measured by its own instrument (methodological reciprocity, Sec. 8.1)")
    print(f"  claims total ............ {total}")
    print(f"  open problems ........... {len(opens)}")
    print(f"  differential predictions  {len(preds)}")
    print(f"  non-discriminating preds  {len(shared)} (Sec. 8.2 concession set, not content)")
    print(f"  forbidding accommodations {len(forbidding_acc)}")

    if content == 0:
        print("  burden ratio ............ undefined (0 claims forbid anything)")
        print("  ADVISORY: the programme currently accumulates structure and forbids "
              "nothing. That is the signature Sec. 8.1 attributes to a framework "
              "carrying unpriced explanatory burden. Stand-up is a legitimate excuse; "
              "it expires.")
        return 0

    ratio = total / content
    print(f"  burden ratio ............ {ratio:.1f} claims per forbidding claim")
    if ratio > BURDEN_RATIO_WATCH:
        print(f"  ADVISORY: above the {BURDEN_RATIO_WATCH:.0f} watch line. Auxiliary "
              "structure is outgrowing content. Not a failure; a reading the programme "
              "asked to have taken. See 3-prediction/appraisal.md.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
