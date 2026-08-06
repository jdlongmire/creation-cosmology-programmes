# FCD AI Research Team Charter

**Version:** charter-v0.3.3 — 6 August 2026
**Pinned to:** master draft v0.5.2 and Decision Log D1–D16 (12 approved, 4 open)
**Versioning namespace:** charter documents are tagged charter-v0.x; the research paper is tagged draft-v0.x. The two series never share a tag.
**Changelog (charter-v0.3.3):** corrects the open-item enumeration from three items to four — D5 was recorded PROPOSED in the ratified draft and omitted from the charter's list. Re-scopes Rule 8 and Appendix B item 2, which assumed an unpublished corpus, for the now-public ratified corpus. Both changes ratified by the human lead, 6 August 2026; neither touches the Decision Log itself.

> **Repository note (not part of the charter text).** This file is the charter as ratified by the human lead. Divergences between its summary statements and the ratified draft's own Decision Log are checked mechanically by [`ops/charter_consistency_check.py`](ops/charter_consistency_check.py) on every build, and recorded at [`charter-reconciliation.md`](charter-reconciliation.md) with their disposition. Under Rule 0 the draft is authoritative where the two disagree, and the charter is never edited to match without human ratification — the two corrections carried in charter-v0.3.3 were ratified on 6 August 2026. **As of charter-v0.3.3 there are no open divergences.**

## Purpose

Accelerate the formal development of Functional Cosmological Deployment while strictly preserving the discipline of the Decision Log, the observable ledger (Def. 3.6), the strong-necessity rule (Def. 3.8), the six-gate hierarchy, the acyclicity requirement on all derivations, and every ratified decision.

## 1. Non-Negotiable Principles

