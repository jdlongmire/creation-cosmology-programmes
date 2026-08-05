# Research Practices

> **Tier 0.** Working rules. Short, and each one exists because of a specific failure mode.

1. **Declare before you test.** R, ledger classifications, prediction falsifiers and necessity grades are fixed *in advance*. A classification made after seeing the observation is an accommodation whatever it is labelled.

2. **Primary sources, or an explicit mark.** Every reference carries a verification status. Citing a famous number through secondary characterization is the failure mode the [source protocol](../references/verification-status.md) exists to prevent, and famous numbers are the most tempting to pass along — Penrose's $10^{-10^{123}}$ above all.

3. **Report disputes, do not smooth them.** Where a premise is contested (the Liouville measure, the definition of gravitational entropy, the inflationary measure problem), state the dispute. A conditional premise stated as conditional is honest; the same premise stated flatly is not.

4. **State the rival at its strongest.** An accommodation without `rival_account` is not assessable, and a weak `rival_account` is a way of not writing one. Where the rival's account is *better* than FCD's, say so — ACC-002 does.

5. **Ask what the step forbids.** At every belt step. If the answer is "nothing," it is coherence work and is logged as such.

6. **The exponent and the direction are different claims.** An argument that survives any member of a candidate class is more robust than an argument that needs a specific member. Say which you are making. DEF-003 makes the first; EXT-001 needs the second.

7. **Record refuted variants of your own.** PHY-001 carries its superseded predecessor and the two independent reasons it died. A belt that shows no casualties is not a belt.

8. **Commit before the next turn.** Generated reports are rebuilt and committed with the claims that changed them. `research-wrap.py` fails on a stale `traceability/generated`.

9. **GitHub-safe LaTeX.** Use `\mathrm`, not `\operatorname`. Use `\lvert` / `\rvert`, not bare pipes — Kramdown reads `|` as a table delimiter and strips it from inline math.

10. **No model or supplier attribution.** The only provenance mark on any artifact here is `Human-Curated, AI-Enabled (HCAE)`.
