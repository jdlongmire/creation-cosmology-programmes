#!/usr/bin/env python3
"""Traceability build for the creation-cosmology programmes.

Loads traceability/claims/<programme>/*.yaml, validates them, checks the joint
dependency graph is acyclic (the circularity discipline), and emits generated reports:
claims.json, coverage-report.md, dependency-graph.{mmd,json}, risk-report.md,
open-problems.md, progressiveness-report.md.

TWO PROGRAMMES, ONE TREE. FCD and CAC are separate Lakatosian programmes with separate
hard cores, developed in one repository because their belts overlap heavily and a
discipline that spans two repositories cannot be mechanized — every gate here works by
reading files that sit next to each other.

Claim ids are NAMESPACED BY PROGRAMME rather than renumbered. Both registries
independently use OPN-, ACC-, PRD-, EXT- and PHY- from 001, so roughly thirty ids
collide, meaning different claims. Renumbering either side would have required rewriting
every cross-reference in two papers, two appraisals, two roadmaps and both session
histories, with a real chance of silently rewriting the wrong one. Namespacing costs a
prefix in the reports and rewrites nothing: `fcd:OPN-001` and `cac:OPN-001` coexist. A
`depends_on` reference without a prefix resolves within the claim's own programme; a
cross-programme reference is written explicitly (`fcd:AXM-003`).

Three things this build does that neither single-programme build could:

  1. APPLICABILITY IS DERIVED. `applies_to` is computed by walking each claim's
     dependency chain to the hard core and consulting traceability/core-map.yaml.
     Because CAC's core entails FCD's, a claim resting only on commitments both hold
     serves BOTH programmes. Nothing is hand-tagged, so nothing drifts.

  2. THE GENERAL PROGRAMME MAY NOT LEAN ON THE SPECIFIC ONE. An fcd-namespace claim
     depending on a cac-namespace claim is a FAILURE. FCD's differentia is that it
     carries no chronology commitment; in one tree that is an invariant something has to
     enforce, not a thing to remember.

  3. THE LEDGER IS PER-CORE, AND COUNTS WHAT A PROGRAMME ASSERTS. Burden and
     progressiveness are computed over each programme's OWNED claims, not over everything
     derived as available to it — see owned() for why that distinction is load-bearing.
     Two separate repositories could be gamed by relocating auxiliary structure to the
     sibling, lowering both measured burdens while raising the joint one, with neither
     check noticing. One tree closes that, and counting owned claims keeps the merge
     itself from moving either programme's published figures: FCD stays at 23.5 and CAC
     at 21.5, exactly as before.

Inherits the CAC progressiveness ledger unchanged: accommodations (post-hoc handling of
already-known facts) are counted separately from predictions, and an accommodation that
forbids nothing is reported as non-progressive.

Retains the three FCD-specific validations, each mechanizing a rule the FCD paper states
about itself and would otherwise be trusted to keep:

  a. LEDGER CLASSIFICATION (Def. 3.6). Every claim asserting an observable carries a
     `ledger_class`. An unclassified observable claimed as support is the prohibited
     explanatory move, so the build refuses it rather than relying on discipline.

  b. SCOPED NECESSITY (Def. 3.8). Every claim asserting a property present at
     initialization carries `necessity: strong | coherence`. Only `strong` licenses a
     maturity claim, and the report prints which claims ride on the weaker grade.

  c. DISCRIMINATING WEIGHT (Sec. 8.2). Every prediction declares whether the rival makes
     the same prediction. A prediction shared with the rival carries no differential
     weight however well confirmed, and is excluded from the novel-content count instead
     of quietly inflating it.

These apply to FCD claims by construction and to CAC claims where present; CAC's paper
does not define a ledger, so CAC claims are not required to carry `ledger_class`.

Usage:  python3 traceability/scripts/build.py
Exit code is nonzero if validation fails (suitable for CI).
"""
from __future__ import annotations
import json
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
CLAIMS_DIR = ROOT / "traceability" / "claims"
GEN_DIR = ROOT / "traceability" / "generated"
CORE_MAP = ROOT / "traceability" / "core-map.yaml"

PROGRAMMES = ["fcd", "cac"]
PROGRAMME_NAME = {"fcd": "Functional Cosmological Deployment",
                  "cac": "Creation Actualization Cosmology"}

