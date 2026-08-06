# Session — 2026-08-06 · Charter reconciliation closed, execution environment stood up

**Session type:** ops / programme methods. No research claim was advanced and no Decision Log entry changed status.

## What the human lead ratified

Both divergences recorded at charter ingestion on 2026-08-05, approved this session and carried in **charter-v0.3.3**:

1. **Open-item enumeration corrected from three items to four.** The charter listed D3, D8 and D12 as "exactly" the open items and counted 13 approved / 3 open. The ratified draft records D5 as `PROPOSED: forward reference only`. Re-derived from the draft: **12 settled, 4 unresolved (D3, D5, D8, D12)**. Route 2 of the two recorded closure routes was taken — correct the charter rather than ratify D5 by arithmetic — and D5's closure is sequenced behind the constructive work that would discharge it, which is the same demonstration OPN-006 needs for gate G2.
2. **Rule 8 and Appendix B item 2 re-scoped for a published corpus.** Both were written on the premise that the corpus was unpublished IP. The draft, the full Decision Log, the registry and the appraisal went public on 2026-08-05. The confidentiality rationale now attaches to unpublished CANDIDATE output and pre-ratification deliberation, not to the Rule 0 package.

Neither change touched the Decision Log. `charter-reconciliation.md` now records both as **closed**, with the reasoning kept rather than deleted.

**One detail in the closure is load-bearing.** Closed divergences were re-titled from `## Open divergence` to `## Closed divergence`, which removes them from `charter_consistency_check.py`'s whitelist. Leaving a settled item under an "Open" heading would have silently permitted a *future*, genuine divergence on the same decision to pass the gate. A closure that widens the gate is not a closure.

## Execution environment (Appendix B realized)

Appendix B was a specification with nothing behind it. It now has:

| Artifact | Role |
|---|---|
| [`execution-environment.md`](../execution-environment.md) | the implementation document |
| [`ops/roster.yaml`](../ops/roster.yaml) | resolved model slugs, per-role provider pins, stage structure, data-policy split |
| [`ops/environment_preflight.py`](../ops/environment_preflight.py) | items 1–4 verified against the live catalog; fails closed |
| [`ops/session_dispatch.py`](../ops/session_dispatch.py) | the one harness; dry run by default |
| [`sessions/records/`](records/) | item-4 archive, with the public/protected split |

Verified live against the OpenRouter catalog (340 models, 2026-08-06): **every Appendix A roster name resolves to an endpoint that exists.** All four requirements pass, and all four are negative-tested — retiring a slug, re-enabling fallbacks on a critical slot, switching the candidate-bearing filter to `allow`, and demanding headroom no endpoint carries each produce a FAIL and a refused dispatch.

### Findings worth keeping

**The item-1 and item-2 pins coincide for the Adversarial Critic.** Grok 4.5 exposes an `xai/zdr` zero-data-retention endpoint, and the critic runs Prompt D, which is candidate-bearing by construction. The integrity pin and the confidentiality pin land on the same tag rather than competing for the slot.

**Item 2's split is derived, not conventional.** Prompt C compares the candidate definitions and Prompt D attacks them, so neither can run before A and B return. That dependency makes "which traffic carries unpublished candidates" a fact about the stage rather than a rule someone has to remember: stage 1 carries only the public package, stages 2 and 3 carry candidates.

**Prompts E and F were missing from the assembler.** Charter §4 lists prompts A–D, but §2 makes the long-context consistency pass *mandatory* on every multi-candidate package and gives the Citation Integrity Officer a deliverable that is "distinct regardless of staffing", and §3.3 makes cross-model review a precondition of promotion eligibility. A session running A–D and stopping would have been missing a required stage. Both prompts are now written out in `session_package.py`.

**The session record conflicted with Rule 8 as first designed.** Item 4 archives deliverables; Rule 8 makes unpublished CANDIDATE output protected material; this repository is public. Writing raw deliverables into it would have published exactly what the rule protects. Resolved by splitting the record: `manifest.json` is committed (draft digest, model, provider served, usage, request and response digests, pin violations) and the candidate prose is gitignored. The response digest is what makes the manifest an audit trail rather than a log — it attests that a specific deliverable existed and is unaltered, without publishing it.

**The Gemini Pro secondary is preview-only.** Appendix A's long-context secondary is "best available Gemini Pro variant"; every Gemini 3.x Pro entry in the catalog is a preview endpoint, whose behaviour is not stable across a session series. Flagged in `roster.yaml` as a deliberate escalation rather than a default.

### Prompt-to-role assignment is an implementation choice

Charter §4 gives the prompts, Appendix A gives the roles, and neither joins them. The joins in `roster.yaml` follow each role's §2 standing orders and are recorded as the human lead's to overrule, not asserted as charter text.

## Gates

`research-wrap.py` gains an **execution environment** check — the offline half of the preflight, catching drift between `roster.yaml` and the package assembler. The live half needs network and belongs at session convening, not in a wrap gate. Eight gates now green.

Registry unchanged at 47 claims, acyclic, burden ratio 23.5. No research claim was touched; this was method-layer work.

## Not done, and why

- **The D3 session has not been dispatched.** The environment is verified and the packages assemble, but convening spends the human lead's credits (~$3.00 estimated for the full three-stage session). Dry run is the default and the estimate prints before anything is sent; the go-ahead is his.
- **CI remains staged, not installed** (`ops/pending/ci-workflow.yml`), now at eight jobs. Installing it needs a Chief-Architect override for the `.github/workflows` path.
