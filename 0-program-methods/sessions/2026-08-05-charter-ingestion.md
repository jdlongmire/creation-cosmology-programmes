# 2026-08-05 — Charter ingestion (charter-v0.3.2)

## What was done

Landed the FCD AI Research Team Charter verbatim at [`charter.md`](../charter.md), registered its substantive additions as claims, and mechanized Rule 0.

## The finding that needs a human decision

**The charter's open-item enumeration does not match the ratified draft.**

The charter header says "D1–D16 (13 approved, 3 open)" and §1 and §4 both enumerate the open items as *exactly* D3, D8, D12. The draft's own Decision Log records **D5 as "PROPOSED: forward reference only"**, which is unresolved. Re-deriving statuses mechanically yields **12 settled, 4 unresolved: D3, D5, D8, D12.**

Under Rule 0 the draft is authoritative, so the charter's count is off by one.

**This is not bookkeeping.** D5 resolved the light-travel debt to a forward reference; D16, which *is* approved, declares the paper self-contained and the sole public artifact. Those are in tension at the most-scrutinized point in the argument, and [OPN-012](../../traceability/claims/fcd/OPN-012.yaml) already carries it. Marking D5 approved by arithmetic would settle a real tension by a counting convention.

Recorded at [`charter-reconciliation.md`](../charter-reconciliation.md), unratified. Neither document was edited to match the other — §1 reserves both to human ratification.

## Why the assembler inverts the charter's literal preamble

`session_package.py` builds each Rule 0 package from the working tree and **derives the open-item list from the draft, not from the charter's summary.** Copying the charter's list verbatim would brief every model in the session that D5 is settled — which is exactly the stale-claim propagation Rule 0 exists to prevent. The divergence is surfaced in the preamble instead of being silently resolved either way.

## What the charter changed substantively

**[MTH-009](../../traceability/claims/fcd/MTH-009.yaml), isotope blindness, is the important one.** Before it, [OPN-002](../../traceability/claims/fcd/OPN-002.yaml) rested on *no strong-necessity argument has been found* — an absence a critic could reasonably expect a cleverer argument to fill. The criterion converts that into a **structural bar**: functions select on chemistry, chemistry selects on electronic structure, and the chronometric signal lives in neutron number and cross-mineral correlation. The gap is not unfilled; it is unfillable by the class of argument the programme is permitted to use.

**[MTH-008](../../traceability/claims/fcd/MTH-008.yaml)** closes the remaining escape by ruling epistemic functions — legibility, record-keeping, witness — inadmissible in R. That is self-denying: it costs the programme its cheapest exit from D12 and buys nothing back. Without it, "the structure exists so the creation is investigable" would close the hardest problem in a sentence and collapse the anti-Omphalos differentia.

**Consequence: OPN-002's agenda is now two-way** — rework A3's temporal scoping to admit real elapsed local time, or declare a standing anomaly. The appraisal was rewritten so branch two can be stated as a legitimate scientific position rather than read as a process failure. Three tested-and-failed functional-role candidates (resource provision, atmospheric argon, epistemic function) are registered so they are not re-derived.

## Second reconciliation item

**Rule 8 and Appendix B item 2 were written for an unpublished corpus, and the corpus is now public** — the draft and full Decision Log went public on 2026-08-05. Provider data-policy filtering applied to the Rule 0 package now over-constrains the roster for no protection. Unchanged and still binding: unpublished CANDIDATE outputs (the genuinely sensitive material), provider pinning, context ceiling, session record. Recommended re-scoping recorded; not adopted unilaterally.

## Carry

- **Two unratified items** in `charter-reconciliation.md`: the D5 divergence and the public-corpus re-scoping. Both are one-line fixes; both are the human lead's.
- **Quantify MTH-009.** It is argued, not computed, and it is now load-bearing for OPN-002's whole framing. The rigorous form states the available mass-dependent fractionation magnitudes and shows them orders of magnitude short of an isochron slope.
- **D3 session packages assemble cleanly** — `session_package.py --session D3 --out <dir>`, four role packages at ~57 KB each, self-contained. **Nothing has been dispatched.** Sending them spends real credits and is a funded step awaiting the go-ahead.
- Charter §3.7 obliges the published artifact to state its AI-assisted development method. The paper's front matter does not yet carry it.
- CI still staged, not installed — now seven jobs.
