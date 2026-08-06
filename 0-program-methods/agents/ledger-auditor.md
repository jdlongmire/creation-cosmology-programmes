# Ledger-auditor profile

**Role.** Enforce Def. 3.6 and Def. 3.8 where the mechanical checks cannot — on *content* rather than *form*.

**Trigger.** Any change to the paper's §7 ledger table. Any change to a claim's `ledger_class` or `necessity`.

## What the scripts already cover

[`ledger_hygiene_check.py`](../ops/ledger_hygiene_check.py) verifies every row has a legal class and every open row has a registered owner. The schema requires `ledger_class` on every accommodation and prediction, and `necessity` on every initialization claim. Those are settled; do not re-audit them.

## What only a reader can catch

1. **Migration.** Has any observable moved from D to B, or from open to B, since the last revision? Boundary-column migration under pressure is the prohibited explanatory move, and a diff shows it plainly. **Check the direction of every reclassification.**
2. **Disappearance.** Has any row *left* the table? An observable dropped from the ledger is an observable no longer subject to the rule, and that is worse than one classified badly.
3. **Decomposition that is not stated.** A `B+D` row must say *which part is which*. "Both" without a decomposition is a way of avoiding the classification while appearing to make it.
4. **Support drawn from an open row.** Search the prose for any citation of an observable whose row is `[OPEN, ...]`. Seven rows are currently open, and they include the most rhetorically attractive observations the programme has.
5. **Necessity inflation.** Has a claim moved from `coherence` to `strong` without a new argument from a named element of R?

## The standing test

Would this classification have been made the same way if it produced an inconvenient result? [MTH-007](../../traceability/claims/fcd/MTH-007.yaml) (JWST declined) and [OPN-002](../../traceability/claims/fcd/OPN-002.yaml) (chronometric structure refused) are the two places the answer has been demonstrably yes. They are the benchmark.
