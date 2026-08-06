# Methodology

> **Tier 0.** How this programme is run. The apparatus, not the content.

FCD is organized as a **Lakatosian research programme** evaluated against a **Popperian** standard. The hard core is held immune by the negative heuristic; refutation is aimed at the protective belt; the programme's status is judged by whether it generates content that forbids something.

That much is inherited from the [CAC](https://github.com/jdlongmire/creation-actualization-cosmology) and [TRT](https://github.com/jdlongmire/triadic-reality-theory) programmes. This file records where FCD *diverges*, because the divergences are the parts a reader cannot assume.

## Divergence 1 — the accommodation ledger (inherited, unchanged)

Accommodation of an already-known fact contributes **nothing** to progressiveness however elegant it is. `role: accommodation` is a first-class claim type requiring:

- **`forbids`** — what observation would be inconsistent with the claim. The literal string `none` is legitimate and expected, and is what makes the claim non-progressive: it is *recorded*, not hidden.
- **`rival_account`** — how standard cosmology handles the same observation **at its strongest**. An accommodation stated without its rival is not assessable, and stating the rival weakly is a way of not stating it.

Accommodations are counted separately from predictions in the generated ledger, and [`honest_status_check.py`](ops/honest_status_check.py) fails the build when the appraisal log stops matching.

**Current reading: 4 accommodations, 0 of which forbid anything.** ACC-002 goes further and records that the rival's account of rotation curves is *better* than FCD's, not merely equal.

## Divergence 2 — the observable ledger, mechanized

Def. 3.6 requires every observable to be classified in advance as **B** (boundary datum), **D** (dynamical consequence), or an explicit decomposition, with unclassified observables barred from being claimed as support.

This is the programme's central anti-accommodation rule, and a rule of that importance held only in prose is a rule that breaks under exactly the pressure it exists to resist: when a hard observation needs absorbing, migrating it to the boundary column is the cheapest available move.

So [`ledger_hygiene_check.py`](ops/ledger_hygiene_check.py) parses the paper's own §7 table on every build and enforces four things: every row carries a class; every class is legal; **every `[OPEN]` row names the decision or claim that owns it**; and the row count is reported so a shrinking ledger is visible in the diff.

*It found two genuine gaps on its first run* — a row with no owner at all, and a row pointing at "P6", which is not a registered identifier. Both are now owned.

The schema enforces the same rule claim-side: `ledger_class` is **required** on every accommodation and every prediction, and a prediction carrying `ledger_class: open` is a build error.

## Divergence 3 — necessity grading

Def. 3.8 distinguishes **strong necessity** (the property must exist at initialization for some requirement to hold) from **configurational coherence** (consistent with, and jointly compressible under, R). Only strong necessity licenses a maturity claim.

Every claim asserting an initialization property carries `necessity: strong | coherence`, and the generated report prints the split — currently **4 strong, 7 coherence**. Printing it is the point: it keeps visible how much of the boundary column is riding on the weaker grade. PHY-001, the created collisionless component, is `coherence` — nobody has shown R *requires* a collisionless component, and describing dark matter as "part of the designed architecture" claims more than the ledger supports.

## Divergence 4 — discriminating weight

Section 8.2 declares a **concession set**: observables both models fit, which carry no differential weight and are declared non-discriminating *in advance*.

Every prediction must therefore declare `discriminating: true | false`. A prediction the rival also makes is a consistency requirement wearing a prediction's clothes, and counting it as novel content inflates the ledger with exactly the claims the concession set exists to set aside. The build, the honest-status check and the reciprocity check all exclude non-discriminating predictions from the content count.

PRD-003 is `false` and stays registered, because it genuinely binds FCD to the expensive branch of the D13 fork. Self-binding commitments are worth mechanizing precisely because they are what a programme under pressure quietly abandons.

## Divergence 5 — the decision log is coupled to the registry

The paper carries a Decision Log of sixteen entries marked APPROVED, PROPOSED or OPEN. It carries a specific failure mode: **a decision left OPEN long enough stops reading as an open problem and starts reading as settled background**, because it sits in the same table, in the same voice, as the twelve that were decided. D3 and D12 are the programme's two hardest problems and both look like administrative rows.

[`decision_log_check.py`](ops/decision_log_check.py) enforces the coupling: every unresolved decision must be named by at least one claim with `role: open`, every referenced decision must exist, and settled decisions are reported with their dependents so the blast radius of reversing one is a lookup rather than an archaeology exercise. D10 already reversed an earlier retirement once.

## Divergence 6 — reciprocity, with a hazard the instrument cannot see

Inherited from CAC: [`reciprocity_check.py`](ops/reciprocity_check.py) reports FCD's own burden on every build, because an argument that weighs a rival's explanatory burden while exempting its author is a rhetorical device and a reviewer will say so.

The FCD-specific addition is the **caveat**. FCD shares belt content with CAC, and an instrument that measures *one* repository is gameable by *two*: auxiliary structure relocated to a sibling reduces the measured burden of both while increasing the actual burden of the joint position, and neither check would notice. Until [OPN-010](../traceability/claims/fcd/OPN-010.yaml) declares an owner for each piece of shared content, the reported number is a **lower bound** and the script says so.

## The circularity discipline

The dependency graph over `depends_on` edges **must be acyclic**, and the build fails if it is not. This is not decoration. The programme's structure invites a specific circularity: the triadic ground warrants methodological designism, designism admits the deployment hypothesis, and the hypothesis's success is then offered as support for the ground.

The declared direction is **ontology → method → evaluation**, with performance confirming the core only in the ordinary abductive sense. No evaluative step may re-enter as a premise, and the acyclicity check is what makes that auditable rather than merely asserted.

Guard 2 of the Bayesian framework is the same discipline pointed at parameters: **no element of R may be reverse-engineered from an observable it is later credited with predicting.** That violation is the one most likely to happen silently, because it feels like the model working.

## What the gates are, and what they are not

The six gates are an *evaluation hierarchy*, not a claim of achievement. Their existence in the paper invites the assumption that they have been passed. [The appraisal](../3-prediction/fcd/appraisal.md) records the actual status — roughly one of six arguably clear — and `research-start.py` prints it at the top of every session briefing for the same reason.