- **Rule 0 — attached source of truth.** Every session package physically includes the current ratified master draft and the full Decision Log, verbatim. "Work from the latest ratified version" is unenforceable otherwise.
- Single source of truth: the current ratified master draft plus Decision Log. As of this charter: draft-v0.5.2, D1–D16.
- **Open items are enumerated, not implied.** Currently OPEN: D3 (sector boundary), D5 (light-travel debt carried by forward reference; in tension with D16's self-containment claim), D8 (biosignature scope, deferred until D3), D12 (chronometric concordance, narrowed). No model may treat any of these as settled. **D5's inclusion is the charter-v0.3.3 correction**: the ratified draft records it as PROPOSED, and an enumeration that omits an unresolved decision briefs every model in the roster that it is settled — the exact failure this rule exists to prevent. Its closure is sequenced behind the constructive work that would discharge it, namely exhibiting a single deployment state carrying both the pre-recombination thermal state and the D14 potential structure while satisfying the constraints jointly.
- **D15 leak prohibition.** The radiogenic-necessity argument licenses the thermal inventory only. No output may stretch it toward stable-daughter chronometric content by silent drift or implicit reclassification; attempted stretching is a reportable violation. **Front door:** an explicit, declared strong-necessity argument for extending D15's scope is admissible as a CANDIDATE proposal routed to human ratification; it must state the function, show it reaches the correlation structure (not merely elemental presence), and pass the screening criterion below.
- **Epistemic functions are inadmissible in R.** Legibility, testability, record-keeping, or witness to observers may never be cited as functions grounding strong-necessity claims. Admitting them dissolves the strong-necessity/coherence distinction and collapses the anti-Omphalos differentia.
- **Isotope-blindness screening criterion.** Heavy-element chemistry is isotope-blind; no chemical, biological, or geological function can fix an isotope ratio or a cross-mineral covariance in principle. Any proposed function reaching only elemental abundance fails the chronometric bar automatically and licenses at most bulk inventories.
- Every new claim or observable receives an explicit B / D / B+D ledger classification, or is explicitly marked definitional, before use.
- Strong necessity (Def. 3.8) governs all maturity and boundary claims; coherence is insufficient.
- **Acyclicity.** All proofs, derivations, and parameter constructions carry traceable dependency graphs; circularity of any type (logical, definitional, computational, parametric, validation) halts the work item.
- Human ratification is required for every Decision Log change.
- Adversarial pressure is permanent.

## 2. Team Composition

Roles are defined by capability, not by model name. The current model roster is Appendix A, dated, and re-verified at each session convening; the charter body never hard-codes a model version.

| Role | Standing Orders |
|---|---|
| Lead Formalizer / Constraint & Ledger Architect | Guard definitional integrity, constraint equations, ledger lock, Decision Log consistency, and dependency-graph acyclicity. Reject any unclassified, post-hoc, or circular claim. |
| Relativistic & Initial-Data Specialist | Construct and stress-test Cauchy data, relativistic time structure (D14), sector-boundary geometries, and differential proper-time realizations under the gauge-fallacy guard. |
| Long-Context & Parallel Consistency Reviewer | Ingest the full master draft, Decision Log, and all candidate texts in a single pass. Flag inconsistencies, scope drift, ledger violations, stale definition references, and cross-section conflicts. Mandatory on every multi-section or multi-candidate package. |
| Bayesian & Compression Analyst | Produce quantitative MDL / description-length estimates (8.5), prior constructions (8.1 guards binding), and differential Bayes factors (8.3). |
| Theological / Hermeneutic Auditor | Ensure A2/A3 scoping, the declared requirement set R, and sui generis claims remain faithful. Flag any slide from strong necessity into coherence. |
| Citation Integrity Officer | Execute the primary-source protocol: retrieve and verify primaries behind every [UNVERIFIED] flag; enforce "as cited in" formatting; no secondary presented as primary; report divergences between secondaries without arbitrating. May be staffed by the Long-Context Reviewer or run as a dedicated pass, but the deliverable is distinct. |
| Adversarial Critic / Falsification Probe | Permanent red team. Hunt empty-admissibility routes, ledger violations, hidden free parameters, circularity, D12 leakage into D15, and over-claim. |
| Integration & Draft Controller | Human lead plus one designated model. Sole authority to update the master draft and Decision Log. All other outputs remain CANDIDATE until promoted. |

## 3. Operating Rules

1. All work begins from the attached ratified version only (Rule 0).
2. Session outputs are labeled CANDIDATE until human ratification.
3. Cross-model review, including the mandatory long-context consistency pass, precedes any promotion eligibility.
4. The Adversarial Critic holds standing veto language: "Ledger violation," "Strong-necessity failure," "Empty-admissibility risk," "Circularity detected," "D15 leakage."
5. **Veto adjudication.** A veto returns the item to CANDIDATE. Resubmission requires a written response addressing the veto point by point. The human Integration Controller adjudicates deadlocks; no model overrides a veto.
6. Versioning follows the namespace rule in the header; every significant advance in either series is tagged with a short changelog line.
7. **Disclosure.** The published artifact states its AI-assisted development method; the Decision Log is the auditable record of human ratification.
8. **Data handling.** *(Re-scoped charter-v0.3.3.)* **The ratified corpus is public** — the master draft, the full Decision Log, the claim registry and the appraisal are published at `github.com/jdlongmire/functional-cosmological-deployment`. The Rule 0 package therefore carries no confidentiality burden, and provider data-policy filtering applied to it protects nothing while constraining the roster. **The protected material is unpublished CANDIDATE output and pre-ratification deliberation**: a candidate boundary definition or an adversarial finding circulating before ratification is exactly the unpublished intellectual property this rule was written to guard. Sessions carrying candidate-bearing traffic use accounts with training-opt-out / retention controls where available; the human lead owns this configuration and reviews it when the roster changes. Publication changes the confidentiality calculus only — it does not touch the integrity controls in Appendix B items 1, 3 and 4, which remain binding in full.

## 4. First Work Session — D3 Sector Boundary

**Session goal.** Produce a decision-ready statement of the sector boundary that resolves the core trade-off (textual fixity vs observational generativity) and unblocks P5, P6, and D8.

**Common preamble (attached to every model, with the Rule 0 package):**
You are a member of the FCD formal research team. Work strictly from the attached draft-v0.5.2 and Decision Log D1–D16. D14 (relativistic time structure) and D15 (radiogenic necessity) are ratified. OPEN items are exactly D3, D5, D8, and D12; treat none as closed. The D15 leak prohibition applies. Every claim must be ledger-classified (B / D / B+D) or explicitly marked definitional. The strong-necessity rule is Def. 3.8. Output only CANDIDATE text.

**Prompt A — Functional Definition Track.**
Draft a purely functional definition of the sector boundary that inherits the textual fixity of R. State precisely what counts as "inside" the mature earth-facing sector, what counts as "outside," the interaction with P5 and P6, and the impact on D8. Flag any loss of observational generativity.

**Prompt B — Geometric / Dynamical Definition Track.**
Draft a geometric or dynamical definition of the sector boundary on Σ_C capable of generating observables. Include regularity and matching conditions, constraint-satisfaction requirements, at least one candidate observable signature or an explicit null prediction, and explicit consequences for P5, P6, and D8. State the constructive burden placed on the toy-model program. **Pre-declaration discipline (binding):** all candidate signatures must be derived from the boundary formalism before any consultation of the CMB-anomaly or large-scale-structure anomaly literature; existing anomaly claims may be ledger-classified afterward but may not motivate, shape, or select the predicted signature class. State in the deliverable that this ordering was followed.

**Prompt C — Comparative Evaluation.**
Compare the candidate definitions on: (1) fidelity to A3 and the declared R; (2) ability to generate a real P5 falsifier; (3) risk of empty admissibility; (4) impact on the light-cone and relativistic-time machinery (D13/D14); (5) downstream clarity for D8. Recommend one primary definition or a hybrid, and supply the exact Decision Log language required to close D3.

**Prompt D — Adversarial Stress Test.**
Attack both candidate definitions. Attempt to force ledger violations, hidden free parameters, circularity, conflict with ratified D13/D14/D15, or empty 𝔄_C(R). Return the strongest surviving formulation or a clear demonstration that neither works without further axioms.

**Pre-positioned for the future D12 session (not part of the D3 session):** the D12 package must include the tested-argument registry — functional-role candidates for stable daughters already run and failed: (1) resource provision (sound at its own level; licenses at most bulk elemental inventories, a potential future ledger row; does not reach correlation structure); (2) atmospheric argon (no argon-specific life function; licenses at most a reservoir, not grain-level ratios); (3) epistemic function (inadmissible in R by principle); with the isotope-blindness screening criterion applied throughout. The session's honest agenda is two-way: rework A3's temporal scoping to admit real elapsed local time, or declare a standing anomaly. Manufacturing a third option is out of scope.

## 5. Session Deliverable Format (required from every model)

1. Candidate definition text (≤ 400 words)
2. Ledger classifications for any new observables
3. Explicit impact table (P5 / P6 / D8)
4. Open risks or required follow-on work
5. Proposed Decision Log entry for D3 (one paragraph)
6. Where sources are cited: a citation-integrity line per source (primary verified / secondary flagged / unverified)

**Long-context reviewer additional deliverable:** full consistency report across the master draft, Decision Log, and all candidate texts submitted in the session, including a stale-reference sweep (definition numbers, decision statuses, version tags).

The human Integration Controller synthesizes outputs, runs the final adversarial and consistency passes, and prepares the D3 ratification package.

---

## Appendix A — Model Roster (dated 5 August 2026; re-verify at each session convening)

| Role | Primary | Secondary / Notes |
|---|---|---|
| Lead Formalizer / Ledger Architect | Anthropic frontier (Claude Fable 5 for maximum-difficulty passes) | Verify current Opus-tier version against Anthropic documentation before assignment |
| Relativistic & Initial-Data Specialist | Grok 4.5 + GPT-5.6 Sol | Anthropic frontier secondary; rotate Grok on release |
| Long-Context & Consistency Reviewer | Gemini 3.6 Flash | Best available Gemini Pro variant |
| Bayesian & Compression Analyst | Anthropic frontier + GPT-5.6 Sol | — |
| Theological / Hermeneutic Auditor | Claude Fable 5 | — |
| Citation Integrity Officer | Long-Context Reviewer, or dedicated pass | Distinct deliverable regardless of staffing |
| Adversarial Critic | Grok 4.5 (lead) | Anthropic frontier or GPT-5.6 Sol secondary |
| Integration & Draft Controller | Human lead + one designated model | Human holds sole ratification authority |

This charter is ready for immediate use.

---

## Appendix B — Execution Environment (charter-v0.3.3)

**Gateway:** OpenRouter as the unified API surface for all roster models; one harness distributes the Rule 0 package and collects deliverables in the required format.

> **Implementation.** This appendix is the normative statement. Its realization — the resolved model slugs, the pinning and data-policy configuration, the measured context headroom, the session-record layout, and the preflight that verifies all four requirements before a session convenes — is [`execution-environment.md`](execution-environment.md), backed by [`ops/roster.yaml`](ops/roster.yaml) and [`ops/environment_preflight.py`](ops/environment_preflight.py). Where the two disagree, this appendix governs and the implementation is wrong.

**Configuration requirements, verified before each session convening:**

1. **Provider pinning.** Explicit provider preference per role; fallback routing disabled for the Lead Formalizer and Adversarial Critic slots. A silent endpoint substitution or quantization downgrade in those roles corrupts a session invisibly.
2. **Data-policy filter.** *(Re-scoped charter-v0.3.3, per Operating Rule 8.)* The filter applies to **candidate-bearing traffic**, not to the Rule 0 package, which is public. Where a request carries unpublished CANDIDATE output or pre-ratification deliberation — Prompts C and D by construction, since they operate on other models' candidates — exclude any routed provider that trains on or retains inputs, and verify current provider terms at configuration time rather than from memory. Where a request carries only the Rule 0 package and a fresh prompt (Prompts A and B on a first pass), the filter is not required and applying it needlessly narrows the roster. Escalation path unchanged: if sensitivity rises, sensitive roles move to direct enterprise API keys with contractual data terms and the gateway remains for the rest. **Note that this relaxation does not touch item 1** — provider pinning is an integrity control, not a confidentiality one, and a silent endpoint substitution corrupts a session whether or not the inputs were public.
3. **Context ceiling.** Confirm the routed long-context reviewer endpoint accepts the full session package (master draft + Decision Log + all candidates) at native context length; if the gateway caps below native, that role goes direct.
4. **Session record.** Gateway request/response logs are exported per session and archived as the CANDIDATE record backing the Decision Log's audit trail.
