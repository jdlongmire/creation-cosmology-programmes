# Φ₄ — The Day Four Functional Requirement Set

> **Tier 2 (protective belt).** Serves CAC. Claims: [DEF-001](../../traceability/claims/cac/DEF-001.yaml) · [MTH-001](../../traceability/claims/cac/MTH-001.yaml) · [OPN-013](../../traceability/claims/cac/OPN-013.yaml).
>
> **Draft, v0.1.** This file declares a requirement set and grades what it licenses. It does not settle the grading, and the grading it proposes costs the programme more than it gives.

## The gap this fills

[CRE-006](../../traceability/claims/cac/CRE-006.yaml) extends functional maturity to cosmology, and it is **unscoped**. Nothing downstream of it bounds what the Day Four state $S_4^*$ may be said to contain. FCD closed the corresponding hole two ways: [AXM-003](../../traceability/claims/fcd/AXM-003.yaml) scopes maturity by revealed function and seed-initializes the deep cosmos, and Def. 3.8 forces every maturity claim to declare a necessity grade, where only `strong` licenses a maturity claim at all. The [core map](../../traceability/core-map.yaml) records CRE-006 as CAC-only precisely because it lacks that scoping.

CAC has neither instrument. The consequence is measurable: of 43 CAC claims, **none carries a `necessity` field**, while 11 of FCD's do. The mechanism that makes FCD decline the JWST early-structure observations has no CAC counterpart, and CAC accordingly claims them ([ACC-004](../../traceability/claims/cac/ACC-004.yaml)).

Unscoped maturity is the Omphalos position and it is unfalsifiable: any observation whatever is absorbed by declaring it part of $S_4^*$. That is not a criticism from outside. It is the failure mode [`cac-open-problems.md`](../cac-open-problems.md) already names as the programme's degeneration watch-point, stated there as a question to ask on every belt result. This file makes it a rule that can be checked rather than a habit that must be remembered.

## The criterion

$$M_{S_4^*} \ \geq\ M_{\min}(\Phi_4)$$

where $\Phi_4$ is the set of functions commissioned on Day Four and $M_{\min}(\Phi_4)$ the minimum maturity profile those functions entail. A feature is licensed in $S_4^*$ **only insofar as it is required, or strongly entailed, by commissioned function.** Every other feature of the present heavens must be derivable from lawful post-$\Sigma_4$ dynamics under [CRE-005](../../traceability/claims/cac/CRE-005.yaml), or the programme owes an account of it, or the programme stands falsified in that respect.

Hull, not barnacle. Seaworthiness entails a hull, ballast and provisions; it entails nothing about barnacles on the keel, and a vessel launched with them raises a question the commissioning specification cannot answer.

The criterion is not bookkeeping appended to functional maturity. It is the substance of the reply to Kingsley's objection, which [CRE-007](../../traceability/claims/cac/CRE-007.yaml) currently asserts and which the [Origins Framework](../../1-hypothesis/cac/origins-framework.md) argues for configurations but not for records of completed processes ([OPN-010](../../traceability/claims/cac/OPN-010.yaml)). A loosely bounded maturity claim has no principled answer to the objection in its strongest form: *did the act include structures serving no commissioned function whose natural evidential significance indicates events that never occurred?* Under this criterion such a structure is by construction not entailed by $\Phi_4$ and therefore not licensed. The tighter the bound, the less room $S_4^*$ contains for the offending class of feature.

## The construction rule (anti-circularity)

$\Phi_4$ takes its content from exactly two sources:

1. **The textual specification** of commissioned operability — Genesis 1:14–19, read under [HER-001](../../traceability/claims/cac/HER-001.yaml) (Earth-local frame) and [HER-002](../../traceability/claims/cac/HER-002.yaml) (covenantal function, not formation history).
2. **Systems minimums** — the conditions any candidate system must satisfy to be dynamically self-sustaining and to keep the Day Three biosphere operating from its first moment.

What $\Phi_4$ may **not** do is take its content from inspection of the astronomical record, with observed features then declared retrospectively to have been required. That procedure presupposes the conclusion the criterion exists to test. It is a validation circularity in the sense of [`research-practices.md`](../../0-program-methods/research-practices.md), and any application of the criterion that commits it **voids the criterion for that application**. Registered as [MTH-001](../../traceability/claims/cac/MTH-001.yaml), stated as a standing rule of the programme rather than as a concession, because the programme's empirical content depends on it.

The rule has a sharp practical form. Whenever a candidate requirement is proposed, ask: *would this requirement have been written down by someone who had read Genesis 1 and knew general systems constraints, but had never looked through a telescope?* If not, it is not a requirement. It is an observation being laundered into one.

## The requirement set