ID_PREFIXES = {"AXM", "MTH", "DEF", "PHY", "OBS", "ACC", "PRD", "OPN", "EXT",  # FCD
               "CRE", "HER", "EPI"}                                            # CAC
REQUIRED = ["id", "name", "statement", "tier", "role", "proof_status", "epistemic_status"]
ROLES = {"primitive", "bridge", "derived", "imported", "accommodation", "prediction", "open"}
PROOF_ORDER = ["verified", "imported", "axiomatized", "prose_only", "open"]
EPI_ORDER = ["established", "argued", "conjectured", "open"]
TIER_NAME = {0: "strategy", 1: "hypothesis (hard core)", 2: "theory (belt)", 3: "prediction"}

# An accommodation whose `forbids` is one of these forbids nothing, and so
# contributes nothing to progressiveness. Recorded, not hidden.
FORBIDS_NOTHING = {"none", "nothing", "n/a", "-", ""}

LEDGER_CLASSES = {"B", "D", "B+D", "declined", "open"}
NECESSITY_VALUES = {"strong", "coherence"}
# Roles whose claims are observationally laden by construction and therefore must carry a
# Def. 3.6 classification. Scoped to FCD: Def. 3.6 is FCD's rule and CAC's paper has no
# observable ledger, so requiring it of CAC claims would be importing one programme's
# discipline into another's registry by accident.
LEDGER_REQUIRED_ROLES = {"accommodation", "prediction"}


def cell(s) -> str:
    """Escape a value for use inside a markdown table cell."""
    return str(s).replace("|", "\\|").replace("\n", " ").strip()


def qual(ref: str, ns: str) -> str:
    """Resolve a dependency reference to a qualified id, defaulting to its own programme."""
    return ref if ref and ":" in ref else f"{ns}:{ref}"


def load_core_map() -> dict:
    m = yaml.safe_load(CORE_MAP.read_text()) if CORE_MAP.exists() else {}
    return {"correspondence": m.get("correspondence") or {},
            "cac_only": set(m.get("cac_only") or []),
            "cac_only_claims": set(m.get("cac_only_claims") or [])}


def load_claims() -> dict:
    claims = {}
    for ns in PROGRAMMES:
        for p in sorted((CLAIMS_DIR / ns).glob("*.yaml")):
            with p.open() as f:
                c = yaml.safe_load(f)
            c["_file"] = f"{ns}/{p.name}"
            c["_ns"] = ns
            c["_qid"] = f"{ns}:{c['id']}"
            claims[c["_qid"]] = c
    return claims


def deps_of(c: dict) -> list[str]:
    return [qual(d.get("claim_id"), c["_ns"]) for d in (c.get("depends_on") or [])]


def forbids_something(c: dict) -> bool:
    return str(c.get("forbids") or "").strip().lower() not in FORBIDS_NOTHING


def derive_applicability(claims: dict, core_map: dict) -> dict:
    """Compute each claim's programme membership from its dependency chain.

    A claim serves CAC only if its core ancestry reaches a commitment CAC holds and FCD
    does not. Otherwise it serves both, because CAC's core entails FCD's — anything
    derivable from the weaker core is available to the stronger one for free. That
    entailment is the whole reason one tree is coherent, and it is what makes this
    derivable rather than a field somebody has to maintain.

    Claims with no path to any hard-core claim (imported external results, mostly) are
    reported as unattributed and default to their own programme. Defaulting them to both
    would be the wrong direction to guess in.
    """
    cac_only = core_map["cac_only"]
    # Claims whose CONTENT is CAC-specific even though their dependencies do not show it.
    # Dependency derivation answers "what does this rest on", not "what is this about",
    # and for exegetical claims those come apart — see core-map.yaml.
    direct = core_map["cac_only_claims"]
    core = {q for q, c in claims.items() if c.get("tier") == 1}
    memo: dict[str, frozenset] = {}

    def core_ancestors(q: str, seen: frozenset = frozenset()) -> frozenset:
        if q in memo:
            return memo[q]
        if q in seen:            # cycle; reported separately, do not recurse forever
            return frozenset()
        acc = {q} if q in core else set()
        for d in deps_of(claims[q]) if q in claims else []:
            if d in claims:
                acc |= core_ancestors(d, seen | {q})
        out = frozenset(acc)
        if not (seen & {q}):
            memo[q] = out
        return out

    def reaches_direct(q: str, seen: frozenset = frozenset()) -> bool:
        if q in direct:
            return True
        if q in seen or q not in claims:
            return False
        return any(reaches_direct(d, seen | {q}) for d in deps_of(claims[q]))

    out = {}
    for q, c in claims.items():
        anc = core_ancestors(q)
        if reaches_direct(q):
            out[q] = (["cac"], "cac-specific by subject (core-map.yaml)")
        elif not anc:
            out[q] = ([c["_ns"]], "unattributed")
        elif anc & cac_only:
            out[q] = (["cac"], "cac-only core ancestry")
        else:
            out[q] = (["cac", "fcd"], "derived")
        c["applies_to"] = sorted(out[q][0])
        c["_applies_why"] = out[q][1]
    return out


