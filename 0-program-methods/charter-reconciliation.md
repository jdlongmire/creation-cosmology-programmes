# Charter ↔ Draft Reconciliation

> **Tier 0.** Under Rule 0 the ratified master draft plus its Decision Log is the single source of truth. This file records every known divergence between [`charter.md`](charter.md)'s summary statements and the draft's own text, with an owner and a disposition for each.
>
> Enforced by [`ops/charter_consistency_check.py`](ops/charter_consistency_check.py), which re-derives the Decision Log statuses from the draft on every build and fails on any **undeclared** divergence. A divergence recorded here under an `## Open divergence` heading passes the check; a divergence that appears without being recorded does not.
>
> **The charter is not edited to match the draft, and the draft is not edited to match the charter.** Both changes require human ratification (Charter §1, "Human ratification is required for every Decision Log change"). This file is the holding pattern between detection and ratification.

## Why this file exists rather than a silent fix

Charter §1 states: *"Open items are enumerated, not implied... No model may treat any of these as settled."* An enumeration that is wrong is precisely the failure that rule guards against — worse than no enumeration, because it carries the authority of an explicit list.

The correct response to finding one is therefore neither to quietly correct the charter nor to quietly ratify the draft. It is to make the divergence loud, owned, and mechanically checked until a human closes it.

**Status as of 2026-08-06: no open divergences.** Both divergences detected at charter ingestion were ratified by the human lead and are recorded below as closed. The closed records are kept rather than deleted — the reasoning is the audit trail, and a future divergence on the same point should find the prior disposition rather than re-derive it.

**Heading convention, and why it is load-bearing.** `charter_consistency_check.py` whitelists a divergence only when it appears under a heading matching `## Open divergence <n> — ...`. Closed items are re-titled `## Closed divergence <n>`, which removes them from the whitelist. This is deliberate: leaving a settled item under an "Open" heading would silently permit a *future*, genuine divergence on the same decision to pass the gate unnoticed. A closure that widens the gate is not a closure.

---

## Closed divergence 1 — D5 status and the "3 open" count

**Detected:** 2026-08-05, at charter ingestion.
**Closed:** 2026-08-06 — **route 2 ratified by the human lead**. Carried in charter-v0.3.3.
**Owner:** [OPN-012](../traceability/claims/fcd/OPN-012.yaml), which remains open; the *divergence* is closed, the *decision* is not.

### The divergence, as detected

| Source | Said |
|---|---|
| `charter.md` header (v0.3.2) | "Decision Log D1–D16 (**13 approved, 3 open**)" |
| `charter.md` §1 (v0.3.2) | "Currently OPEN: **D3** (sector boundary), **D8** (biosignature scope), **D12** (chronometric concordance)" |
| `charter.md` §4 preamble (v0.3.2) | "OPEN items are **exactly D3, D8, and D12**" |
| **The ratified draft, D5 row, verbatim** | **"PROPOSED: forward reference only"** |

13 approved + 3 open = 16, so the charter counted **D5 among the approved**. The draft's own Decision Log does not say APPROVED for D5; it says PROPOSED. Re-deriving statuses mechanically from the draft yields **12 settled, 4 unresolved: D3, D5, D8, D12.**

Under Rule 0, the draft is authoritative. The charter's count was off by one, and the missing item was D5.

### Why this was not bookkeeping

D5 is substantively unresolved, and the repository already records why. D5 resolved the light-travel-time debt to a **forward reference only** — the synchrony and dilation machinery is carried by an external framework rather than developed in the paper. D16, which *is* approved, declares this paper **self-contained and the sole public artifact**.

Those two decisions are in tension at the most-scrutinized point in the argument: a paper claiming self-containment forward-references its answer to the first objection every reader raises. D14 reduced the tension by making the dilation resource native to the Cauchy formulation, but **reduction is not discharge** — the §5.6(d) residual (the dilation history must *mesh* with the initial radiation data) is stated without being demonstrated.

Marking D5 approved by arithmetic would have settled that tension by a counting convention.

### Disposition

**Route 2 ratified:** the charter now enumerates four open items (D3, D5, D8, D12) and states the count as 12 approved / 4 open. The rejected alternative was ratifying D5 to APPROVED with the forward-reference disposition standing, which would have required qualifying D16's self-containment claim in the same pass.

**D5's closure is sequenced behind the constructive work that would discharge it:** exhibiting a single deployment state carrying both the pre-recombination thermal state and PHY-004's potential structure, satisfying the constraints jointly. That demonstration discharges D5 and gate G2 together, and it is the same demonstration [OPN-006](../traceability/claims/fcd/OPN-006.yaml) needs. Until it exists, D5 is genuinely proposed rather than approved, and every session package says so.

