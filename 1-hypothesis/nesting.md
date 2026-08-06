# Relation to Creation Actualization Cosmology (CAC)

> **Tier 1.** Registered as [OPN-010](../traceability/claims/fcd/OPN-010.yaml) — **undischarged**. This file states the relation; the machinery that would keep the two programmes from drifting does not yet exist, and the honest status is that this is a position paper about a relationship rather than a settled interface.

[Creation Actualization Cosmology](https://github.com/jdlongmire/creation-actualization-cosmology) is a separately standing research programme by the same author, stood up 2026-08-03. It shares this programme's ontological ground, overlaps its hard core, and works much of the same belt. Anyone reading both will ask how they relate. The answer matters more than it looks, because getting it wrong in either direction has a cost.

## The cores nest, and they nest the opposite way from the first impression

A Lakatosian programme is individuated by its **hard core**. Comparing the two cores directly:

| Commitment | FCD | CAC |
|---|---|---|
| Contingency requires a non-contingent logical, informational, actionable ground | A1 | CRE-009 |
| The creation narrative records genuine historical events | A2 | CRE-001 |
| Creation is actualization, not the culmination of prior natural process | *implied by A3* | CRE-002 |
| Functional maturity of the created order | A3 | CRE-003, CRE-006 |
| Post-creation the universe runs on stable law | A4 | CRE-005 |
| Operational completeness is not deception | *derived, §12.3* | CRE-007 |
| Methodological designism | MD, §2 | EPI-002 |
| **Day Four is the actualization of the observable heavens** | **absent** | CRE-004 |
| **Deep time is not necessary** | **absent** | CRE-008 |
| **Apparent age is prior-dependent, not observed** | **absent** | EPI-001 |
| **A Creation Week chronology** | **absent** | assumed throughout |

The first impression on reading FCD after CAC is that FCD is CAC's protective belt formalized, and therefore that it should have been developed inside the existing repository. That impression is wrong, and the reason is in the last four rows.

**FCD's A2 asserts historicity without asserting a chronology.** It says Genesis records genuine historical events and that "stretching out the heavens" denotes an actual creative act. It does not say when, it does not commit to Day Four as the actualization of the observable heavens, and it nowhere holds that deep time is unnecessary. CAC's core says all three.

So **CAC's core entails FCD's, and not conversely**. FCD is the *more general* programme; CAC is a specialization of it obtained by adding a chronology commitment. A weaker core is a different core, and Lakatos individuates by the core — so these are two programmes, not one programme in two repositories.

## The consequence that is not merely bookkeeping

The nesting has a live consequence, and it shows up at the hardest problem either programme has.

[OPN-002](../traceability/claims/fcd/OPN-002.yaml) — the chronometric concordance structure that PHY-005's thermal-necessity argument does not cover — has two remaining live branches. Branch (a) is **real elapsed local time**, which requires rethinking A3's scoping.

**That branch is available to FCD. It is not available to CAC.** CAC's CRE-008 and its Creation Week chronology close it by construction; FCD's core does not. If FCD ever takes branch (a), the two programmes genuinely part company rather than diverging in emphasis, and a reader who accepts FCD is not thereby committed to a young earth.

This is the substantive reason for two repositories rather than one, and it is worth stating plainly because it also names a different audience. A reader can accept FCD's architecture — functionally specified Cauchy data, the six gates, the observable ledger — while rejecting the chronology CAC holds. Collapsing FCD into CAC would forfeit that reader, and would do so silently.

## What FCD brings that CAC says it lacks

CAC's own registry names its central open problem as [OPN-011](https://github.com/jdlongmire/creation-actualization-cosmology/blob/main/traceability/claims/OPN-011.yaml): *the programme has no likelihood function.* It has not specified what a discretely actualized cosmos should be expected to look like, in what respects, with what distribution — and absent that, any observation is absorbable by "your priors generated that inference," which forbids nothing and is why its progressiveness ledger reads zero novel-fact predictions.

FCD's Section 8 is a likelihood-shaped object, and Section 5.1 produces the thing CAC's ledger has been starving for: [PRD-001](../traceability/claims/fcd/PRD-001.yaml), a novel-fact prediction about nature with a clean falsifier.

**Whether FCD's Section 8 is offered as an answer to CAC's OPN-011 is the author's call and is not assumed here.** It is recorded in OPN-010 as owed, not as done. Two cautions if it is offered:

1. FCD's Section 8 is a *framework*, not a computed comparison. Its own [OPN-011](../traceability/claims/fcd/OPN-011.yaml) records that the prior families are unfixed and the worked Bayes factor is uncomputed. Offering an unrun framework as the answer to a demand for a likelihood function would move the problem, not solve it.
2. The likelihood is FCD's under FCD's core. CAC would have to show that the same construction survives the addition of its chronology commitments, which is exactly where D12 bites hardest.

## The real hazard: shared belt with no declared owner

Both programmes work the same belt content — light travel, chronometers, the dark sector, the entropy relocation, the transient-signal problem. Both carry full traceability machinery that will attest, on every build, to whatever each repository currently says.

That is the failure mode, and it is silent: **a revision landed in one repository leaves the other asserting a superseded position with mechanical confidence.** A generated report is more convincing than prose and no more current than its inputs.

There is a second and subtler hazard. CAC mechanizes **methodological reciprocity** — [`reciprocity_check.py`](https://github.com/jdlongmire/creation-actualization-cosmology/blob/main/0-program-methods/ops/reciprocity_check.py) reports its own burden trajectory on every build, so that the programme's own accumulation is visible in the same place it asks the rival's to be. FCD inherits the instrument. But **an instrument that measures one repository can be gamed by two**: auxiliary structure relocated to a sibling repository reduces the measured burden of both while increasing the actual burden of the joint position. Neither repository's check would notice, and the relocation would feel like tidying.

## What is owed

Three things, none of them done:

1. **A declared owner for each piece of shared belt content**, so a revision has exactly one home and the other repository imports it by reference rather than restating it.
2. **A statement on CAC's side that the cores nest.** CAC's registry does not currently record the relation at all. A nesting claim asserted in one direction only is not a shared interface; it is this repository's opinion about another one.
3. **A decision on whether Section 8 is offered as an answer to CAC's OPN-011**, with the two cautions above attached if it is.

Until those land, treat every cross-programme claim in either direction as provisional, and check the other repository's current state rather than trusting a summary — including this one.

## Precedent

CAC faced the structurally identical question about its relation to [Triadic Reality Theory](https://github.com/jdlongmire/triadic-reality-theory) and resolved it as **common ontology, divergent belts** (its OPN-008), on the strength of TRT's own registered refutation rather than on a compromise. The disposition is worth copying, including the part that was uncomfortable: CAC recorded that the finding cost it a claim in its own paper, rewriting "naturally derives from" to "adopts the ontology of."

The same standard applies here. If the nesting analysis above costs FCD something — and it does, since it means FCD cannot borrow CAC's exegetical work without inheriting commitments its core does not carry — that cost is recorded rather than absorbed.