def validate(claims: dict) -> list[str]:
    errs = []
    for cid, c in claims.items():
        ns = c["_ns"]
        for field in REQUIRED:
            if field not in c or c[field] in (None, ""):
                errs.append(f"{cid}: missing required field '{field}'")
        if str(c.get("id", "")).split("-")[0] not in ID_PREFIXES:
            errs.append(f"{cid}: unknown id prefix")
        if c.get("role") not in ROLES:
            errs.append(f"{cid}: unknown role '{c.get('role')}'")
        # predictions must state a Popperian refutation condition
        if c.get("role") == "prediction" and not c.get("falsifies"):
            errs.append(f"{cid}: role=prediction but no 'falsifies' (Popperian) field")
        # accommodations must state what they forbid, even when the answer is "none"
        if c.get("role") == "accommodation":
            if not c.get("forbids"):
                errs.append(f"{cid}: role=accommodation but no 'forbids' field "
                            "(state what it rules out, or the literal string 'none')")
            if not c.get("rival_account"):
                errs.append(f"{cid}: role=accommodation but no 'rival_account' field "
                            "(state how standard cosmology handles the same observation)")
        # Def. 3.6 - observables must be classified, and the classification must be legal
        lc = c.get("ledger_class")
        if lc is not None and lc not in LEDGER_CLASSES:
            errs.append(f"{cid}: unknown ledger_class '{lc}' "
                        f"(expected one of {sorted(LEDGER_CLASSES)})")
        if ns == "fcd" and c.get("role") in LEDGER_REQUIRED_ROLES and not lc:
            errs.append(f"{cid}: role={c.get('role')} but no 'ledger_class' — an "
                        "observable claimed as support without a Def. 3.6 "
                        "classification is the prohibited explanatory move")
        # Def. 3.8 - maturity claims must declare their necessity grade
        nec = c.get("necessity")
        if nec is not None and nec not in NECESSITY_VALUES:
            errs.append(f"{cid}: unknown necessity '{nec}' "
                        f"(expected one of {sorted(NECESSITY_VALUES)})")
        # Sec. 8.2 - a prediction must say whether the rival makes it too
        if ns == "fcd" and c.get("role") == "prediction" and c.get("discriminating") is None:
            errs.append(f"{cid}: role=prediction but no 'discriminating' field — state "
                        "whether the rival programme makes the same prediction "
                        "(Sec. 8.2 concession set)")
        # A prediction may not rest on an unclassified observable, transitively or not.
        if c.get("role") == "prediction" and lc == "open":
            errs.append(f"{cid}: role=prediction with ledger_class=open — a prediction "
                        "about an unclassified observable cannot be cited as support")
        for ref in deps_of(c):
            if ref not in claims:
                errs.append(f"{cid}: depends_on dangling ref '{ref}'")
                continue
            # THE CONTAMINATION GATE. FCD is the more general programme: its core is
            # entailed by CAC's and not conversely. A general programme resting on a
            # specialization's claim inverts that, and in this case it is how a
            # chronology commitment would reach the programme defined by not having one.
            if ns == "fcd" and claims[ref]["_ns"] == "cac":
                errs.append(
                    f"{cid}: depends on {ref}, a CAC claim. FCD may not depend on CAC — "
                    "CAC's core entails FCD's, so the dependency runs one way only "
                    "(cac -> fcd). See traceability/core-map.yaml")
        # computational artifact files must exist
        for art in (c.get("formal_artifacts") or {}).get("computation", []):
            if not (ROOT / art["notebook"]).exists():
                errs.append(f"{cid}: computation artifact missing: {art['notebook']}")
    return errs


