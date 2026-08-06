#!/usr/bin/env python3
"""Rule 0 package assembler — build the physically-complete session package per role.

Charter Rule 0: "Every session package physically includes the current ratified master
draft and the full Decision Log, verbatim. 'Work from the latest ratified version' is
unenforceable otherwise."

That rule is correct and it is unenforceable *by exhortation*. A human assembling eight
role packages by hand will, on some session, paste a stale draft into one of them, and
nothing downstream will notice: the deliverable will be well-formed, the reviewer will
check it against the draft *they* were given, and the divergence will surface weeks later
as an unexplained inconsistency. So the package is built mechanically from the repository
working tree, or Rule 0 is a wish.

  python3 0-program-methods/ops/session_package.py --session D3 --out /tmp/fcd-D3

writes one self-contained markdown file per role prompt, each carrying:

  1. the common preamble, with the OPEN list DERIVED FROM THE DRAFT (see below)
  2. any declared charter/draft divergences, so no model is briefed on a stale claim
  3. the role prompt
  4. the required deliverable format
  5. the current ratified master draft, verbatim
  6. the full Decision Log, verbatim, re-extracted from that draft

One design decision is deliberate and worth stating, because it does not depend on the
charter happening to be correct. THE PREAMBLE'S OPEN LIST IS DERIVED FROM THE DRAFT, NOT
COPIED FROM THE CHARTER. When this assembler was written the charter's Sec. 4 preamble
said "OPEN items are exactly D3, D8, and D12" while the ratified draft recorded D5 as
"PROPOSED: forward reference only" -- unresolved. Copying the charter's list verbatim
would have briefed every model in the session that D5 was settled, which is precisely the
stale-claim propagation Rule 0 exists to stop. That divergence was ratified and corrected
in charter-v0.3.3, so the two lists now agree; the derivation stays anyway, because a
package that is correct only while the charter is correct has no Rule 0 guarantee in it.
Declared divergences, when any exist, are surfaced in the preamble rather than silently
resolved either way.

The assembler NEVER edits the draft, the Decision Log or the charter.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PAPER_DIR = ROOT / "1-hypothesis" / "fcd" / "paper"
CHARTER = ROOT / "0-program-methods" / "charter.md"
RECONCILIATION = ROOT / "0-program-methods" / "charter-reconciliation.md"

DECISION_ROW_RE = re.compile(r"^\|\s*(?P<id>D\d{1,2})\s*\|.*\|\s*(?P<status>[^|]+)\|\s*$")
UNRESOLVED_MARKERS = ("OPEN", "PROPOSED")

DELIVERABLE_FORMAT = """\
## Required deliverable format (Charter Sec. 5)

1. Candidate definition text (<= 400 words)
2. Ledger classifications for any new observables (B / D / B+D, or explicitly definitional)
3. Explicit impact table (P5 / P6 / D8)
4. Open risks or required follow-on work
5. Proposed Decision Log entry for the session's decision (one paragraph)
6. Where sources are cited: a citation-integrity line per source
   (primary verified / secondary flagged / unverified)

Label the entire output **CANDIDATE**. Nothing you produce is ratified by producing it.
"""

SESSIONS = {
    "D3": {
        "goal": ("Produce a decision-ready statement of the sector boundary that resolves "
                 "the core trade-off (textual fixity vs observational generativity) and "
                 "unblocks P5, P6, and D8."),
        "prompts": {
            "A-functional": """\
## Prompt A — Functional Definition Track

Draft a purely functional definition of the sector boundary that inherits the textual
fixity of R. State precisely what counts as "inside" the mature earth-facing sector, what
counts as "outside," the interaction with P5 and P6, and the impact on D8. Flag any loss
of observational generativity.""",
            "B-geometric": """\
## Prompt B — Geometric / Dynamical Definition Track

Draft a geometric or dynamical definition of the sector boundary on Sigma_C capable of
generating observables. Include regularity and matching conditions, constraint-satisfaction
requirements, at least one candidate observable signature or an explicit null prediction,
and explicit consequences for P5, P6, and D8. State the constructive burden placed on the
toy-model program.

**Pre-declaration discipline (binding).** All candidate signatures must be derived from
the boundary formalism BEFORE any consultation of the CMB-anomaly or large-scale-structure
anomaly literature. Existing anomaly claims may be ledger-classified afterward but may not
motivate, shape, or select the predicted signature class. State in your deliverable that
this ordering was followed.""",
            "C-comparative": """\
## Prompt C — Comparative Evaluation

