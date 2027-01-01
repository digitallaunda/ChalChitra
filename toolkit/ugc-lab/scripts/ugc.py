#!/usr/bin/env python3
"""UGC Lab command line.

  ugc new <project>                 copy projects/_template to projects/<project>
  ugc validate <project>            check the brief (facts, images, disclosure, budget)
  ugc preflight <project>           tools, providers, cost and upload status per beat
  ugc plan <project>                draft scripts/script.yaml (never overwrites an edited one)
  ugc check-script <project>        every line must trace back to verified facts / CTA
  ugc voice <project>               voiceover.wav + word timings from scripts/script.yaml
  ugc clips <project> [--force]     generate per-beat clips with zero-cost providers
  ugc render <project> [--variant v1] [--music path]   assemble the final MP4
  ugc qa <project> [--variant v1]   post-render checks + contact sheet
  ugc all <project>                 validate -> check-script -> voice -> clips -> render -> qa
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# Load .env (HF_TOKEN etc.) without printing anything.
_env = Path(__file__).resolve().parent.parent / ".env"
if _env.exists():
    import os
    for _l in _env.read_text().splitlines():
        if "=" in _l and not _l.lstrip().startswith("#"):
            _k, _v = _l.split("=", 1)
            if _v.strip():
                os.environ.setdefault(_k.strip(), _v.strip())

from ugclab import PROJECTS_DIR, brief as briefmod, plan as planmod  # noqa: E402
from ugclab import assemble, qa, tts  # noqa: E402
from ugclab.assemble import pick_provider  # noqa: E402


def need_ok(b):
    for w in b.warnings:
        print(f"  warn: {w}")
    if not b.ok:
        for e in b.errors:
            print(f"  ERROR: {e}")
        sys.exit("brief invalid; fix the errors above")


def cmd_new(a):
    dst = PROJECTS_DIR / a.project
    if dst.exists():
        sys.exit(f"{dst} already exists; refusing to overwrite")
    shutil.copytree(PROJECTS_DIR / "_template", dst)
    for d in ("assets", "scripts", "storyboards", "audio", "generated/incoming", "edits", "exports", "qa"):
        (dst / d).mkdir(parents=True, exist_ok=True)
    print(f"created {dst}; put product photos in assets/ and fill brief.yaml")


def cmd_validate(a):
    b = briefmod.load(a.project)
    need_ok(b)
    print(f"brief OK: {b['brand_name']} / {b['product_name']} ({b['video_style']}, {b['duration_s']}s)")
    return b


def cmd_preflight(a):
    b = cmd_validate(a)
    print("\ntools:")
    for t in ("ffmpeg", "ffprobe"):
        print(f"  {t:8} {'ok' if shutil.which(t) else 'MISSING'}")
    try:
        import edge_tts  # noqa: F401
        print("  edge-tts ok")
    except ImportError:
        print("  edge-tts missing (pip install edge-tts)")
    try:
        plan = planmod.load_plan(b)
    except FileNotFoundError as e:
        print(f"\n{e}"); return
    print("\nbeats -> provider (cost, uploads):")
    total_cost, uploads = 0.0, set()
    for beat in plan["beats"]:
        prov = pick_provider(b, beat, b["settings"])
        if prov is None:
            print(f"  {beat['id']:10} {beat['shot']:9} NO zero-cost provider"
                  + ("  -> will fall back to product b-roll" if beat["shot"] == "creator" else ""))
            continue
        pf = prov.preflight()
        total_cost += pf.cost_gbp or 0
        if pf.uploads_assets_to:
            uploads.add(pf.uploads_assets_to)
        print(f"  {beat['id']:10} {beat['shot']:9} {prov.name:14} £{pf.cost_gbp or 0:.2f}  "
              f"{pf.uploads_assets_to or 'local only'}")
    print(f"\nestimated cost £{total_cost:.2f} (ceiling £{b['budget_ceiling_gbp']}); "
          f"assets leave the machine to: {', '.join(sorted(uploads)) or 'nowhere'}")


def cmd_plan(a):
    b = cmd_validate(a)
    res = planmod.draft(b)
    print(f"wrote {res['path']} ({len(res['beats'])} beats). Edit the lines, then `ugc check-script`.")


def cmd_check_script(a):
    b = cmd_validate(a)
    problems = planmod.check(b, planmod.load_plan(b))
    for p in problems:
        print(f"  PROBLEM: {p}")
    if problems:
        sys.exit("script has untraceable claims")
    print("script OK: every line traces back to the brief")


def cmd_voice(a):
    b = cmd_validate(a)
    res = tts.build_voiceover(b, planmod.load_plan(b))
    for o in res["overruns"]:
        print(f"  warn: {o}")
    print(f"voiceover: {res['voiceover']} ({res['words']} timed words)")


def cmd_clips(a):
    b = cmd_validate(a)
    for r in assemble.generate_clips(b, planmod.load_plan(b), force=a.force):
        print("  ", json.dumps(r))


def cmd_render(a):
    b = cmd_validate(a)
    out = assemble.assemble(b, planmod.load_plan(b), a.variant, Path(a.music) if a.music else None)
    print(f"exported {out}")


def cmd_qa(a):
    b = briefmod.load(a.project)
    video = b.project_dir / "exports" / f"{b['project_name']}_{a.variant}.mp4"
    r = qa.check(b, video, a.variant)
    for c in r["checks"]:
        print(f"  {'PASS' if c['ok'] else 'FAIL'}  {c['check']:38} {c['detail']}")
    print(f"\ncontact sheet: {r['frames']}")
    print(f"third parties that received assets: {r.get('third_parties_received_assets') or 'none'}")
    print("QA PASSED" if r["passed"] else "QA FAILED")
    if not r["passed"]:
        sys.exit(1)


def cmd_all(a):
    cmd_check_script(a)
    cmd_voice(a)
    a.force = False
    cmd_clips(a)
    cmd_render(a)
    cmd_qa(a)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("new", "validate", "preflight", "plan", "check-script", "voice", "clips", "render", "qa", "all"):
        p = sub.add_parser(name)
        p.add_argument("project")
        p.add_argument("--variant", default="v1")
        p.add_argument("--music")
        p.add_argument("--force", action="store_true")
    a = ap.parse_args()
    globals()["cmd_" + a.cmd.replace("-", "_")](a)


if __name__ == "__main__":
    main()
