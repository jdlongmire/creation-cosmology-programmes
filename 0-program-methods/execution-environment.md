# FCD Execution Environment

> **Status:** implementation of [Charter](charter.md) Appendix B (charter-v0.3.3). The appendix is normative; this document and the configuration behind it are its realization. Where the two disagree, the appendix governs and this document is wrong.
>
> **Live verification:** 2026-08-06 against the OpenRouter catalog. Appendix A requires re-verification at each session convening, and that is a command, not a reading — see [Verification](#verification-run-this-not-this-document).

## Gateway

OpenRouter is the unified API surface for all roster models. One harness distributes the Rule 0 session package (ratified master draft plus full Decision Log, verbatim) and collects deliverables in the Charter §5 format.

| Piece | Where |
|---|---|
| Configuration | [`ops/roster.yaml`](ops/roster.yaml) |
| Package assembly (Rule 0) | [`ops/session_package.py`](ops/session_package.py) |
| Requirement verification | [`ops/environment_preflight.py`](ops/environment_preflight.py) |
| The harness | [`ops/session_dispatch.py`](ops/session_dispatch.py) |
| Session records | [`sessions/records/`](sessions/records/) |

```
session_package.py   ->  Rule 0 package, built from the working tree
environment_preflight.py  ->  Appendix B items 1-4, checked against the live catalog
session_dispatch.py  ->  stages 1..3 in dependency order, records archived
```

## Roster, resolved

Appendix A names capabilities and model families. Those names have to resolve to endpoints that exist before a session can convene. As of the 2026-08-06 catalog check, all of them do.

| Charter role | Model | Endpoint pin | Fallbacks | Critical |
|---|---|---|---|---|
| Lead Formalizer / Ledger Architect | `anthropic/claude-opus-5` (escalation `claude-fable-5`) | `anthropic` | disabled | **yes** |
| Relativistic & Initial-Data Specialist | `x-ai/grok-4.5` **and** `openai/gpt-5.6-sol` | `xai`, `openai` | disabled | no |
| Long-Context & Consistency Reviewer | `google/gemini-3.6-flash` | `google-ai-studio`, `google-vertex/global` | permitted | no |
| Bayesian & Compression Analyst | `anthropic/claude-opus-5`, `openai/gpt-5.6-sol` | `anthropic`, `openai` | disabled | no |
| Theological / Hermeneutic Auditor | `anthropic/claude-fable-5` | `anthropic` | disabled | no |
| Citation Integrity Officer | staffed by the reviewer; distinct deliverable | as above | permitted | no |
| Adversarial Critic | `x-ai/grok-4.5` | `xai/zdr` | disabled | **yes** |

Two notes worth carrying rather than rediscovering.

**The "+" in Appendix A is two drafts, not a preference order.** The Relativistic specialist slot reads "Grok 4.5 + GPT-5.6 Sol". The same prompt runs on both, and the divergence between the two answers is itself signal for the comparative pass. Reading the "+" as a fallback chain would throw that away.

**The Gemini Pro secondary is only available as a preview endpoint.** Appendix A's secondary is "best available Gemini Pro variant", and the 3.x Pro entries in the catalog are all preview. A preview endpoint's behaviour is not stable across a session series, which sits badly with item 1's whole rationale. Escalate to it deliberately, not by default.

## Stage structure

The four Charter §4 prompts are not independent. Prompt C compares the candidate definitions and Prompt D attacks them, so neither can run until A and B have returned.

| Stage | Prompts | Roles | Traffic |
|---|---|---|---|
| 1 | A functional, B geometric (×2 models) | Theological Auditor, Relativistic Specialist | public Rule 0 package only |
| 2 | C comparative, D adversarial | Lead Formalizer, Adversarial Critic | carries stage-1 candidates |
| 3 | E consistency, F citation | Long-Context Reviewer, Citation Officer | carries every candidate |

**Prompts E and F are not in the Charter §4 list, and they are not inventions.** §2 makes the long-context pass *mandatory* on every multi-candidate package, §3.3 makes cross-model review a precondition of promotion eligibility, and §2 gives the Citation Integrity Officer a deliverable that is "distinct regardless of staffing". A session that ran A–D and stopped would be missing a required stage. The prompts are written out in the assembler rather than left to whoever remembers.

**The prompt-to-role assignment is an implementation choice.** §4 gives the prompts and Appendix A gives the roles; neither joins them. The joins above follow each role's standing orders in §2 and are the human lead's to overrule.

## The four requirements

### 1. Provider pinning

Explicit provider preference per role; fallback routing disabled outright for the Lead Formalizer and Adversarial Critic. A silent endpoint substitution or quantization downgrade in those slots corrupts a session invisibly.

Enforced in two places, because the risk has two halves. **Before** dispatch, the preflight checks that every pinned tag actually exists among that model's live endpoints — a pin to a provider that dropped the model is not a pin. **During** dispatch, the harness compares the provider that *served* each response against the pin and flags a mismatch as a `PIN VIOLATION` in the record. A pin that did not hold is only visible at that moment; the deliverable that comes back looks exactly like a good one.

### 2. Data-policy filter

Re-scoped in charter-v0.3.3. The ratified corpus is public, so the filter attaches to **candidate-bearing traffic** rather than to every request:

- **Stages 2 and 3** carry other models' unpublished CANDIDATE output by construction → `data_collection: deny`, zero-data-retention endpoints preferred where they exist.
- **Stage 1** carries only the public Rule 0 package and a fresh prompt → the filter is not applied, because applying it there narrows the roster and protects nothing.

That split is a fact about the traffic, derived from the stage dependencies above, rather than a convention someone has to remember. The Adversarial Critic slot resolves both requirements with a single pin: Grok 4.5 exposes an `xai/zdr` zero-data-retention endpoint and the critic runs Prompt D, so the integrity pin and the confidentiality pin land on the same tag instead of competing.

Verify provider terms at configuration time. `roster.yaml` is memory, and item 2 is explicit that memory is not the source.

### 3. Context ceiling

Measured, not assumed. Each Rule 0 package is **~14.5k tokens (~57 KB)**; the largest stage-3 request, with the full candidate set attached, budgets to **~63k tokens**. Every pinned endpoint carries 500k–1M, clearing the required 2× headroom by a wide margin.

The check runs against the **pinned endpoint's** context length rather than the model's headline figure. That is the failure item 3 actually names: a gateway that routes a long-context role somewhere shorter, silently truncating the package it was supposed to ingest whole.

There is no pressure on this requirement today. It is checked anyway, because the number that matters is the one at convening time, not the one measured once.

### 4. Session record

Every request and response is archived per session under [`sessions/records/`](sessions/records/), keyed to the draft's SHA-256 so a later reader can prove which draft each deliverable was actually working from.

**This repository is public, and Rule 8 makes unpublished CANDIDATE output protected material.** The record therefore splits: `manifest.json` is committed (draft digest, model, provider block, provider that served it, token usage, request and response digests, any pin violation), and the candidate prose is not. The response digest is what makes the manifest an audit trail rather than a log — it proves a specific deliverable existed at dispatch time and has not been altered since, without publishing it. Ratified text reaches the public record by being promoted into the draft, which is what ratification means.

## Verification: run this, not this document

```bash
# structural only, no network — also runs inside research-wrap.py
python3 0-program-methods/ops/environment_preflight.py --session D3 --config-only

# the real thing: Appendix B items 1-4 against the live catalog, plus a spend estimate
python3 0-program-methods/ops/environment_preflight.py --session D3

# dry run: writes the exact bytes that would be sent, sends nothing
python3 0-program-methods/ops/session_dispatch.py --session D3

# convene
python3 0-program-methods/ops/session_dispatch.py --session D3 --confirm-spend
```

The preflight **fails closed**. No network, no catalog, no verification, no session — an unverifiable environment is not a passing one, and falling back to a cached answer is exactly the memory item 2 forbids. Dispatch refuses to run on a failing preflight, and `--skip-preflight` is refused outright with `--confirm-spend`: an unverified session's deliverables are indistinguishable from verified ones after the fact.

All four checks are negative-tested. Retiring a model slug, re-enabling fallbacks on a critical slot, switching the candidate-bearing filter to `allow`, and demanding headroom no endpoint carries each produce a `FAIL` and a refused dispatch.

## Spend

A full D3 session estimates at **~$3.00** at a 16k-token output budget per call, computed from live pricing at preflight time rather than a table that will be stale next month:

| Stage | Prompt | Model | Estimate |
|---|---|---|---|
| 1 | A functional | `anthropic/claude-fable-5` | ~$0.95 |
| 1 | B geometric | `x-ai/grok-4.5` | ~$0.13 |
| 1 | B geometric | `openai/gpt-5.6-sol` | ~$0.55 |
| 2 | C comparative | `anthropic/claude-opus-5` | ~$0.71 |
| 2 | D adversarial | `x-ai/grok-4.5` | ~$0.22 |
| 3 | E consistency | `google/gemini-3.6-flash` | ~$0.21 |
| 3 | F citation | `google/gemini-3.6-flash` | ~$0.21 |

Dry run is the default. The estimate prints before anything is sent.

## Escalation path

Unchanged from Appendix B: if corpus sensitivity rises, sensitive roles move to direct enterprise API keys with contractual data terms and the gateway remains for the rest. Nothing in the current configuration depends on that not happening — the pins are per role, so moving one role off the gateway is a configuration edit, not a redesign.