Eight requirements. Warrant is `text` (Genesis 1:14–19) or `systems` (self-sustaining-operation minimum). The necessity column is Def. 3.8's grade applied to the requirement itself: `strong` means some commissioned function fails outright without it.

| id | Requirement | Warrant | Necessity |
|---|---|---|---|
| r₄.1 | **Separation of day and night at Earth.** A dominant directional source, relative rotation, and geometry such that the far hemisphere is dark. | text (v. 14, 18) | strong |
| r₄.2 | **Illumination of Earth's surface.** Radiant flux at Earth in band and intensity sufficient for the Day Three vegetation already commissioned to photosynthesize. | text (v. 15, 17) + systems | strong |
| r₄.3 | **A lesser light ruling the night.** A near body, illuminated and phased, visible at night. | text (v. 16) | strong |
| r₄.4 | **Signs.** Celestial markers recognizable and stable in relative configuration over human observational timescales. | text (v. 14) | strong |
| r₄.5 | **Seasons.** An annual cycle of terrestrial insolation — obliquity plus revolution. | text (v. 14) | strong |
| r₄.6 | **Days.** A regular, countable diurnal period; rotation rate stable enough to reckon by. | text (v. 14) | strong |
| r₄.7 | **Years.** A regular, countable annual period; the Earth–Sun–Moon system dynamically stable over historical timescales. | text (v. 14) + systems | strong |
| r₄.8 | **Thermal and radiative habitability.** Mean surface conditions in the liquid-water range, and no sterilizing flux, so that the Day Three system persists. | systems | strong |

Two notes on grading. r₄.8 has no direct textual warrant and is graded `strong` on the systems limb: a Day Four state that extinguishes the Day Three biosphere has not commissioned anything. r₄.7's stability requirement has real content and is not a formality — a configuration with a resonance instability on historical timescales fails the reckoning function even if every instantaneous value is right.

**Φ₄ is terrestrial in its entirety.** Every function in Genesis 1:14–19 is stated relative to Earth: light *upon the earth*, signs and seasons *for* the observer, rule *of* the day and night. That is not a limitation imposed on the text from outside; it is what the text says, and [HER-001](../../traceability/claims/cac/HER-001.yaml) already registers it. The scope of $\Phi_4$ follows from the scope of the commissioning language, and the whole force of the criterion depends on not quietly widening it.

## What Φ₄ licenses

| Candidate content of $S_4^*$ | Grade | Basis |
|---|---|---|
| Solar luminosity, spectrum, mass, and Earth–Sun geometry within the photosynthetic and thermal window | **strong** | r₄.1, r₄.2, r₄.8 |
| Lunar mass, orbit, albedo, phase geometry | **strong** | r₄.3; and via obliquity stabilization, r₄.5/r₄.7 (argued, not established) |
| Earth's rotational and orbital angular momentum as initialized kinematic state | **strong** | r₄.1, r₄.5, r₄.6, r₄.7 |
| An atmosphere transmitting in the visible band | **strong** | r₄.2 |
| A stellar field *as seen from Earth* — enough stars, distributed and fixed enough to serve as signs | **strong** | r₄.4 |
| Radiation from those sources present *in the terrestrial neighbourhood* on Day Four | **strong** | r₄.2, r₄.4 — the text commissions light upon the earth *on that day* |
| Dynamical stability of the local system over historical timescales | **strong** | r₄.7 |

Note what the fifth and sixth rows do and do not say. r₄.4 is a requirement on the **appearance at Earth** — on the arriving radiation field — not on the interiors, evolutionary states, or histories of the sources. This is the sharpest consequence of holding Φ₄ to the text: the commissioned function is discharged by what reaches the observer.

## What Φ₄ does not license

Each row below appears in the global-actualization proposal under review and **none is entailed by any requirement in $\Phi_4$.** Under Def. 3.8 these grade `coherence` at best, which licenses admissibility and never maturity.