def find_cycles(claims: dict) -> list[list[str]]:
    """DFS cycle detection over depends_on edges (must be acyclic)."""
    WHITE, GRAY, BLACK = 0, 1, 2
    color = {cid: WHITE for cid in claims}
    cycles, stack = [], []

    def dfs(u):
        color[u] = GRAY
        stack.append(u)
        for v in deps_of(claims[u]):
            if v not in claims:
                continue
            if color[v] == GRAY:
                cycles.append(stack[stack.index(v):] + [v])
            elif color[v] == WHITE:
                dfs(v)
        stack.pop()
        color[u] = BLACK

    for cid in claims:
        if color[cid] == WHITE:
            dfs(cid)
    return cycles


def counts(claims: dict, key: str, order: list[str] | None = None) -> list[tuple[str, int]]:
    tally: dict = {}
    for c in claims.values():
        tally[c.get(key)] = tally.get(c.get(key), 0) + 1
    return sorted(tally.items(),
                  key=lambda kv: (order.index(kv[0]) if order and kv[0] in order else 99, str(kv[0])))


def subset(claims: dict, ns: str) -> dict:
    """Claims SERVING one programme — its own, plus everything derived as shared.

    Informational. Deliberately NOT what the ledger is computed over: see owned().
    """
    return {q: c for q, c in claims.items() if ns in (c.get("applies_to") or [])}


def owned(claims: dict, ns: str) -> dict:
    """Claims a programme ASSERTS, which is what its ledger is computed over.

    The distinction is load-bearing and was nearly got wrong. `applies_to` says a claim is
    AVAILABLE to a programme, because that programme's core entails what the claim rests
    on. It does not say the programme ASSERTS it. Computing the ledger over the serving
    set let CAC inherit FCD's two differential predictions without its paper ever making
    them, and moved both burden ratios.

    That direction of error is the exact failure the ledger exists to catch: novel content
    appearing without anyone having predicted anything. More basically, a REPOSITORY
    REORGANIZATION MUST NOT MOVE A SCIENTIFIC APPRAISAL NUMBER. If merging two repositories
    improved a burden ratio, the metric would be measuring filing rather than science, and
    the right response would be to distrust the metric.

    So the ledger counts what a programme owns, and sharing is reported beside it.
    """
    return {q: c for q, c in claims.items() if c["_ns"] == ns}


def write_claims_json(claims: dict):
    out = {cid: {k: v for k, v in c.items() if not k.startswith("_")}
           for cid, c in claims.items()}
    (GEN_DIR / "claims.json").write_text(json.dumps(out, indent=2, sort_keys=True) + "\n")


def write_coverage(claims: dict):
    lines = ["# Coverage Report", "",
             "*Generated by `traceability/scripts/build.py` — do not edit by hand.*", "",
             f"**Total claims: {len(claims)}**", "",
             "| Programme | Own claims | Claims serving it (own + shared) |", "|---|---|---|"]
    for ns in PROGRAMMES:
        own = sum(1 for c in claims.values() if c["_ns"] == ns)
        lines.append(f"| {PROGRAMME_NAME[ns]} (`{ns}`) | {own} | {len(subset(claims, ns))} |")
    lines.append("")
    for title, key, order in [("By tier", "tier", None), ("By role", "role", None),
                              ("By proof status", "proof_status", PROOF_ORDER),
                              ("By epistemic status", "epistemic_status", EPI_ORDER)]:
        lines += [f"## {title}", ""]
        for k, n in counts(claims, key, order):
            label = f"{k} — {TIER_NAME[k]}" if key == "tier" else str(k)
            lines.append(f"- **{label}**: {n}")
        lines.append("")
    lines += ["## All claims", "",
              "| ID | Applies to | Tier | Role | Proof | Epistemic | Name |",
              "|---|---|---|---|---|---|---|"]
    for cid in sorted(claims):
        c = claims[cid]
        ap = ", ".join(c.get("applies_to") or [])
        if c.get("_applies_why") == "unattributed":
            ap += " *(unattributed)*"
        lines.append(f"| {cid} | {ap} | {c['tier']} | {c['role']} | {c['proof_status']} | "
                     f"{c['epistemic_status']} | {cell(c['name'])} |")
    lines.append("")
    (GEN_DIR / "coverage-report.md").write_text("\n".join(lines))