**Cost of this route: none to the argument.** The charter now tells the roster the truth about what is unsettled, which is what §1 asked for.

---

## Closed divergence 2 — the corpus is no longer unpublished

**Detected:** 2026-08-05, at charter ingestion.
**Closed:** 2026-08-06 — **re-scoping ratified by the human lead**. Carried in charter-v0.3.3 (Rule 8 and Appendix B item 2).
**Owner:** this file.

### The divergence, as detected

Charter §3 Rule 8 (v0.3.2) stated: *"The corpus is unpublished intellectual property circulating across multiple providers."* Appendix B item 2 built a data-policy filter on that premise, with an escalation path for rising corpus sensitivity.

**The master draft was published on 2026-08-05** at `github.com/jdlongmire/functional-cosmological-deployment`, PUBLIC, along with the full Decision Log, the claim registry and the appraisal. The Rule 0 package — draft plus Decision Log verbatim — is world-readable.

### What this changed, and what it did not

**Reduced:** the confidentiality rationale for provider data-policy filtering *as applied to the Rule 0 package itself*. A provider training on a public GitHub repository is not a disclosure event. Excluding retention-unfriendly providers on this ground alone over-constrained the roster for no protection.

**Unchanged and still binding:**

- **Unpublished CANDIDATE outputs.** Session deliverables are unpublished by construction until ratified, and they are the part with genuine sensitivity — a candidate D3 boundary definition circulating before ratification is exactly the unpublished IP Rule 8 was written to protect.
- **Appendix B item 1, provider pinning.** This has nothing to do with confidentiality. Silent endpoint substitution or a quantization downgrade in the Lead Formalizer or Adversarial Critic slot corrupts a session invisibly, and publication does not touch that risk at all.
- **Appendix B item 3, context ceiling**, and **item 4, session record**. Both are integrity controls, not confidentiality controls.

### Disposition

Rule 8 now states that the ratified corpus is public and that **unpublished CANDIDATE output and pre-ratification deliberation are the protected material**. Appendix B item 2's filter applies to **candidate-bearing traffic** rather than to the Rule 0 package.

Operationally this splits the roster by prompt, not by role: Prompts A and B on a first pass carry only the public package and a fresh prompt, so the filter is not required; Prompts C and D operate on other models' candidates by construction and are always candidate-bearing. That split is implemented as the `candidate_bearing` flag in [`ops/roster.yaml`](ops/roster.yaml) and enforced by [`ops/environment_preflight.py`](ops/environment_preflight.py), so the distinction is a configuration fact rather than a thing to remember.

---

## Divergences checked and found consistent

Recorded so a later reader does not re-derive them.

| Charter statement | Draft | Consistent? |
|---|---|---|
| D14 and D15 are ratified | Both APPROVED | ✅ |
| D8 partially open (biosignature scope) | "APPROVED / biosignature scope OPEN" | ✅ — the charter's shorthand matches |
| D12 narrowed, still hardest open problem | "OPEN (narrowed)" | ✅ |
| D3 load-bearing for the P5 falsifier | D3 row says exactly this | ✅ |
| Draft version is v0.5.2 | `FCD-v0.5.2.md` | ✅ |
| Decision Log spans D1–D16 | 16 rows parsed | ✅ |
| Prompt B pre-declaration discipline | Matches paper §9 P6 and [OPN-007](../traceability/claims/fcd/OPN-007.yaml) verbatim in substance | ✅ |
| D15 licenses thermal inventory only | Matches [PHY-005](../traceability/claims/fcd/PHY-005.yaml) and [OPN-002](../traceability/claims/fcd/OPN-002.yaml) | ✅ |
| Appendix A roster resolves to live endpoints | Verified 2026-08-06 against the OpenRouter catalog — see [`execution-environment.md`](execution-environment.md) | ✅ |

## Versioning namespace

Charter header: *"charter documents are tagged charter-v0.x; the research paper is tagged draft-v0.x. The two series never share a tag."*

Implemented as **git tags**, not filenames — `draft-v0.5.2` on the paper's ratified commit, `charter-v0.3.2` and `charter-v0.3.3` on the charter's. The paper's filename stays `FCD-v0.5.2.md` because [`ops/ledger_hygiene_check.py`](ops/ledger_hygiene_check.py) resolves the current draft by that glob; renaming the file to satisfy a tagging rule would break the gate that enforces Def. 3.6, which is a bad trade. The namespace rule is about tags and is satisfied by tags.