Compare the candidate definitions on: (1) fidelity to A3 and the declared R; (2) ability
to generate a real P5 falsifier; (3) risk of empty admissibility; (4) impact on the
light-cone and relativistic-time machinery (D13/D14); (5) downstream clarity for D8.
Recommend one primary definition or a hybrid, and supply the exact Decision Log language
required to close D3.""",
            "D-adversarial": """\
## Prompt D — Adversarial Stress Test

Attack both candidate definitions. Attempt to force ledger violations, hidden free
parameters, circularity, conflict with ratified D13/D14/D15, or empty admissibility of
A_C(R). Return the strongest surviving formulation, or a clear demonstration that neither
works without further axioms.

Your standing veto language (Charter Sec. 3.4): "Ledger violation," "Strong-necessity
failure," "Empty-admissibility risk," "Circularity detected," "D15 leakage." A veto
returns the item to CANDIDATE and requires a point-by-point written response to lift.""",
            # E and F are not in the Sec. 4 prompt list, which stops at D. They are not
            # inventions either: Sec. 2 makes the long-context pass MANDATORY on every
            # multi-candidate package and gives the Citation Integrity Officer a deliverable
            # that is "distinct regardless of staffing", and Sec. 3.3 makes cross-model
            # review a precondition of promotion eligibility. A session that ran A-D and
            # stopped would be missing a required stage, so the prompts are written out
            # here rather than left to whoever remembers.
            "E-consistency": """\
## Prompt E — Long-Context Consistency Review (Charter Sec. 2, mandatory)

Ingest the master draft, the Decision Log, and every candidate text attached below in a
single pass. Produce the consistency report required by Charter Sec. 5.

Flag, with locations: internal inconsistencies between candidates; scope drift from the
declared session goal; ledger violations (Def. 3.6) in any candidate; strong-necessity
claims resting on mere coherence (Def. 3.8); and any conflict with a ratified decision.

**Stale-reference sweep, required.** Check every definition number, decision id and
status, section cross-reference and version tag appearing in the candidates against the
attached draft. Report each mismatch individually. A candidate citing "Def. 3.7" for
something the draft numbers otherwise is a defect even when the substance is right.

You are not adjudicating which candidate is better — Prompt C does that. You are
establishing whether each is internally and externally consistent with the ratified
corpus.""",
            "F-citation": """\
## Prompt F — Citation Integrity Pass (Charter Sec. 2)

Execute the primary-source protocol across every source cited in the attached candidates
and in any draft section they touch.

- Retrieve and verify the primary behind each citation. Where you cannot access a primary,
  say so explicitly rather than passing a secondary through as one.
- Enforce "as cited in" formatting wherever a primary is reached only through a secondary.
- Never present a secondary characterization as a primary claim.
- Where secondaries conflict, REPORT THE DIVERGENCE. Do not arbitrate it and do not smooth
  it over.

Deliverable: one citation-integrity line per source — primary verified / secondary flagged
/ unverified — with the specific reason for anything short of verified. This deliverable is
distinct from the consistency report even when the same reviewer produces both.""",
        },
    },
}


def latest_paper() -> Path:
    papers = sorted(PAPER_DIR.glob("FCD-v*.md"))
    if not papers:
        sys.exit("no FCD-v*.md draft found in 1-hypothesis/fcd/paper/")
    return papers[-1]


def decision_log_block(draft: str) -> tuple[str, dict]:
    """Extract the Decision Log table verbatim, and the id -> status map."""
    lines = draft.splitlines()
    start = next((i for i, l in enumerate(lines)
                  if l.strip().startswith("## Decision Log")), None)
    if start is None:
        sys.exit("no '## Decision Log' section found in the draft")
    block, statuses = [], {}
    for line in lines[start:]:
        if line.startswith("## ") and not line.strip().startswith("## Decision Log"):
            break
        block.append(line)
        m = DECISION_ROW_RE.match(line.rstrip())
        if m:
            statuses[m.group("id")] = m.group("status").strip()
    return "\n".join(block).strip(), statuses


def declared_divergences() -> list:
    if not RECONCILIATION.exists():
        return []
    heads = re.findall(r"^##\s+Open divergence\s+\d+\s*[—-]\s*(.+)$",
                       RECONCILIATION.read_text(), re.MULTILINE)
    return [h.strip() for h in heads]


def preamble(paper: Path, statuses: dict) -> str:
    unresolved = sorted((d for d, s in statuses.items()
                         if any(m in s.upper() for m in UNRESOLVED_MARKERS)),
                        key=lambda d: int(d[1:]))
    listing = "\n".join(f"  - **{d}** — {statuses[d]}" for d in unresolved)
    divs = declared_divergences()
    div_block = ""
    if divs:
        items = "\n".join(f"  - {d}" for d in divs)
        div_block = f"""
