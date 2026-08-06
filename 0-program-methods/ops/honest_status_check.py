#!/usr/bin/env python3
"""Honest-status check — the appraisal log must match the progressiveness ledger.

The programme's most likely failure is not a false claim; it is a true claim described
as further along than it is. This check re-derives the ledger from the claim registry
and refuses a state where the registry shows zero novel content but the appraisal log
has stopped saying so.

Runs PER PROGRAMME. Each programme's appraisal is checked against the claims that
programme ASSERTS, never against the joint registry: with two programmes in one tree,
measuring an appraisal against everything present would credit each with the other's
predictions, which is the precise direction of error this check exists to catch.

Run by CI and by research-wrap.py.
Exit code is nonzero on mismatch in any programme.
"""
from __future__ import annotations
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FORBIDS_NOTHING = {"none", "nothing", "n/a", "-", ""}
PROGRAMMES = {"fcd": "3-prediction/fcd/appraisal.md",
              "cac": "3-prediction/cac/appraisal.md"}


def check(ns: str, appraisal_path: str, registry: dict) -> int:
    claims = {q: c for q, c in registry.items() if q.startswith(f"{ns}:")}
    text = (ROOT / appraisal_path).read_text()

    # Only DIFFERENTIAL predictions are novel content (Sec. 8.2). A consistency
    # requirement the rival also predicts must not let the appraisal round itself up.
    preds = [c for c in claims.values()
             if c.get("role") == "prediction" and c.get("discriminating") is not False]
    shared = [c for c in claims.values()
              if c.get("role") == "prediction" and c.get("discriminating") is False]
    forbidding = [c for c in claims.values()
                  if c.get("role") == "accommodation"
                  and str(c.get("forbids") or "").strip().lower() not in FORBIDS_NOTHING]
    novel = len(preds) + len(forbidding)
    says_unappraised = "nappraised" in text or "UNAPPRAISED" in text

    if novel == 0 and not says_unappraised:
        print(f"::error::[{ns}] ledger shows 0 novel-content claims but the appraisal log "
              "does not say unappraised — the status has been rounded up", file=sys.stderr)
        return 1

    # Once novel content exists, the appraisal must ADDRESS it by id. A substring test
    # for "unappraised" cannot do this job: "empirically unappraised, one theoretically
    # progressive step" is the honest verdict for a programme with a prediction and no
    # corroboration, and the old check flagged exactly that correct state.
    # Non-discriminating predictions must ALSO be named — the appraisal has to say why
    # they do not count, or a reader will assume they do.
    missing = sorted(c["id"] for c in preds + forbidding + shared if c["id"] not in text)
    if missing:
        print(f"::error::[{ns}] novel-content claim(s) {', '.join(missing)} are not named "
              "in the appraisal log — content exists that the standing verdict does not "
              "account for", file=sys.stderr)
        return 1

    print(f"OK [{ns}] — {len(preds)} differential prediction(s), {len(shared)} "
          f"non-discriminating, {len(forbidding)} forbidding accommodation(s); "
          "appraisal consistent with the ledger")
    return 0


def main() -> int:
    registry = json.loads((ROOT / "traceability/generated/claims.json").read_text())
    return max(check(ns, path, registry) for ns, path in PROGRAMMES.items())


if __name__ == "__main__":
    raise SystemExit(main())
