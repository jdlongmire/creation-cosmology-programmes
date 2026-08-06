# ROADMAP — the Positive Heuristic

> Lakatos's **positive heuristic**: the articulated plan for developing refutable variants of the core, bound to the open-problem claims that realize each item, with the critical path named.

## The ordering principle, stated first because the natural instinct is wrong

The instinct is to build the formalism up — constraints, toy models, action classes — and arrive at the predictions with a mature apparatus. **The Lakatosian instinct is the opposite: look for content that forbids something early, even in crude form**, because a programme that cannot say what would refute it has not yet begun however much machinery it accumulates.

FCD arrives with two differential predictions already, which is a better start than the sibling programme had. The risk here is therefore not "no content" but **content that stalls**: two predictions whose tests are run by other people's experiments on other people's schedules, while the programme's own gates stay unpassed.

So the standing instruction is: **at every belt step, ask what the step forbids. If the answer is "nothing," the step is coherence work and is logged as such.**

## The critical path is R

[OPN-006](../../traceability/claims/fcd/OPN-006.yaml) — **the requirement set R has never been written down**. Def. 3.3 requires it in advance of evaluation; the paper supplies one example and no roster.

It gates, directly:

- **G1** (is R internally consistent? — unanswerable without R)
- **G2** and the toy-model programme (constructing $B_C$ satisfying R)
- [OPN-004](../../traceability/claims/fcd/OPN-004.yaml), the MDL estimate, which cannot measure $K(R)$ without R
- [OPN-013](../../traceability/claims/fcd/OPN-013.yaml), the constants partition, which assigns constants *to* R
- [OPN-001](../../traceability/claims/fcd/OPN-001.yaml), the sector boundary, which is a statement about where R applies

It requires no new physics and no new mathematics. It requires writing a list, and it is the single highest-leverage unblocked task in the programme.

**One sequencing warning.** The temptation is to build the toy models first and derive R from what turns out to be constructible. That inverts Def. 3.3 and is a Guard 2 violation *by workflow* rather than by intent — R tuned to what worked is R tuned to the observations, and no referee can distinguish it retrospectively from R declared honestly. Write R first.

## The two closing windows

Both are cheap, both increase exposure, and both expire.

| Item | Why it closes |
|---|---|
| [OPN-005](../../traceability/claims/fcd/OPN-005.yaml) — declare the $w(z)$ relaxation family | DESI-class results are tightening $w(z)$ now. A family declared *after* the data lands is an accommodation however sincerely it was held, and Guard 2 cannot distinguish the two retrospectively. Declaring it promotes ACC-004 from the non-progressive list to a third prediction. |
| [OPN-008](../../traceability/claims/fcd/OPN-008.yaml) — decide the biosignature scope | Costs a decision, not research. Both answers are respectable *now*; neither is respectable after the first credible biosignature claim, and transmission spectroscopy makes that a matter of years. |

## The calculation that might be fatal, and should therefore run early

[OPN-009](../../traceability/claims/fcd/OPN-009.yaml) — the dilation history's flux and thermal loading. PHY-004 needs a proper-time ratio of order $10^5$–$10^6$, which needs near-critical potentials; incoming deep-cosmos radiation during that epoch arrives blueshifted and time-compressed, and the observed 2.725 K sky constrains the integrated redshift history.

This is well-posed, needs no new concept, and is immediately attemptable. **It may well come out fatal to PHY-004** — and PHY-004 is the only live branch of OPN-003's transient trilemma, so the calculation decides whether the programme's chronology limb stands.

A falsifiable test that can overrule a proposal is worth more than the argument for it. D14 was approved on a structural argument; this is the test of that argument, and it should run before anything else is built on top.

## Sequencing (indicative, revised each PI)