**Declared charter/draft divergences.** The charter carries known divergences from the
ratified draft, recorded in `charter-reconciliation.md` and awaiting human ratification.
Under Rule 0 the draft is authoritative. They are:

{items}

The open-item list above is derived from the attached draft, NOT from the charter's
summary. Where the charter's prose and the attached Decision Log disagree, the attached
Decision Log governs.
"""
    return f"""\
# FCD formal research team — session package

You are a member of the FCD formal research team. Work strictly from the **attached**
master draft ({paper.name}) and its Decision Log, reproduced verbatim at the end of this
package. Do not work from recollection of any other version.

**Ratified and not to be reopened in this session:** every Decision Log entry marked
APPROVED, including D13 (light-cone relocation), D14 (relativistic time structure) and
D15 (radiogenic necessity).

**Unresolved — treat none as settled:**

{listing}
{div_block}
**Binding constraints on every output:**

- **D15 leak prohibition.** The radiogenic-necessity argument licenses the **thermal
  inventory only**. Do not stretch it toward stable-daughter chronometric content by
  silent drift or implicit reclassification; attempted stretching is a reportable
  violation. *Front door:* an explicit, declared strong-necessity argument for extending
  D15's scope is admissible as a CANDIDATE proposal, but it must state the function, show
  it reaches the **correlation structure** and not merely elemental presence, and pass the
  isotope-blindness criterion below.
- **Epistemic functions are inadmissible in R.** Legibility, testability, record-keeping
  or witness to observers may never be cited as functions grounding strong-necessity
  claims. Admitting them dissolves the strong-necessity/coherence distinction and
  collapses the anti-Omphalos differentia.
- **Isotope-blindness screening criterion.** Heavy-element chemistry is isotope-blind. No
  chemical, biological or geological function can fix an isotope ratio or a cross-mineral
  covariance in principle. A proposed function reaching only elemental abundance fails the
  chronometric bar automatically and licenses at most bulk inventories.
- **Ledger classification (Def. 3.6).** Every new claim or observable receives an explicit
  **B / D / B+D** classification, or is explicitly marked definitional, before use. An
  unclassified observable may not be claimed as support.
- **Strong necessity (Def. 3.8)** governs all maturity and boundary claims. Coherence is
  insufficient and must be labelled as such where that is all you have.
- **Acyclicity.** Every derivation and parameter construction carries a traceable
  dependency graph. Circularity of any type — logical, definitional, computational,
  parametric, validation — halts the work item and must be reported rather than routed
  around.

**Output only CANDIDATE text.** Human ratification is required for every Decision Log
change; nothing you write is ratified by your writing it.
"""


def main() -> int:
    ap = argparse.ArgumentParser(description="Assemble Rule 0 session packages.")
    ap.add_argument("--session", default="D3", choices=sorted(SESSIONS))
    ap.add_argument("--out", required=True, help="output directory")
    args = ap.parse_args()

    paper = latest_paper()
    draft = paper.read_text()
    log_block, statuses = decision_log_block(draft)
    spec = SESSIONS[args.session]

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    head = preamble(paper, statuses)

    written = []
    for name, prompt in spec["prompts"].items():
        body = "\n\n---\n\n".join([
            head,
            f"## Session goal — {args.session}\n\n{spec['goal']}",
            prompt,
            DELIVERABLE_FORMAT,
            f"# ATTACHED: ratified master draft, verbatim ({paper.name})\n\n{draft}",
            f"# ATTACHED: Decision Log, verbatim\n\n{log_block}",
        ])
        p = out / f"{args.session}-{name}.md"
        p.write_text(body)
        written.append(p)

    unresolved = [d for d, s in statuses.items()
                  if any(m in s.upper() for m in UNRESOLVED_MARKERS)]
    print(f"Rule 0 packages for session {args.session} -> {out}")
    for p in written:
        print(f"  {p.name}  ({p.stat().st_size // 1024} KB)")
    print(f"  draft: {paper.name} ({len(draft) // 1024} KB) | "
          f"Decision Log: {len(statuses)} entries, {len(unresolved)} unresolved "
          f"({', '.join(sorted(unresolved, key=lambda d: int(d[1:])))})")
    divs = declared_divergences()
    if divs:
        print(f"  {len(divs)} declared charter/draft divergence(s) surfaced in the preamble")
    print("\nEach package is self-contained: preamble + prompt + format + draft + log.")
    print("Nothing here has been sent anywhere. Dispatch is a separate, funded step.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