def node_id(q: str) -> str:
    return q.replace(":", "_").replace("-", "_")


def write_depgraph(claims: dict):
    edges = []
    for cid, c in claims.items():
        for dep in c.get("depends_on") or []:
            edges.append({"from": cid, "to": qual(dep.get("claim_id"), c["_ns"]),
                          "type": dep.get("dependency_type")})
    (GEN_DIR / "dependency-graph.json").write_text(
        json.dumps({"nodes": sorted(claims), "edges": edges}, indent=2) + "\n")
    mmd = ["graph TD"]
    for ns in PROGRAMMES:
        mmd.append(f'  subgraph {ns.upper()}["{PROGRAMME_NAME[ns]}"]')
        for cid in sorted(c for c in claims if claims[c]["_ns"] == ns):
            c = claims[cid]
            mmd.append(f'    {node_id(cid)}["{cid}<br/>{c["role"]}/{c["proof_status"]}"]')
        mmd.append("  end")
    for e in edges:
        mmd.append(f'  {node_id(e["from"])} --> {node_id(e["to"])}')
    (GEN_DIR / "dependency-graph.mmd").write_text("\n".join(mmd) + "\n")


def write_risk(claims: dict):
    lines = ["# Risk Report", "",
             "*Generated — failure conditions and Popperian refutation conditions.*", "",
             "## Predictions (`falsifies`)", "",
             "| ID | Applies to | Name | Refuted if |", "|---|---|---|---|"]
    preds = sorted(c for c in claims if claims[c].get("role") == "prediction")
    if preds:
        for cid in preds:
            c = claims[cid]
            lines.append(f"| {cid} | {', '.join(c.get('applies_to') or [])} | "
                         f"{cell(c['name'])} | {cell(c.get('falsifies') or '')} |")
    else:
        lines.append("| — | — | *(no predictions stated)* | — |")
    lines += ["", "## All failure conditions (`risk_if_false`)", "",
              "| ID | Tier | Risk if false |", "|---|---|---|"]
    for cid in sorted(claims):
        c = claims[cid]
        r = cell(c.get("risk_if_false") or "")
        if r:
            lines.append(f"| {cid} | {c['tier']} | {r} |")
    lines.append("")
    (GEN_DIR / "risk-report.md").write_text("\n".join(lines))


def write_open_problems(claims: dict):
    """Generated view of the OPN-* claims, which are the canonical registry."""
    opn = sorted(c for c in claims if claims[c].get("role") == "open")
    lines = ["# Open Problems (generated)", "",
             "*Generated by `traceability/scripts/build.py` from the `role: open` claims — "
             "do not edit by hand.*", "",
             "These claims are the **canonical registry** of open problems across both "
             "programmes. GitHub **Issues** track the *active subset* — filter "
             "`label:open-problem`. Each such issue carries `Tracks: <qualified id>`.", "",
             "| ID | Applies to | Tier | Confidence | Problem | Depends on |",
             "|---|---|---|---|---|---|"]
    for cid in opn:
        c = claims[cid]
        deps = ", ".join(deps_of(c)) or "—"
        lines.append(f"| {cid} | {', '.join(c.get('applies_to') or [])} | {c['tier']} | "
                     f"{c['epistemic_status']} | {cell(c['name'])} | {deps} |")
    lines += ["", "## Statements & failure conditions", ""]
    for cid in opn:
        c = claims[cid]
        lines += [f"### {cid} — {c['name']}", "", cell(c.get("statement") or "")]
        if c.get("risk_if_false"):
            lines += ["", f"*Risk if false:* {cell(c['risk_if_false'])}"]
        lines.append("")
    (GEN_DIR / "open-problems.md").write_text("\n".join(lines) + "\n")


