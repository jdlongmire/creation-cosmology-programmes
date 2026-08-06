#!/usr/bin/env python3
"""Execution-environment preflight — Charter Appendix B, verified against the live gateway.

Appendix B lists four configuration requirements "verified before each session convening".
The word doing the work is *verified*. Item 2 spells out why: verify current provider terms
"at configuration time, not from memory". A roster file IS memory. Left unchecked it decays
silently — a model slug is retired, a provider drops an endpoint, a gateway starts routing
a pinned role somewhere shorter — and none of that surfaces in a deliverable. The
deliverable comes back well-formed and the session is quietly corrupt.

So this script never trusts roster.yaml. It treats the file as a DECLARATION and tests it
against the live OpenRouter catalog:

  1. Provider pinning     — critical slots have fallbacks disabled and pin to endpoint tags
                            that actually exist for that model right now.
  2. Data-policy filter   — candidate-bearing stages deny data collection; public-package
                            stages are not needlessly narrowed (charter-v0.3.3 re-scope).
  3. Context ceiling      — the PINNED ENDPOINT's context length, not the model-level
                            headline, clears the largest request the session will assemble.
  4. Session record       — the archive directory exists and is writable before any call.

Plus two things Appendix B does not require but spending real credits does: every model
slug resolves, and a cost estimate is printed from live pricing before anything is sent.

FAILS CLOSED. No network, no catalog, no verification — no session. An unverifiable
environment is not a passing one, and a cached answer is exactly the memory item 2 forbids.

  python3 0-program-methods/ops/environment_preflight.py --session D3
  python3 0-program-methods/ops/environment_preflight.py --session D3 --for-dispatch

`--for-dispatch` additionally requires the API key to be resolvable, which a pure
configuration check does not need.

Exit code is nonzero if any requirement FAILs. Sends nothing, spends nothing.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
ROSTER = Path(__file__).resolve().parent / "roster.yaml"
CATALOG_URL = "https://openrouter.ai/api/v1/models"
ENDPOINTS_URL = "https://openrouter.ai/api/v1/models/{slug}/endpoints"
TIMEOUT = 30

results: list[tuple[str, str, str]] = []


def add(level: str, label: str, detail: str = "") -> None:
    results.append((level, label, detail))


def fetch(url: str) -> dict:
    """GET JSON, or die. Failing closed is the point — see the module docstring."""
    try:
        with urllib.request.urlopen(url, timeout=TIMEOUT) as r:
            return json.loads(r.read().decode())
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError) as e:
        sys.exit(f"::error::cannot reach the gateway catalog ({url}): {e}\n"
                 "Appendix B item 2 requires verification at configuration time rather "
                 "than from memory. Unverifiable is not a pass.")


def resolve_key(cfg: dict) -> str | None:
    """Key from the environment, else from the declared key file. Never printed."""
    env = cfg.get("key_env", "OPENROUTER_API_KEY")
    if os.environ.get(env):
        return os.environ[env]
    kf = Path(os.path.expanduser(cfg.get("key_file", ""))) if cfg.get("key_file") else None
    if kf and kf.exists():
        for line in kf.read_text().splitlines():
            line = line.strip().removeprefix("export ").strip()
            if line.startswith(f"{env}="):
                return line.split("=", 1)[1].strip().strip("'\"")
    return None


def pins_for(role: dict, slug: str) -> list:
    """Provider pins for one model of a role.

    A list applies to every model the role runs; a slug-keyed mapping is required once a
    role runs models from different vendors, since a shared list would cross-check an xAI
    pin against an OpenAI model and report a failure that is really a config-shape error.
    """
    p = role.get("providers") or []
    return list(p.get(slug, [])) if isinstance(p, dict) else list(p)


def package_tokens(session: str) -> int:
    """Largest Rule 0 package, in approximate tokens.

    Built from the working tree by the same assembler the session will use, so the
    number is the real one rather than a remembered one. ~4 chars/token is coarse and
    deliberately so: it is compared against a 2x headroom requirement, not a limit.
    """
    import subprocess
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        r = subprocess.run(
            [sys.executable, str(Path(__file__).parent / "session_package.py"),
             "--session", session, "--out", td],
            capture_output=True, text=True, cwd=ROOT)
        if r.returncode != 0:
            sys.exit(f"::error::session_package.py failed, so the context ceiling cannot "
                     f"be measured:\n{r.stderr.strip()}")
        sizes = [len(p.read_text()) for p in Path(td).glob("*.md")]
    return max(sizes) // 4 if sizes else 0


def config_only(cfg: dict, session: dict, name: str) -> int:
    """Structural checks that need no network, for the session-wrap gate.

    This catches the drift that is actually likely between sessions: roster.yaml and
    session_package.py are edited independently, and a session assigning a prompt that no
    assembler builds fails at dispatch time rather than at commit time. It is deliberately
    NOT a substitute for the live pass — nothing here can tell you a model was retired or
    a provider dropped an endpoint, which is the whole point of item 2's "not from memory".
    """
    from session_package import SESSIONS
    roles = cfg["roles"]
    prompts = set(SESSIONS.get(name, {}).get("prompts", {}))
    errs = []
    for stage in session["stages"]:
        for d in stage["dispatch"]:
            if d["role"] not in roles:
                errs.append(f"stage {stage['stage']}: role '{d['role']}' is not defined "
                            "in roster.yaml")
            if d["prompt"] not in prompts:
                errs.append(f"stage {stage['stage']}: prompt '{d['prompt']}' has no "
                            "assembler in session_package.py — dispatch would skip it "
                            f"silently (available: {', '.join(sorted(prompts))})")
    for rid, role in roles.items():
        if role.get("critical_slot") and role.get("allow_fallbacks", True):
            errs.append(f"{rid}: critical slot with fallbacks enabled (Appendix B item 1)")
        p = role.get("providers")
        if isinstance(p, dict):
            for slug in role["models"]:
                if slug not in p:
                    errs.append(f"{rid}: model {slug} has no provider pin in the mapping")
    if cfg["data_policy"]["candidate_bearing"]["data_collection"] != "deny":
        errs.append("candidate-bearing traffic does not deny data collection (Rule 8)")
    if errs:
        for e in errs:
            print(f"::error::{e}", file=sys.stderr)
        return 1
    n = sum(len(s["dispatch"]) for s in session["stages"])
    print(f"OK — roster/assembler consistent for {name}: {len(session['stages'])} stages, "
          f"{n} dispatches, all prompts and roles resolve")
    print("  (structural only — the live Appendix B verification is a separate run)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify Charter Appendix B before a session.")
    ap.add_argument("--session", default="D3")
    ap.add_argument("--for-dispatch", action="store_true",
                    help="also require a resolvable API key")
    ap.add_argument("--config-only", action="store_true",
                    help="structural checks with no network; run by research-wrap. NOT a "
                         "substitute for the live verification before a session convenes")
    args = ap.parse_args()

    cfg = yaml.safe_load(ROSTER.read_text())
    gateway, roles = cfg["gateway"], cfg["roles"]
    session = cfg["sessions"].get(args.session)
    if session is None:
        sys.exit(f"::error::no session '{args.session}' in roster.yaml")

    print("=" * 72)
    print(f"  FCD execution-environment preflight  |  session {args.session}")
    if args.config_only:
        print("  CONFIG ONLY — structural checks, no gateway contact")
    else:
        print(f"  Charter Appendix B, verified live against {gateway['name']}")
    print("=" * 72)

    if args.config_only:
        return config_only(cfg, session, args.session)

    catalog = {m["id"]: m for m in fetch(CATALOG_URL)["data"]}
    print(f"\n  catalog: {len(catalog)} models reachable\n")

    # Which roles this session actually staffs, and whether their traffic is candidate-bearing.
    staffed: dict[str, bool] = {}
    for stage in session["stages"]:
        for d in stage["dispatch"]:
            staffed[d["role"]] = staffed.get(d["role"], False) or stage["candidate_bearing"]

    # ---- 0. every declared model resolves -------------------------------------------
    missing, wanted = [], []
    for rid in staffed:
        role = roles[rid]
        for slug in role["models"]:
            wanted.append((rid, slug))
            if slug not in catalog:
                missing.append(f"{rid} -> {slug}")
    if missing:
        add("FAIL", "roster resolution",
            "slug(s) absent from the live catalog: " + ", ".join(missing)
            + " — Appendix A requires re-verification at each convening")
    else:
        add("PASS", "roster resolution",
            f"{len(wanted)} model assignment(s) resolve for {len(staffed)} staffed role(s)")

    endpoints: dict[str, list] = {}
    for _, slug in wanted:
        if slug in catalog:
            endpoints[slug] = fetch(ENDPOINTS_URL.format(slug=slug))["data"]["endpoints"]

    # ---- 1. provider pinning (Appendix B item 1) ------------------------------------
    pin_errs, pin_ok = [], []
    for rid in staffed:
        role = roles[rid]
        critical = role.get("critical_slot", False)
        if critical and role.get("allow_fallbacks", True):
            pin_errs.append(f"{rid}: critical slot with allow_fallbacks enabled — "
                            "item 1 forbids fallback routing here")
        if critical and not role.get("providers"):
            pin_errs.append(f"{rid}: critical slot with no explicit provider preference")
        for slug in role["models"]:
            tags = {e.get("tag") for e in endpoints.get(slug, [])}
            if critical and not pins_for(role, slug):
                pin_errs.append(f"{rid}/{slug}: critical slot with no provider pin")
            for p in pins_for(role, slug):
                if p in tags:
                    pin_ok.append(f"{rid}/{slug} -> {p}")
                elif any(t and t.split("/")[0] == p for t in tags):
                    # A bare vendor tag legitimately matches its variants (openai,
                    # openai/flex, openai/priority) — that is still a pin to one vendor.
                    pin_ok.append(f"{rid}/{slug} -> {p}/*")
                else:
                    msg = (f"{rid}/{slug}: pinned provider '{p}' is not among that "
                           f"model's live endpoints ({', '.join(sorted(t for t in tags if t))})")
                    # Blocking on a critical slot, advisory elsewhere: a vanished pin on a
                    # non-critical role degrades to fallback routing, which is permitted there.
                    if critical:
                        pin_errs.append(msg)
                    else:
                        add("WARN", "provider pinning", msg)
    if pin_errs:
        add("FAIL", "provider pinning (item 1)", "\n           ".join(pin_errs))
    else:
        crit = [r for r in staffed if roles[r].get("critical_slot")]
        add("PASS", "provider pinning (item 1)",
            f"{len(pin_ok)} pin(s) resolve; fallbacks disabled on critical slot(s): "
            + ", ".join(sorted(crit)))

    # ---- 2. data-policy filter (Appendix B item 2, re-scoped charter-v0.3.3) --------
    pol = cfg["data_policy"]
    cb_roles = sorted(r for r, cb in staffed.items() if cb)
    open_roles = sorted(r for r, cb in staffed.items() if not cb)
    if pol["candidate_bearing"]["data_collection"] != "deny":
        add("FAIL", "data policy (item 2)",
            "candidate-bearing traffic is not set to deny data collection — unpublished "
            "CANDIDATE output is the protected material under Rule 8")
    else:
        zdr = sorted({e["tag"] for rid in cb_roles for slug in roles[rid]["models"]
                      for e in endpoints.get(slug, [])
                      if "zdr" in (e.get("tag") or "")})
        add("PASS", "data policy (item 2)",
            f"deny set on candidate-bearing role(s): {', '.join(cb_roles)}"
            + (f"\n           zero-data-retention endpoints available: {', '.join(zdr)}"
               if zdr else "")
            + (f"\n           not applied to public-package-only role(s): "
               f"{', '.join(open_roles)} (charter-v0.3.3 re-scope)" if open_roles else ""))

    # ---- 3. context ceiling (Appendix B item 3) -------------------------------------
    ctx_cfg = cfg["context"]
    pkg = package_tokens(args.session)
    largest = pkg + ctx_cfg["candidate_tokens_each"] * ctx_cfg["max_candidates"]
    need = int(largest * ctx_cfg["min_headroom_ratio"])
    short = []
    for rid in staffed:
        role = roles[rid]
        for slug in role["models"]:
            eps = endpoints.get(slug, [])
            pinned = [e for e in eps
                      if any((e.get("tag") or "").split("/")[0] == p.split("/")[0]
                             for p in pins_for(role, slug))] or eps
            if not pinned:
                continue
            worst = min(e.get("context_length") or 0 for e in pinned)
            if worst < need:
                short.append(f"{rid}/{slug}: worst pinned endpoint {worst:,} tok < "
                             f"{need:,} required")
    if short:
        add("FAIL", "context ceiling (item 3)", "\n           ".join(short)
            + "\n           item 3: if the gateway caps below native, that role goes direct")
    else:
        add("PASS", "context ceiling (item 3)",
            f"package {pkg:,} tok; largest stage-3 request ~{largest:,} tok; "
            f"every pinned endpoint clears {need:,} tok "
            f"({ctx_cfg['min_headroom_ratio']}x headroom)")

    # ---- 4. session record (Appendix B item 4) --------------------------------------
    rec = ROOT / cfg["session_record"]["dir"]
    try:
        rec.mkdir(parents=True, exist_ok=True)
        probe = rec / ".preflight-probe"
        probe.write_text("")
        probe.unlink()
        add("PASS", "session record (item 4)", f"{rec.relative_to(ROOT)} writable")
    except OSError as e:
        add("FAIL", "session record (item 4)", f"{rec} not writable: {e}")

    # ---- 5. key, only when dispatch is the intent -----------------------------------
    key = resolve_key(gateway)
    if args.for_dispatch:
        if key:
            add("PASS", "gateway credential", f"resolved from {gateway['key_env']} "
                                              "or the declared key file (value not logged)")
        else:
            add("FAIL", "gateway credential",
                f"{gateway['key_env']} unset and not found in {gateway.get('key_file')}")
    else:
        add("INFO", "gateway credential",
            "resolvable" if key else "not resolved (not required for a config check)")

    # ---- 6. spend estimate — see before spending ------------------------------------
    out_budget = cfg["spend"]["output_tokens_budget"]
    total, lines = 0.0, []
    for stage in session["stages"]:
        for d in stage["dispatch"]:
            role = roles[d["role"]]
            inp = pkg + (ctx_cfg["candidate_tokens_each"] * ctx_cfg["max_candidates"]
                         if stage["candidate_bearing"] else 0)
            for slug in role["models"]:
                m = catalog.get(slug)
                if not m:
                    continue
                p = m["pricing"]
                c = inp * float(p["prompt"]) + out_budget * float(p["completion"])
                total += c
                lines.append(f"stage {stage['stage']}  {d['prompt']:<14} {slug:<26} "
                             f"~${c:5.2f}")
    add("INFO", "spend estimate",
        f"~${total:.2f} for a full {args.session} session at a {out_budget:,}-token "
        f"output budget per call\n           " + "\n           ".join(lines))

    # ---- report ---------------------------------------------------------------------
    icon = {"PASS": "+", "WARN": "!", "FAIL": "x", "INFO": "."}
    for level, label, detail in results:
        print(f"  [{icon[level]}] {level:4} {label}" + (f" — {detail}" if detail else ""))

    fails = [r for r in results if r[0] == "FAIL"]
    warns = [r for r in results if r[0] == "WARN"]
    print("\n" + "=" * 72)
    if fails:
        print(f"  RESULT: FAIL — {len(fails)} requirement(s) unmet. Do not convene.")
        print("=" * 72)
        return 1
    print(f"  RESULT: PASS — Appendix B satisfied, {len(warns)} warning(s).")
    print("  Nothing has been sent. Dispatch is session_dispatch.py, and it spends.")
    print("=" * 72)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
