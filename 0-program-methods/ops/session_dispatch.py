#!/usr/bin/env python3
"""Session dispatch — the one harness of Charter Appendix B.

Appendix B: "one harness distributes the Rule 0 package and collects deliverables in the
required format." This is it. It assembles packages with session_package.py, runs the
stages in dependency order, applies the per-role provider and data-policy configuration
from roster.yaml, and archives every request and response as the item-4 session record.

Three properties are deliberate.

DRY RUN BY DEFAULT. Dispatch spends the human lead's credits. The default run writes the
exact bytes that would be sent and stops; `--confirm-spend` is the only way to make a
network call, and the estimate is printed before it happens.

PREFLIGHT IS A GATE, NOT A SUGGESTION. Appendix B's four requirements are "verified before
each session convening", so a failing preflight refuses the dispatch outright rather than
warning past it. `--skip-preflight` exists for offline dry runs and is refused for real
dispatch: an unverified environment produces deliverables that look exactly like verified
ones, which is the whole failure mode.

STAGES RUN IN DEPENDENCY ORDER. Prompt C compares the candidate definitions and Prompt D
attacks them, so neither can run before A and B return. Stage 3's consistency and citation
passes carry everything. That ordering is also what makes the data-policy split factual:
stage 1 carries only the public Rule 0 package, later stages carry unpublished CANDIDATE
output and are configured to deny data collection.

  python3 0-program-methods/ops/session_dispatch.py --session D3               # dry run
  python3 0-program-methods/ops/session_dispatch.py --session D3 --confirm-spend

Everything it returns is CANDIDATE. Nothing it returns is ratified by being returned.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from environment_preflight import pins_for, resolve_key  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OPS = Path(__file__).resolve().parent
ROSTER = OPS / "roster.yaml"
TIMEOUT = 900


def sh(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)


def sha16(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def draft_digest() -> tuple[str, str]:
    papers = sorted((ROOT / "1-hypothesis" / "fcd" / "paper").glob("FCD-v*.md"))
    if not papers:
        sys.exit("::error::no ratified draft found")
    return papers[-1].name, hashlib.sha256(papers[-1].read_bytes()).hexdigest()[:16]


def build_packages(session: str, out: Path) -> dict:
    r = sh([sys.executable, str(OPS / "session_package.py"),
            "--session", session, "--out", str(out)])
    if r.returncode != 0:
        sys.exit(f"::error::package assembly failed:\n{r.stderr}")
    return {p.stem.split("-", 1)[1]: p for p in out.glob("*.md")}


def candidate_attachment(prior: list[dict]) -> str:
    """Prior-stage candidates, attached verbatim.

    Attribution is by ROLE and PROMPT, never by model name. Prompt C weighs the
    definitions and Prompt D attacks them; neither should be weighing the vendor. The
    model that produced each is in the session record, where provenance belongs.
    """
    if not prior:
        return ""
    blocks = [f"## CANDIDATE {i + 1} — {c['prompt']} (role: {c['role']})\n\n{c['text']}"
              for i, c in enumerate(prior)]
    return ("\n\n---\n\n# ATTACHED: CANDIDATE outputs from earlier stages of this session\n\n"
            "Unratified. Treat each as a proposal under test, not as settled text.\n\n"
            + "\n\n---\n\n".join(blocks))


def provider_block(role: dict, slug: str, candidate_bearing: bool, policy: dict) -> dict:
    pol = policy["candidate_bearing" if candidate_bearing else "public_package_only"]
    block = {"allow_fallbacks": bool(role.get("allow_fallbacks", True)),
             "data_collection": pol["data_collection"]}
    pins = pins_for(role, slug)
    if pins:
        block["order"] = pins
    return block


def call(base_url: str, key: str, body: dict) -> dict:
    req = urllib.request.Request(
        f"{base_url}/chat/completions",
        data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json",
                 "X-Title": "FCD formal research team"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
            return json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        return {"error": {"status": e.code, "body": e.read().decode()[:2000]}}
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        return {"error": {"status": None, "body": str(e)}}


def main() -> int:
    ap = argparse.ArgumentParser(description="Dispatch an FCD session through the gateway.")
    ap.add_argument("--session", default="D3")
    ap.add_argument("--confirm-spend", action="store_true",
                    help="actually call the gateway (default is a dry run)")
    ap.add_argument("--skip-preflight", action="store_true",
                    help="dry runs only; refused with --confirm-spend")
    ap.add_argument("--stage", type=int, help="run one stage only")
    args = ap.parse_args()

    cfg = yaml.safe_load(ROSTER.read_text())
    gateway, roles, policy = cfg["gateway"], cfg["roles"], cfg["data_policy"]
    session = cfg["sessions"].get(args.session)
    if session is None:
        sys.exit(f"::error::no session '{args.session}' in roster.yaml")

    if args.skip_preflight and args.confirm_spend:
        sys.exit("::error::--skip-preflight is refused with --confirm-spend. Appendix B "
                 "requires the four requirements verified before each convening, and an "
                 "unverified session's deliverables are indistinguishable from verified "
                 "ones after the fact.")

    if not args.skip_preflight:
        pre = sh([sys.executable, str(OPS / "environment_preflight.py"),
                  "--session", args.session]
                 + (["--for-dispatch"] if args.confirm_spend else []))
        print(pre.stdout or pre.stderr)
        if pre.returncode != 0:
            return 1

    key = resolve_key(gateway) if args.confirm_spend else None
    if args.confirm_spend and not key:
        sys.exit("::error::no gateway credential resolved")

    paper, digest = draft_digest()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    record_dir = ROOT / cfg["session_record"]["dir"] / f"{args.session}-{stamp}"

    mode = "DISPATCH" if args.confirm_spend else "DRY RUN"
    print("=" * 72)
    print(f"  FCD session dispatch  |  {args.session}  |  {mode}")
    print(f"  Rule 0 package: {paper} (sha256:{digest})")
    print("=" * 72)

    with tempfile.TemporaryDirectory() as td:
        packages = build_packages(args.session, Path(td))
        collected: list[dict] = []
        manifest: list[dict] = []

        for stage in session["stages"]:
            if args.stage and stage["stage"] != args.stage:
                continue
            cb = stage["candidate_bearing"]
            print(f"\n--- stage {stage['stage']} "
                  f"({'candidate-bearing' if cb else 'public package only'}) ---")
            attach = candidate_attachment(collected) if cb else ""
            stage_out: list[dict] = []

            for d in stage["dispatch"]:
                role = roles[d["role"]]
                pkg = packages.get(d["prompt"])
                if pkg is None:
                    print(f"  ! no package for prompt {d['prompt']} — skipped")
                    continue
                content = pkg.read_text() + attach

                for slug in role["models"]:
                    body = {
                        "model": slug,
                        "messages": [{"role": "user", "content": content}],
                        "max_tokens": cfg["spend"]["output_tokens_budget"],
                        "provider": provider_block(role, slug, cb, policy),
                    }
                    label = f"stage{stage['stage']}-{d['prompt']}-{slug.replace('/', '_')}"
                    print(f"  {d['prompt']:<14} {d['role']:<24} {slug:<26} "
                          f"{len(content) // 4:>6} tok  provider={body['provider']}")

                    entry = {"session": args.session, "stage": stage["stage"],
                             "prompt": d["prompt"], "role": d["role"], "model": slug,
                             "candidate_bearing": cb, "draft": paper,
                             "draft_sha256_16": digest, "dispatched_utc": stamp,
                             "request": {k: v for k, v in body.items() if k != "messages"},
                             "request_chars": len(content),
                             "request_sha256_16": sha16(content)}
                    record_dir.mkdir(parents=True, exist_ok=True)

                    if args.confirm_spend:
                        resp = call(gateway["base_url"], key, body)
                        text = ""
                        if "error" in resp:
                            entry["error"] = resp["error"]
                            print(f"    ERROR {resp['error']['status']}: "
                                  f"{resp['error']['body'][:200]}")
                        else:
                            text = (resp.get("choices") or [{}])[0].get(
                                "message", {}).get("content", "")
                            served = resp.get("provider") or "?"
                            entry["served_by"] = served
                            entry["usage"] = resp.get("usage")
                            entry["response_sha256_16"] = sha16(text)
                            entry["response_chars"] = len(text)
                            print(f"    returned {len(text) // 4} tok, served by {served}")
                            # Item 1 exists for exactly this: a pin that did not hold is a
                            # corrupted session, and it is only visible right here.
                            pins = pins_for(role, slug)
                            if pins and served != "?" and not any(
                                    str(served).lower().startswith(p.split("/")[0].lower())
                                    for p in pins):
                                entry["pin_violation"] = True
                                print(f"    !! PIN VIOLATION — pinned {pins}, served by "
                                      f"{served}. Discard this deliverable.")
                            stage_out.append({"prompt": d["prompt"], "role": d["role"],
                                              "text": text})
                        # Protected material stays out of the public record. The full
                        # exchange and the candidate prose are gitignored; the manifest
                        # entry above carries the audit trail item 4 actually needs.
                        (record_dir / f"{label}.full.json").write_text(
                            json.dumps({**entry, "response": resp}, indent=2))
                        if text:
                            (record_dir / f"{label}.CANDIDATE.md").write_text(text)
                    else:
                        (record_dir / f"{label}.DRYRUN.request.md").write_text(content)
                    manifest.append(entry)

            collected.extend(stage_out)

        # A manifest is written only for a real dispatch. A dry run produces no record
        # because nothing happened, and a committed audit trail full of runs that were
        # never sent is a worse trail than none.
        if args.confirm_spend:
            (record_dir / "manifest.json").write_text(json.dumps(
                {"session": args.session, "draft": paper, "draft_sha256_16": digest,
                 "dispatched_utc": stamp,
                 "charter": "Appendix B item 4 — request/response record; candidate prose "
                            "excluded per Rule 8 (this repository is public)",
                 "calls": manifest}, indent=2))

    print("\n" + "=" * 72)
    print(f"  session record: {record_dir.relative_to(ROOT)}")
    if args.confirm_spend:
        print(f"  {len(collected)} CANDIDATE deliverable(s) collected.")
        print("  Every one is CANDIDATE. Charter Sec. 3.2: nothing is ratified by being")
        print("  produced, and Sec. 3.3 requires the long-context pass before any")
        print("  promotion eligibility. Human ratification closes a Decision Log item.")
    else:
        print("  DRY RUN — nothing sent, nothing spent. Re-run with --confirm-spend.")
        print("  Stage 2 and 3 token counts above exclude the candidate attachment, which")
        print("  does not exist until stage 1 has actually run. The preflight's context")
        print("  ceiling budgets for it; these figures are the floor, not the estimate.")
    print("=" * 72)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