| Candidate content | Grade | Why not |
|---|---|---|
| Stellar interior structure of distant stars — chemical gradients, nuclear abundance profiles, magnetic fields, rotation | coherence | No Day Four function references the interior of any star but the Sun, and the Sun's interior is licensed only to the depth that r₄.2 and r₄.8 constrain its output |
| The cosmic microwave background — near-blackbody spectrum, acoustic peak structure, polarization | coherence | No commissioned function references it. This is where a "or by constraint satisfaction" licensing clause would do its work, and it is exactly the clause the criterion refuses |
| Large-scale structure — filaments, voids, the galaxy correlation function | coherence | Not a sign, not a season, not illumination. Already the registered degeneration watch-point at [OPN-006](../../traceability/claims/cac/OPN-006.yaml) |
| Light in transit at cosmological distance encoding specific antecedent events — supernova light curves, lensing time delays, variable-star cycles | **declined** | r₄.2/r₄.4 require illumination and visible configuration at Earth, not a record of events at $10^9$ ly. This is [OPN-010](../../traceability/claims/cac/OPN-010.yaml) and $\Phi_4$ does not discharge it — see below |
| Primordial light-element abundances | coherence | No function references them |
| Dark-sector components | coherence | [ACC-005](../../traceability/claims/cac/ACC-005.yaml) already holds this at "may reflect"; the criterion holds it there |
| Global entangled states and relational correlations across the cosmos | coherence | Nonseparability is a conceptual precedent for a globally specified state, not a commissioned function |
| The distance–redshift relation itself | coherence | [PHY-002](../../traceability/claims/cac/PHY-002.yaml)'s created-geometry account is a belt hypothesis and stays one |

The in-transit row is graded `declined` rather than `coherence` deliberately, and it is the one place this file goes further than admissibility. A supernova light curve is not a configuration; it is a process apparently completed. Encoding it asserts an event, and an asserted event that never occurred is the one class of content [CRE-007](../../traceability/claims/cac/CRE-007.yaml) cannot absorb. FCD reaches the same verdict from its own core and calls it out explicitly at [OPN-003](../../traceability/claims/fcd/OPN-003.yaml). Declining it here does not solve OPN-010; it forbids the cheapest way of appearing to.

## What this costs, stated plainly

$\Phi_4$ licenses far less than the observable heavens contain. Everything in the second table must therefore come from post-$\Sigma_4$ lawful dynamics under CRE-005 — and on a Creation Week chronology, post-$\Sigma_4$ dynamics do not produce a microwave background, large-scale structure, stellar evolutionary sequences, or primordial nucleosynthesis.

So the criterion does not solve the programme's hardest problem. **It converts an unfalsifiable licensing move into a named debt**, and the debt is large. That is the intended result and the file should not be read as claiming otherwise. An instrument whose first output is a bill against the programme that adopted it is doing the job; one that licensed whatever the programme already wanted would not be.

Two existing CAC claims are directly affected and are **proposed for re-grading rather than re-graded here**, because a necessity downgrade is a research decision and not an editorial one:

- [PHY-004](../../traceability/claims/cac/PHY-004.yaml) — the microwave background under discrete actualization. Under $\Phi_4$ this is `coherence`, not `strong`.
- [ACC-004](../../traceability/claims/cac/ACC-004.yaml) — high-redshift structural maturity is expected. Under $\Phi_4$, CAC has no more licence to bank JWST early structure than FCD does, and FCD [declines it](../../traceability/claims/fcd/MTH-007.yaml).

Both sit inside [OPN-013](../../traceability/claims/cac/OPN-013.yaml).

## What Φ₄ forbids

Per the ROADMAP's standing instruction, the question every belt step must answer. This one forbids three things, all internal:

1. **Citing initialization as the account of any observable not entailed by $\Phi_4$.** The move is available only with a necessity argument from a named requirement, and there are eight of them.
2. **Expanding $\Phi_4$ by inspection of the record.** MTH-001; the expansion voids the criterion for that application.
3. **Asserting completed processes into the initial state.** The declined row above.

None of these forbids an *observation*, so none of it is novel content and none of it moves the appraisal toward progressive. It is a restriction on the programme's own explanatory licence, and it is logged as coherence work in exactly the terms the ROADMAP requires.

## Residues

- **The necessity arguments are sketched, not made.** Each `strong` grade in the first table asserts that a commissioned function fails without the content. Seven of them are close to self-evident; the lunar obliquity-stabilization limb of r₄.5/r₄.7 is a real argument from the dynamical literature and is currently `argued` on recollection rather than verified against primaries. It is owed a citation pass under [`references/cac-verification-status.md`](../../references/cac-verification-status.md).
- **The boundary of r₄.2's "Sun's interior to the depth its output constrains"** is not sharp, and a critic will press exactly there. It wants a statement in terms of which stellar-structure parameters are fixed by an output specification and which are free.
- **$\Phi_4$ says nothing about Days One through Three or Five through Six.** The same exercise is owed for each phase before anything like a whole-week $\Phi$ exists.
- **The relation to FCD's $R$ ([OPN-006](../../traceability/claims/fcd/OPN-006.yaml)) is unexamined.** FCD's requirement set is undeclared and named there as its single highest-leverage unblocked task. $\Phi_4$ is a CAC-side instance of the same object at one phase. Whether it is a specialization of $R$ or an independent construction is a question the [nesting](../../1-hypothesis/nesting.md) argument should answer and currently does not.

---

*Human-Curated, AI-Enabled (HCAE)*
