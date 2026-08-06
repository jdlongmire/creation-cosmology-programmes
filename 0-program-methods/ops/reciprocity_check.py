#!/usr/bin/env python3
"""Reciprocity check — each programme measured by its own instrument.

FCD Section 8.1 argues that the naturalist package carries explanatory burden that FCD's
concentrated, R-motivated priors avoid. Methodological reciprocity means the programme
submits to the same measure, and an argument that weighs a rival's burden while exempting
its author is a rhetorical device rather than a claim. CAC makes the same commitment.

This reports each programme's own burden on every build: total claims, open problems, and
how much of the registry forbids anything. It is ADVISORY and always exits 0. A programme
at stand-up has no meaningful trajectory, and a gate that fails on day one teaches you to
ignore it. What makes it useful is that the number is printed in the same place the
programme asks the rival's to be.

THE BLIND SPOT THIS INSTRUMENT USED TO HAVE IS NOW CLOSED. While FCD and CAC were separate
repositories, each measured one repository — and an instrument that measures one repository
is gameable by two. Auxiliary structure relocated to the sibling reduced the measured
burden of both while increasing the actual burden of the joint position, and neither
repository's check could notice. Both programmes now live in one tree with one registry,
and a claim's programme membership is DERIVED from its dependencies rather than from which
directory it sits in, so moving a file changes nothing. The number below is no longer a
lower bound.

Burden is computed over the claims each programme ASSERTS, not over everything derived as
available to it. Counting the available set would let each programme's ratio be improved
by the other's work, which is the same category of error in the opposite direction.

Run by CI and by research-wrap.py.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FORBIDS_NOTHING = {"none", "nothing", "n/a", "-", ""}
PROGRAMMES = {"fcd": "Functional Cosmological Deployment",
              "cac": "Creation Actualization Cosmology"}

# Burden per unit of content. Above this, the programme is adding auxiliary structure
# faster than it is adding anything that could be wrong. Advisory only.
BURDEN_RATIO_WATCH = 20.0


def report(ns: str, name: str, registry: dict) -> None:
    claims = {q: c for q, c in registry.items() if q.startswith(f"{ns}:")}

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
    avail = sum(1 for c in registry.values() if ns in (c.get("applies_to") or []))

    print(f"{name} measured by its own instrument (methodological reciprocity)")
    print(f"  claims asserted ......... {total}  ({avail} available incl. shared)")
    print(f"  open problems ........... {len(opens)}")
    print(f"  differential predictions  {len(preds)}")
    print(f"  non-discriminating preds  {len(shared)} (concession set, not content)")
    print(f"  forbidding accommodations {len(forbidding_acc)}")

    if content == 0:
        print("  burden ratio ............ undefined (0 claims forbid anything)")
        print("  ADVISORY: the programme currently accumulates structure and forbids "
              "nothing. That is the signature Sec. 8.1 attributes to a framework "
              "carrying unpriced explanatory burden. Stand-up is a legitimate excuse; "
              "it expires.")
        return

    ratio = total / content
    print(f"  burden ratio ............ {ratio:.1f} claims per forbidding claim")
    if ratio > BURDEN_RATIO_WATCH:
        print(f"  ADVISORY [{ns}]: above the {BURDEN_RATIO_WATCH:.0f} watch line. Auxiliary "
              "structure is outgrowing content. Not a failure; a reading the programme "
              f"asked to have taken. See 3-prediction/{ns}/appraisal.md.", file=sys.stderr)


def main() -> int:
    registry = json.loads((ROOT / "traceability/generated/claims.json").read_text())
    for i, (ns, name) in enumerate(PROGRAMMES.items()):
        if i:
            print()
        report(ns, name, registry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