**PI-1 — stand the programme up and declare what it requires.** Register the claims (done). Mechanize the ledger, decision-log and charter-consistency rules (done). Stand up the execution environment (done — [`execution-environment.md`](../execution-environment.md)). Close the charter/draft divergences (done, ratified 2026-08-06 as charter-v0.3.3; the charter now enumerates four open decisions, D3/D5/D8/D12, matching the draft). **Declare R.** Fix the specific gravitational-entropy functional. Retrieve the primary sources currently marked UNVERIFIED.

**The first chartered work session is D3**, per [`charter.md`](../charter.md) §4. It is convened, not improvised: `environment_preflight.py --session D3` verifies Appendix B against the live catalog, then `session_dispatch.py --session D3` dry-runs it and `--confirm-spend` sends it. D5's own closure is sequenced into PI-3, behind the constructive work that would actually discharge it.

**PI-2 — spend the closing windows and run the fatal check.** Declare the $w(z)$ family. Decide the biosignature scope. Run OPN-009. Classify the Hubble tension ([OPN-014](../../traceability/claims/fcd/OPN-014.yaml)) or demote the §8.3 tension-trajectory bullet, which is currently unfalsifiable as stated.

**PI-3 — make G2 real.** Constraint solver for T2 (the simpler binary stellar problem) before T1. Write the Hamiltonian and momentum constraints with the created component's stress-energy included. Exhibit a single deployment state carrying both the pre-recombination thermal state and PHY-004's potential structure — which discharges [OPN-012](../../traceability/claims/fcd/OPN-012.yaml) and G2 together.

**PI-4 — put numbers on the design claim.** The MDL estimate ([OPN-004](../../traceability/claims/fcd/OPN-004.yaml)) with assumptions tabulated and sensitivity stated. The cumulative Bayes factor over the direct-detection null sequence ([OPN-011](../../traceability/claims/fcd/OPN-011.yaml)), **published whatever it says** — the likely result is unflattering, since nulls are multiply realizable under the rival.

**Unscheduled, and the option space has narrowed rather than widened:** [OPN-002](../../traceability/claims/fcd/OPN-002.yaml). Under charter-v0.3.2 the search for a strong-necessity argument covering the chronometric structure is **closed in principle, not merely unfinished**. [MTH-009](../../traceability/claims/fcd/MTH-009.yaml)'s isotope-blindness criterion is a structural bar — functions select on chemistry, chemistry selects on electronic structure, and the signal lives in neutron number and cross-mineral correlation — and [MTH-008](../../traceability/claims/fcd/MTH-008.yaml) independently rules out the epistemic escape.

**The agenda is therefore two-way, and manufacturing a third option is out of scope:**

1. **Rework A3's temporal scoping** to admit real elapsed local time. Available to FCD and closed to CAC, since FCD's A2 carries no chronology.
2. **Declare a standing anomaly.** Record that the programme has an observation it cannot classify under its own rules, and carry the cost openly.

Branch 2 is a legitimate scientific position rather than a process failure, and the [appraisal](../../3-prediction/fcd/appraisal.md) is written so it can be stated as one. The option that is *not* available is relaxing Def. 3.6 or Def. 3.8 to absorb the observation, which would end the programme's answer to the accommodation objection. Between an admitted anomaly and a dissolved differentia, the anomaly is the better outcome.

**Owed first:** quantify MTH-009. The criterion is argued, not computed, and it is now load-bearing for the whole two-way framing. The rigorous form states the mass-dependent fractionation magnitudes actually available and shows them orders of magnitude short of an isochron slope.

## Two items the paper contains that are not yet work

- **§5.5 is a stub.** The contrast with bounce cosmologies and Hartle–Hawking is gestured at. "Before $\Sigma_C$ is a category error" is a position, not an engagement with rivals answering the same boundary question.
- **§8.3's tension-trajectory bullet is unfalsifiable as stated**, and the paper says so. State it precisely over a declared future data set, or demote it to heuristic and stop citing it. Leaving it in its current form is the option that is not available.