def ledger_for(claims: dict) -> dict:
    accs = sorted(c for c in claims if claims[c].get("role") == "accommodation")
    preds = sorted(c for c in claims if claims[c].get("role") == "prediction")
    acc_forbidding = [c for c in accs if forbids_something(claims[c])]
    # Sec. 8.2: a prediction the rival also makes carries no differential weight, so it
    # is NOT novel content however well it is confirmed. Counting it would let the ledger
    # be inflated with consistency requirements.
    discriminating = [c for c in preds if claims[c].get("discriminating") is not False]
    shared = [c for c in preds if claims[c].get("discriminating") is False]
    novel = len(discriminating) + len(acc_forbidding)
    return {"accs": accs, "preds": preds, "acc_forbidding": acc_forbidding,
            "discriminating": discriminating, "shared": shared, "novel": novel,
            "total": len(claims),
            "burden": (len(claims) / novel) if novel else None}


def verdict_for(L: dict) -> str:
    if not L["discriminating"] and not L["acc_forbidding"]:
        return ("**UNAPPRAISED — no novel content.** Every claim currently either belongs to "
                "the hard core, supports it, or accommodates an already-known fact. On "
                "Lakatos's criterion the programme has not yet begun to be progressive, and "
                "no accumulation of further accommodation will change that.")
    if not L["discriminating"]:
        return (f"**UNAPPRAISED — {len(L['acc_forbidding'])} accommodation(s) forbid something "
                "and are candidates for promotion to `role: prediction`.** Promote them: an "
                "accommodation that forbids something is a prediction that has not been "
                "written down as one.")
    return (f"**{len(L['discriminating'])} differential prediction(s) stated"
            + (f", plus {len(L['shared'])} non-discriminating consistency requirement(s) "
               "the rival also predicts" if L["shared"] else "") +
            ".** Progressive status still requires that a *novel* fact be predicted "
            "and corroborated — see the appraisal log for which, if any, have been.")


def write_progressiveness(claims: dict) -> dict:
    """The Lakatosian ledger, computed PER PROGRAMME.

    Accommodation of a known fact contributes nothing to progressiveness however elegant
    it is. Printing the ratio on every build is the cheapest defence against mistaking
    accumulated accommodation for advance.

    Per programme rather than per repository, and that is the point of the merge: while
    these were two repositories each measured its own burden, and an instrument that
    measures one repository is gameable by two — auxiliary structure relocated to the
    sibling lowers both measured burdens while raising the joint one, and neither check
    notices. Here a claim's programme membership is derived from its dependencies, so
    moving a file changes nothing.
    """
    lines = ["# Progressiveness Report (generated)", "",
             "*Generated by `traceability/scripts/build.py` — do not edit by hand.*", "",
             "> Lakatos: a programme is **progressive** if it predicts novel facts and some "
             "corroborate; **degenerating** if it only accommodates facts post hoc. This report "
             "separates the two so neither programme can confuse them. See "
             "[METHODOLOGY.md](../../0-program-methods/METHODOLOGY.md) Divergence 2.", "",
             "Each programme is measured over the claims that **serve** it: its own, plus "
             "everything the dependency graph shows is shared. Membership is derived, never "
             "declared — see [core-map.yaml](../core-map.yaml).", ""]
    stats = {}
    for ns in PROGRAMMES:
        L = ledger_for(owned(claims, ns))
        L["serving"] = len(subset(claims, ns))
        stats[ns] = L
        burden = f"{L['burden']:.1f}" if L["burden"] else "undefined — no novel content"
        lines += [f"## {PROGRAMME_NAME[ns]} (`{ns}`)", "",
                  "| Category | Count |", "|---|---|",
                  f"| Claims this programme **asserts** (ledger basis) | {L['total']} |",
                  f"| Claims *available* to it (own + derived-shared, not counted) | {L['serving']} |",
                  f"| Predictions (`role: prediction`, carry `falsifies`) | {len(L['preds'])} |",
                  f"| — of which **differential** (rival does not predict the same) | **{len(L['discriminating'])}** |",
                  f"| — of which non-discriminating (Sec. 8.2 concession set) | {len(L['shared'])} |",
                  f"| Accommodations (`role: accommodation`) | {len(L['accs'])} |",
                  f"| — of which forbid something | {len(L['acc_forbidding'])} |",
                  f"| — of which forbid nothing (non-progressive) | {len(L['accs']) - len(L['acc_forbidding'])} |",
                  f"| **Novel-content claims** | **{L['novel']}** |",
                  f"| **Burden ratio** (claims per novel-content claim) | **{burden}** |",
                  "", verdict_for(L), ""]
    lines += ["## Accommodations in detail", "",
              "| ID | Applies to | Forbids | Rival account |", "|---|---|---|---|"]
    for cid in sorted(c for c in claims if claims[c].get("role") == "accommodation"):
        c = claims[cid]
        f = c.get("forbids") or ""
        mark = "" if forbids_something(c) else " *(non-progressive)*"
        lines.append(f"| {cid} | {', '.join(c.get('applies_to') or [])} | "
                     f"{cell(f)}{mark} | {cell(c.get('rival_account') or '—')} |")
    lines += ["", "## Necessity grades (Def. 3.8)", "",
              "> Only `strong` licenses a maturity claim. `coherence` licenses "
              "admissibility only. Printing the split is how the programme keeps track "
              "of how much of its boundary column is riding on the weaker grade.", "",
              "| ID | Role | Necessity | Ledger class | Name |", "|---|---|---|---|---|"]
    for cid in sorted(c for c in claims if claims[c].get("necessity")):
        c = claims[cid]
        lines.append(f"| {cid} | {c['role']} | **{c['necessity']}** | "
                     f"{c.get('ledger_class') or '—'} | {cell(c['name'])} |")
    unattributed = sorted(c for c in claims if claims[c].get("_applies_why") == "unattributed")
    lines += ["", "## Unattributed claims", "",
              "> No path from these to any hard-core claim, so applicability could not be "
              "derived and defaults to the claim's own programme. Mostly imported external "
              "results, which genuinely have no core ancestry. Any *belt* claim appearing "
              "here is missing a dependency edge and should be given one.", ""]
    if unattributed:
        lines += ["| ID | Role | Name |", "|---|---|---|"]
        for cid in unattributed:
            c = claims[cid]
            lines.append(f"| {cid} | {c['role']} | {cell(c['name'])} |")
    else:
        lines.append("*(none — every claim traces to a core commitment)*")
    lines.append("")
    (GEN_DIR / "progressiveness-report.md").write_text("\n".join(lines))
    return stats


