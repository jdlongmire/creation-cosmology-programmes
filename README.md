# Functional Cosmological Deployment (FCD)

**Creation as a scoped initial-data problem.**

A cosmological research programme that treats the universe's initial state as general-relativistic Cauchy data satisfying a declared set of *functional requirements*, rather than as the simple starting point of an uninterrupted developmental history. The universe entered operation as a functioning system, initialized with mature data on a creation hypersurface, and has run under stable physical law since.

FCD does not seek to repair ΛCDM. It replaces its historical boundary conditions and accepts the evaluative burden that comes with doing so.

> **Status: v0.5.2 — a formal research formulation, not a cosmological model.**
> The programme's own [appraisal](3-prediction/appraisal.md) records it as **empirically unappraised**: 2 differential predictions ([PRD-001](traceability/claims/PRD-001.yaml), [PRD-002](traceability/claims/PRD-002.yaml)), neither tested; 1 non-discriminating consistency requirement; 4 accommodations, **none of which forbids anything**; 14 open problems; and **one of six evaluation gates arguably clear**. The ledger is generated on every build rather than asserted, and it is the honest starting point rather than a defect to be managed.

---

## How this repository is structured

A **Lakatosian research programme** governed by a **Popperian** standard, adopting the falsifiability ladder used by [Triadic Reality Theory](https://github.com/jdlongmire/triadic-reality-theory) and [CAC](https://github.com/jdlongmire/creation-actualization-cosmology). Each tier is more exposed to refutation than the one above, and the programme's work is to push claims *down* the ladder.

| Tier | Role | Contents |
|---|---|---|
| **[0-program-methods/](0-program-methods/)** | How the programme is run | [METHODOLOGY](0-program-methods/METHODOLOGY.md) · [ROADMAP](0-program-methods/ROADMAP.md) (the positive heuristic) · [research practices](0-program-methods/research-practices.md) · [VSOK](0-program-methods/vsok.md) · [ops](0-program-methods/ops/) |
| **[1-hypothesis/](1-hypothesis/)** | **Hard core** — immune by *decision*, and said so | [hard-core.md](1-hypothesis/hard-core.md) · [the paper](1-hypothesis/paper/FCD-v0.5.2.md) · [relation to CAC](1-hypothesis/relation-to-cac.md) |
| **[2-theory/](2-theory/)** | **Protective belt** — the adjustable work | [method](2-theory/00-method/) · [initial data](2-theory/01-initial-data/) · [dark sector](2-theory/02-dark-sector/) · [light cone](2-theory/03-light-cone/) · [time structure](2-theory/04-time-structure/) · [Bayesian](2-theory/05-bayesian/) · [open problems](2-theory/open-problems.md) |
| **[3-prediction/](3-prediction/)** | **Severe tests** — claims that forbid something | [discriminators](3-prediction/discriminators.md) · [appraisal](3-prediction/appraisal.md) |

Supporting: **[traceability/](traceability/)** (claim ↔ dependency ↔ prose audit, 47 claims, acyclic), **[references/](references/)**, **[reviews/](reviews/)**.

## The four axioms

1. **Contingency and triadic ground.** The universe is contingent and grounded in a non-contingent source that is necessarily logical, informational and actionable.
2. **Historicity.** Genesis records genuine historical events.
3. **Functional maturity, scoped.** Creative action produces immediately operational systems — the earth-facing sector is initialized mature; the deep cosmos is seed-initialized with genuine subsequent dynamics.
4. **Operational fidelity.** Post-deployment, creation behaves lawfully.

Full statement in [`hard-core.md`](1-hypothesis/hard-core.md). **Note what is absent:** no chronology, no Creation Week, no young-earth commitment. That absence is deliberate and load-bearing — see below.

## What the formalism actually is

**The deployment state** is Cauchy data $B_C = (\Sigma_C, h_{ij}, K_{ij}, \Psi, \Pi_\Psi)$ on a creation hypersurface, subject to the Hamiltonian and momentum constraints of general relativity. **The requirement set** $R$ is the declared set of functional requirements the deployed system must satisfy. **The admissibility set** $\mathfrak{A}_C(R)$ collects the deployment states satisfying $R$, the constraints, constitutive compatibility, and observational coherence — and **FCD is falsified if $\mathfrak{A}_C(R)$ is empty.**

Evaluation runs through **six ordered gates**: logical compatibility, constraint admissibility, constitutive compatibility, observational coherence, dynamical stability, and generative compression $K(R) \ll K(O)$. G1–G5 establish possibility; **G6 establishes non-arbitrariness and is the load-bearing element of the design claim.**

The apparatus is deliberately requirements-engineering shaped: $R$ is a requirement set, the gates are verification and validation stages, and the observable ledger is a traceability matrix.

## Two rules that bind against the programme's own interests

These are the anti-accommodation machinery, and both are **mechanized rather than trusted**.

**The observable ledger (Def. 3.6).** Every observable is classified in advance as a boundary datum (B), a dynamical consequence (D), or an explicit decomposition. **Unclassified observables may not be claimed as support**, and nothing may migrate to the boundary column after the fact. [`ledger_hygiene_check.py`](0-program-methods/ops/ledger_hygiene_check.py) reads the paper's own §7 table on every build and refuses an unclassified or unowned row. It found two real gaps on its first run.

**Scoped functional necessity (Def. 3.8).** Only *strong* necessity — the property must exist at initialization for some requirement to hold — licenses a maturity claim. *Coherence* licenses admissibility only. The schema requires the grade on every initialization claim, and the generated report prints the split.

**They fire, and here is where.** The JWST early-structure observations are [**declined**](traceability/claims/MTH-007.yaml) rather than claimed. The Bullet Cluster is recorded as [non-discriminating](traceability/claims/ACC-003.yaml) — it argues for *collisionless*, not for *created*. Encoding the SN 1987A neutrino burst in $B_C$ is [forbidden](traceability/claims/OPN-003.yaml), which is why extra-sector transients are the programme's second-hardest problem instead of a solved one. And radiometric [concordance structure](traceability/claims/OPN-002.yaml) is refused even though the radiogenic *heat* in the same rocks is licensed.

A necessity test that never returned "no" would not be a test.

## The two predictions

**[PRD-001](traceability/claims/PRD-001.yaml) — permanent direct-detection nulls.** The created collisionless component couples gravitationally only, so no coupling constant exists to be measured and the exclusion-limit progression terminates at zero. **Refuted by** a confirmed detection with a measured non-gravitational coupling, reproduced independently on a different target.

This is the programme's one novel-fact prediction about nature. **Its corroboration to date is zero and must stay zero**: nulls through 2026 were already known when the claim was registered, so the existing exclusion history is accommodation. Only future generations count. Exposure is high, confirmation yield is low, and the paper says so.

**[PRD-002](traceability/claims/PRD-002.yaml) — no extrasolar intelligence.** Intelligence exists where $R$ declares it; the seed-initialized deep cosmos carries no such requirement. **Refuted by** independently confirmed ETI or a technosignature outside the declared sector — a falsifier currently weakened by the fact that [the sector boundary has never been formally stated](traceability/claims/OPN-001.yaml).

[PRD-003](traceability/claims/PRD-003.yaml) (E-mode consistency) is registered and marked **non-discriminating**: the rival predicts the same thing, so it carries no differential weight and the build excludes it from the novel-content count. It is kept because it binds FCD to the expensive branch of the light-cone fork.

## The hardest problems, named

The programme registers these rather than leaving a reader to find them.

| | Problem |
|---|---|
| **1** | [**Chronometric concordance**](traceability/claims/OPN-002.yaml). Radiogenic *heat* is licensed as strong-necessity boundary data — mantle convection, tectonics, the geodynamo all require it. The *chronometric* signal is not: stable daughters contribute nothing thermally, and the signal lives in isochron slopes and cross-system concordance, which is correlated structure with no functional role. **Three exits are closed, two from the inside**: accelerated decay is self-defeating under the fine-tuning premise; [epistemic functions are inadmissible in R](traceability/claims/MTH-008.yaml); and [isotope blindness](traceability/claims/MTH-009.yaml) is a *structural* bar on any further function-based argument, not a failed search. **The remaining agenda is two-way** — rework A3's temporal scoping to admit real elapsed local time, or declare a standing anomaly. |
| **2** | [**Extra-sector transients**](traceability/claims/OPN-003.yaml). SN 1987A arrived as a light curve plus a coincident neutrino burst; GW170817-class events encode one history across independent channels. Boundary-encoding them asserts events that never occurred, which the ledger forbids. Every observed transient is therefore a genuine post-deployment event or a counterexample. |
| **3** | [**R has never been written down**](traceability/claims/OPN-006.yaml). Def. 3.3 requires the requirement set in advance of evaluation. This blocks G1, G2, the compression estimate and the boundary statement. **It needs no new physics — it needs a list**, and it is the highest-leverage unblocked task in the programme. |
| **4** | [**G6 has never been estimated**](traceability/claims/OPN-004.yaml). The design claim carries no number, and three of the four cautions binding the estimate cut against FCD. |

## Relation to CAC

[Creation Actualization Cosmology](https://github.com/jdlongmire/creation-actualization-cosmology) is a sibling programme by the same author with an overlapping core. **The cores nest, and not in the obvious direction.**

FCD's historicity axiom asserts that Genesis records genuine events *without* asserting a chronology. CAC's core adds Day Four as the actualization of the observable heavens, deep time as unnecessary, and a Creation Week. So **CAC's core entails FCD's and not conversely: FCD is the more general programme and CAC is a specialization of it.**

The consequence is live rather than bookkeeping. OPN-002's "real elapsed local time" branch is **available to FCD and closed to CAC**. A reader can accept FCD's architecture while rejecting a young-earth chronology.

Full statement, including the undischarged obligations and the reciprocity-gaming hazard, in [`relation-to-cac.md`](1-hypothesis/relation-to-cac.md) ([OPN-010](traceability/claims/OPN-010.yaml)).

## Methodological designism

FCD operates under **methodological designism** (MD): natural systems may be examined as engineered systems, with deployment-architecture hypotheses admissible and evaluated by the same gates as any rival. MD is *derived* from the triadic ground rather than stipulated — but two guards ship with it and both cut against the programme:

- The historical argument (Kepler, Boyle, Newton's General Scholium) cuts only **negatively**: it shows methodological naturalism is optional, and does not by itself justify MD. The positive justification is explanatory performance under the shared gates.
- **MD must never function as an explanation-stopper.** "Designed" is a constraint on admissible initial data, never a substitute for a mechanism or a ledger classification, and the ledger rule is binding on the programme's own advocates.

The dependency direction is acyclic and checked mechanically: ontology → method → evaluation, with no evaluative step re-entering as a premise.

## The research charter

Formal development runs under a chartered multi-model protocol ([`0-program-methods/charter.md`](0-program-methods/charter.md), charter-v0.3.2) with four binding features: **Rule 0** (every session package physically carries the ratified draft and full Decision Log, verbatim), **CANDIDATE status** on every model output until human ratification, **human ratification** of every Decision Log change, and **permanent adversarial pressure** with standing veto language.

Rule 0 is mechanized rather than trusted — [`session_package.py`](0-program-methods/ops/session_package.py) assembles each role package from the working tree, so a stale draft cannot reach a model through hand-assembly error. The charter's own enumerations are checked against the draft by [`charter_consistency_check.py`](0-program-methods/ops/charter_consistency_check.py); known divergences are recorded and owned at [`charter-reconciliation.md`](0-program-methods/charter-reconciliation.md) rather than silently fixed in either direction. The gateway configuration behind a work session — provider pins, the data-policy split, context headroom, the session record — is verified against the live model catalog before any session convenes, and [fails closed](0-program-methods/execution-environment.md) if it cannot be verified.

Two charter principles are registered as claims because they do real work against the programme's own interests: [epistemic functions are inadmissible in R](traceability/claims/MTH-008.yaml) (legibility, record-keeping and witness may not ground strong-necessity claims — admitting them would collapse the anti-Omphalos differentia), and the [isotope-blindness screening criterion](traceability/claims/MTH-009.yaml).

## Working in this repository

```bash
python3 0-program-methods/ops/research-start.py   # orientation briefing
python3 traceability/scripts/build.py             # validate claims, rebuild reports
python3 0-program-methods/ops/research-wrap.py    # end-of-session gate
```

Seven checks run on every build: traceability validation and acyclicity, [honest status](0-program-methods/ops/honest_status_check.py) (the appraisal must match the ledger), [accommodation hygiene](0-program-methods/ops/accommodation_hygiene_check.py) (every accommodation prices its rival), [ledger hygiene](0-program-methods/ops/ledger_hygiene_check.py), the [decision log](0-program-methods/ops/decision_log_check.py) (every unresolved decision must be a registered open problem), [charter consistency](0-program-methods/ops/charter_consistency_check.py) (Rule 0), and the [execution environment](0-program-methods/ops/environment_preflight.py) (every dispatched prompt has an assembler behind it). [Reciprocity](0-program-methods/ops/reciprocity_check.py) reports FCD's own burden — currently **23.5 claims per claim that forbids anything** — advisory, and printed in the same place the programme asks the rival's to be.

## What is and is not claimed

FCD is a candidate research programme, not a completed physical theory and not a quantitative rival to ΛCDM. Its hard core is held immune **by methodological decision** and rests on metaphysical and exegetical grounds argued elsewhere; it is not offered as a scientific claim, and this repository says so rather than blurring the point.

What must earn scientific standing is the belt and, above all, the predictions. Two exist. Neither has been tested. The gates are mostly unpassed, the requirement set is undeclared, and the compression claim carries no number.

That is the honest position, and the machinery in this repository exists to keep it from quietly improving on paper.

---

**Author:** James D. Longmire · ORCID [0009-0009-1383-7698](https://orcid.org/0009-0009-1383-7698) · jdlongmire@outlook.com

**Licence:** code Apache-2.0; prose and figures CC BY 4.0.

*Human-Curated, AI-Enabled (HCAE)*
