# Contributing

## The ladder

Claims live in [`traceability/claims/`](traceability/claims/) as YAML, one file per claim, validated against [`traceability/schemas/claim.schema.yaml`](traceability/schemas/claim.schema.yaml). The claim files are the **source of truth**; everything in `traceability/generated/` is built from them and must never be edited by hand.

```bash
python3 traceability/scripts/build.py          # validate + regenerate
python3 0-program-methods/ops/research-wrap.py # full gate before committing
```

## Rules that will fail the build

- **A prediction without `falsifies`.** Popperian, non-negotiable.
- **A prediction without `discriminating`.** State whether the rival predicts the same thing (§8.2).
- **An accommodation without `forbids` and `rival_account`.** `forbids: none` is a legitimate answer; *omitting* it is not. The rival must be stated at its strongest.
- **An accommodation or prediction without `ledger_class`.** An observable claimed as support without a Def. 3.6 classification is the prohibited explanatory move.
- **A cycle in `depends_on`.** The circularity discipline. Ontology → method → evaluation, and no evaluative step re-enters as a premise.
- **An unresolved decision with no open problem behind it.** Every OPEN or PROPOSED entry in the paper's Decision Log must be named by a claim with `role: open`.
- **An unclassified or unowned row in the paper's §7 ledger.**
- **An appraisal log that no longer matches the ledger.**
- **`\operatorname` in committed math.** Use `\mathrm`.

## Rules that will not fail the build but should stop a reviewer

- `necessity: strong` without an argument from a **named element of R**.
- A `rival_account` a proponent of the rival would not recognize.
- A `B+D` classification with no stated decomposition.
- Any citation of an observable whose ledger row is open.

## Adding a claim

Pick the prefix by what the claim *is*: `AXM` core, `MTH` apparatus, `DEF` formal definition, `PHY` belt physics, `OBS` promoted ledger row, `ACC` accommodation, `PRD` prediction, `OPN` open problem, `EXT` imported result.

Then ask the question the [ROADMAP](0-program-methods/fcd/ROADMAP.md) makes standing: **what does this forbid?** If the answer is "nothing," it is coherence work, and it should be logged as such rather than dressed as advance.

## Provenance

The only provenance mark on any artifact in this repository is `Human-Curated, AI-Enabled (HCAE)`. No model or supplier attribution, anywhere.