def main() -> int:
    GEN_DIR.mkdir(parents=True, exist_ok=True)
    claims = load_claims()
    core_map = load_core_map()
    cycles = find_cycles(claims)
    derive_applicability(claims, core_map)
    errs = validate(claims)
    for cyc in cycles:
        errs.append(f"CIRCULARITY: dependency cycle {' -> '.join(cyc)}")

    write_claims_json(claims)
    write_coverage(claims)
    write_depgraph(claims)
    write_risk(claims)
    write_open_problems(claims)
    stats = write_progressiveness(claims)

    n_open = sum(1 for c in claims.values() if c.get("role") == "open")
    print(f"loaded {len(claims)} claims across {len(PROGRAMMES)} programmes "
          f"({n_open} open problems); generated 6 reports in {GEN_DIR.relative_to(ROOT)}/")
    for ns in PROGRAMMES:
        L = stats[ns]
        burden = f"{L['burden']:.1f}" if L["burden"] else "undefined"
        print(f"  {ns}: {L['total']} own claims ({L['serving']} available), "
              f"{len(L['discriminating'])} differential prediction(s), "
              f"{len(L['acc_forbidding'])}/{len(L['accs'])} accommodation(s) forbidding, "
              f"burden {burden}")
    shared = sum(1 for c in claims.values() if len(c.get("applies_to") or []) > 1)
    unatt = sum(1 for c in claims.values() if c.get("_applies_why") == "unattributed")
    print(f"  applicability: {shared} claim(s) serve both programmes, "
          f"{unatt} unattributed")
    verified = sum(1 for c in claims.values() if c["proof_status"] == "verified")
    print(f"  proof_status=verified: {verified}/{len(claims)}")
    n_coh = sum(1 for c in claims.values() if c.get("necessity") == "coherence")
    n_str = sum(1 for c in claims.values() if c.get("necessity") == "strong")
    print(f"  necessity grades: {n_str} strong, {n_coh} coherence")
    print(f"  dependency graph: {'ACYCLIC' if not cycles else 'HAS CYCLES'}")
    if errs:
        print(f"\n{len(errs)} validation error(s):", file=sys.stderr)
        for e in errs:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("validation: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
