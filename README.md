# Creation Cosmology Programmes

Two Lakatosian research programmes treating creation as the specification of a physical state rather than the terminus of a developmental history, developed in one repository because their protective belts overlap and a discipline spanning two repositories cannot be mechanized.

| Programme | Core commitment | Chronology | Paper |
|---|---|---|---|
| **[FCD](1-hypothesis/fcd/hard-core.md)** — Functional Cosmological Deployment | The universe entered operation as a functioning system, initialized with general-relativistic Cauchy data satisfying declared functional requirements | **none** | [FCD-v0.5.2](1-hypothesis/fcd/paper/FCD-v0.5.2.md) |
| **[CAC](1-hypothesis/cac/hard-core.md)** — Creation Actualization Cosmology | The universe was discretely actualized into functional maturity during Creation Week and has operated under stable law since | Creation Week, Day Four | [CAC-v0.1](1-hypothesis/cac/paper/CAC-v0.1.md) |

**The cores nest, and not in the obvious direction.** CAC's hard core *entails* FCD's and not conversely, so **FCD is the more general programme and CAC is a specialization of it**. A reader can accept FCD's architecture while rejecting a young-earth chronology. The argument, and the live consequence — FCD retains a "real elapsed local time" branch that CAC's core closes by construction — is [`1-hypothesis/nesting.md`](1-hypothesis/nesting.md).

That entailment is not a remark. It is what makes one repository coherent, and the build enforces its consequences.

---

## How one tree stays honest about two programmes

**Applicability is derived, never declared.** A claim's programme membership is computed by walking its dependency chain to the hard core and consulting [`core-map.yaml`](traceability/core-map.yaml). Because CAC's core entails FCD's, a claim resting only on commitments both hold serves both programmes automatically. Nothing is hand-tagged, so nothing drifts.

**The general programme may not lean on the specific one.** An FCD claim depending on a CAC claim is a **build failure**. FCD's differentia is that it carries no chronology commitment; in a shared tree that is an invariant something has to enforce rather than a thing to remember. Neither repository had this check while they were separate.

**The ledger counts what a programme asserts, not what is available to it.** Availability and assertion come apart, and conflating them let CAC inherit FCD's predictions without its paper ever making them. More basically: *a repository reorganization must not move a scientific appraisal number.* Both burden ratios were unchanged by the merge — FCD 23.5, CAC 21.5 at that point. CAC's has since moved to 23.0 on belt additions, which is the instrument working rather than the reorganization moving it.

**The two-repository blind spot is closed.** An instrument that measures one repository is gameable by two: auxiliary structure relocated to a sibling lowers both measured burdens while raising the joint one, and neither check notices. Membership is now derived from dependencies rather than from which directory a file sits in, so moving a file changes nothing.

## Structure

```
0-program-methods/   how the programmes are run — shared ops and gates, per-programme roadmaps
  charter.md         the multi-model research charter (governs both)
  execution-environment.md   Appendix B realized: gateway, roster, preflight, dispatch
  fcd/  cac/         per-programme roadmap, VSOK, PI planning
1-hypothesis/        hard cores — immune by decision, and said so
  nesting.md         the entailment between them
  fcd/  cac/         core statements and papers
2-theory/            ONE protective belt, shared where the dependency graph says it is shared
3-prediction/        severe tests
  fcd/  cac/         per-programme discriminators and appraisal
traceability/        one registry, one acyclic graph, 90 claims
```

Claim ids are **namespaced by programme** rather than renumbered: `fcd:OPN-001` and `cac:OPN-001` are different claims, and both keep the ids their papers already cite.

## Honest standing

Neither programme is a quantitative rival to ΛCDM, and neither says it is. Both hard cores are held immune **by methodological decision** and rest on exegetical and metaphysical grounds argued elsewhere; neither is offered as a scientific claim.

What must earn scientific standing is the belt and, above all, the predictions.

| | FCD | CAC |
|---|---|---|
| Claims asserted | 47 | 46 |
| Differential predictions | 2 | 2 |
| Accommodations forbidding something | 0 of 4 | 0 of 5 |
| Open problems | 14 | 12 |
| Burden ratio (claims per forbidding claim) | 23.5 | 23.0 |

Both sit above the advisory watch line of 20, which the reciprocity check reports on every build in the same place each programme asks a rival's burden to be reported. Neither programme's predictions have been tested. FCD's `PRD-001` corroboration is deliberately zero: direct-detection nulls through 2026 were already known when it was registered, so the existing exclusion history is accommodation rather than corroboration.

Two rules bind against the programmes' own interests and are mechanized rather than trusted. **The observable ledger** (FCD Def. 3.6) refuses an unclassified observable claimed as support — it found two real gaps on its first run. **Scoped functional necessity** (Def. 3.8) allows only *strong* necessity to license a maturity claim. They fire: the JWST early-structure observations are **declined** rather than claimed, and radiometric concordance structure is refused even though the radiogenic *heat* in the same rocks is licensed.

A necessity test that never returned "no" would not be a test.

## Working in this repository

```bash
python3 0-program-methods/ops/research-start.py   # orientation briefing
python3 traceability/scripts/build.py             # validate claims, rebuild reports
python3 0-program-methods/ops/research-wrap.py    # end-of-session gate
```

Gates run on every build: traceability validation and acyclicity, the contamination gate, [honest status](0-program-methods/ops/honest_status_check.py) per programme, [accommodation hygiene](0-program-methods/ops/accommodation_hygiene_check.py), [ledger hygiene](0-program-methods/ops/ledger_hygiene_check.py), the [decision log](0-program-methods/ops/decision_log_check.py), [charter consistency](0-program-methods/ops/charter_consistency_check.py), the [execution environment](0-program-methods/ops/environment_preflight.py), and [link integrity](0-program-methods/ops/link_check.py).

---

**Author:** James D. Longmire · ORCID [0009-0009-1383-7698](https://orcid.org/0009-0009-1383-7698) · jdlongmire@outlook.com
