"""Generate per-beat clips with the chosen providers, then assemble the final MP4.

Clips  -> generated/<beat>.mp4    (source footage, reused across edits)
Edit   -> edits/<variant>/        (caption PNGs, edit.json)
Export -> exports/<project>_<variant>.mp4  (H.264 + AAC, 1080x1920)
Ledger -> qa/providers_log.json   (which provider made what, and what left the machine)
"""
from __future__ import annotations

import datetime as dt
import json
import subprocess
from pathlib import Path

import yaml

from . import CONFIG_DIR
from .captions import group_words, render_card, render_label
from .providers import registry


def provider_cfg() -> dict:
    return yaml.safe_load((CONFIG_DIR / "providers.yaml").read_text())


def pick_provider(brief, beat, cfg):
    reg, pc = registry(), provider_cfg()
    if beat["shot"] == "endcard":
        return reg["endcard"](cfg, brief)
    # A beat may pin its provider (e.g. spend AI quota only on the hook).
    order = ([beat["provider"]] if beat.get("provider") else []) + \
        [brief["preferred_provider"]] + pc.get("fallback_order", [])
    if beat.get("provider") == "local_broll":
        order = ["local_broll"]
    for name in order:
        cls = reg.get(name)
        if not cls or beat["shot"] not in cls.kinds:
            continue
        if name == "hf_space":
            prov = cls(cfg, pc["providers"].get("hf_space", {}), brief)
        else:
            prov = cls(cfg)
        if name == "manual_import" and not prov.find(beat, brief.project_dir):
            continue
        if name == "local_broll" and not beat["visual"].get("image"):
            continue
        pf = prov.preflight()
        if not pf.available:
            continue
        if pf.cost_gbp is None and cfg["budget"]["stop_if_cost_unknown"]:
            continue
        if (pf.cost_gbp or 0) > float(brief.get("budget_ceiling_gbp") or 0):
            continue
        return prov
    return None


def generate_clips(brief, plan, force=False) -> list[dict]:
    cfg = brief["settings"]
    log_path = brief.project_dir / "qa" / "providers_log.json"
    log = json.loads(log_path.read_text()) if log_path.exists() else []
    results = []
    for beat in plan["beats"]:
        out = brief.project_dir / "generated" / f"{beat['id']}.mp4"
        if out.exists() and not force:
            results.append({"beat": beat["id"], "clip": str(out), "provider": "cached"}); continue
        prov = pick_provider(brief, beat, cfg)
        if prov is None:
            # A creator shot with no free provider: fall back to product b-roll so the
            # edit still renders, and record the gap honestly.
            if beat["shot"] == "creator":
                beat = {**beat, "shot": "lifestyle",
                        "visual": {**beat["visual"], "image": brief["product_images"][0]}}
                prov = pick_provider(brief, beat, cfg)
            if prov is None:
                results.append({"beat": beat["id"], "clip": None, "provider": None,
                                "error": "no available zero-cost provider"}); continue
            results.append({"beat": beat["id"], "note": "creator shot replaced by product b-roll"})
        pf = prov.preflight()
        try:
            prov.generate(beat, brief.project_dir, out)
        except Exception as e:  # noqa: BLE001 - remote quota/outage: fall back, record it
            if prov.name == "local_broll" or not beat["visual"].get("image"):
                raise
            err = f"{prov.name} failed: {type(e).__name__}: {str(e)[:300]}"
            log.append({"beat": beat["id"], "provider": prov.name, "error": err,
                        "uploaded_to": pf.uploads_assets_to,
                        "at": dt.datetime.now().isoformat(timespec="seconds")})
            results.append({"beat": beat["id"], "error": err, "fallback": "local_broll"})
            from .providers.local_broll import LocalBroll
            prov = LocalBroll(cfg)
            pf = prov.preflight()
            prov.generate(beat, brief.project_dir, out)
        entry = {"beat": beat["id"], "clip": str(out), "provider": prov.name, "cost_gbp": pf.cost_gbp,
                 "uploaded_to": pf.uploads_assets_to, "at": dt.datetime.now().isoformat(timespec="seconds")}
        log.append(entry); results.append(entry)
    log_path.parent.mkdir(exist_ok=True)
    log_path.write_text(json.dumps(log, indent=1))
    return results


def assemble(brief, plan, variant="v1", music: Path | None = None) -> Path:
    cfg = brief["settings"]
    o = cfg["output"]
    W, H, fps = o["width"], o["height"], o["fps"]
    pdir = brief.project_dir
    edit_dir = pdir / "edits" / variant
    edit_dir.mkdir(parents=True, exist_ok=True)
    total = float(plan["duration_s"])

    clips = [pdir / "generated" / f"{b['id']}.mp4" for b in plan["beats"]]
    missing = [str(c) for c in clips if not c.exists()]
    if missing:
        raise FileNotFoundError(f"missing clips: {missing}")

    # Captions from word timings (TTS) -> PNG cards.
    words = json.loads((pdir / "audio" / "words.json").read_text())
    endcard_start = next((b["start"] for b in plan["beats"] if b["shot"] == "endcard"), total)
    cards = []
    for b in plan["beats"]:
        if b["shot"] == "endcard":
            continue
        bw = [w for w in words if b["start"] - 0.05 <= w[1] < b["start"] + b["duration"]]
        cards += [(t, s_, min(e, b["start"] + b["duration"]))
                  for t, s_, e in group_words(bw, cfg["captions"]["max_words_per_card"])]
    overlays, safe_issues = [], []
    for i, (text, s, e) in enumerate(cards):
        info = render_card(text, cfg, edit_dir / f"cap_{i:03d}.png")
        if not info["in_safe_zone"]:
            safe_issues.append(text)
        overlays.append((info["path"], s, min(e, endcard_start)))

    disc = brief["disclosure"]
    label_parts = []
    has_presenter = any(b["shot"] == "creator" for b in plan["beats"])
    if has_presenter and brief["creator"].get("type") == "synthetic" and disc.get("show_ai_label"):
        label_parts.append(cfg["disclosure"]["synthetic_creator_label"])
    # Generated or imported (non-photo) footage is labelled as AI-generated.
    log_p = pdir / "qa" / "providers_log.json"
    latest = {}                               # clip file -> provider of its newest render
    if log_p.exists():
        for x in json.loads(log_p.read_text()):
            if x.get("clip"):
                latest[Path(x["clip"]).name] = x.get("provider")
    gen = {c for c, prov in latest.items() if prov in ("hf_space", "manual_import")}
    if not has_presenter and any(c.name in gen for c in clips):
        label_parts.append("AI-generated footage")
    if disc.get("extra_text"):
        label_parts.append(disc["extra_text"])
    if label_parts:
        overlays.append((render_label(" · ".join(label_parts), cfg, edit_dir / "label.png")["path"], 0, total))

    # Video: concat beats, then overlay every PNG in its time window.
    inputs = []
    for c in clips:
        inputs += ["-i", str(c)]
    n = len(clips)
    # Conform each clip to its beat length (beats may have been re-timed to the voiceover
    # after the clip was made): hold the last frame if short, trim if long.
    parts = "".join(
        f"[{i}:v]settb=AVTB,fps={fps},scale={W}:{H},setsar=1,tpad=stop_mode=clone:stop_duration=10,"
        f"trim=duration={b['duration']},setpts=PTS-STARTPTS[c{i}];"
        for i, b in enumerate(plan["beats"]))
    chain = parts + "".join(f"[c{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0[v0]"
    for j, (png, s, e) in enumerate(overlays):
        inputs += ["-i", png]
        chain += f";[v{j}][{n + j}:v]overlay=0:0:enable='between(t,{s:.3f},{e:.3f})'[v{j + 1}]"
    # Photos decode as full-range (yuvj420p); convert to standard TV-range yuv420p.
    chain += f";[v{len(overlays)}]scale=in_range=auto:out_range=tv,format=yuv420p[vout]"
    vlast = "[vout]"

    # Audio: voiceover (+ optional licensed music ducked under it), loudness-normalised.
    vo_idx = n + len(overlays)
    inputs += ["-i", str(pdir / "audio" / "voiceover.wav")]
    lufs, tp = o["loudness_lufs"], o["true_peak_db"]
    if music:
        inputs += ["-stream_loop", "-1", "-i", str(music)]
        chain += (f";[{vo_idx + 1}:a]volume=0.18[m];[{vo_idx}:a]asplit[vo][sc];"
                  f"[m][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[md];"
                  f"[vo][md]amix=inputs=2:normalize=0[am]")
        alabel = "[am]"
    else:
        alabel = f"[{vo_idx}:a]"
    chain += f";{alabel}atrim=0:{total},loudnorm=I={lufs}:TP={tp}:LRA=11,aresample=48000[a]"

    graph_file = edit_dir / "filter_graph.txt"
    graph_file.write_text(chain)
    out = pdir / "exports" / f"{brief['project_name']}_{variant}.mp4"
    out.parent.mkdir(exist_ok=True)
    cmd = ["ffmpeg", "-y", "-v", "error", *inputs, "-/filter_complex", str(graph_file),
           "-map", vlast, "-map", "[a]", "-t", str(total), "-r", str(fps),
           "-c:v", o["video_codec"], "-crf", str(o["crf"]), "-preset", o["preset"], "-pix_fmt", "yuv420p",
           "-c:a", o["audio_codec"], "-b:a", o["audio_bitrate"], "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    (edit_dir / "edit.json").write_text(json.dumps({
        "variant": variant, "clips": [str(c) for c in clips], "captions": len(cards),
        "caption_safe_zone_issues": safe_issues, "music": str(music) if music else None,
        "label": " · ".join(label_parts), "export": str(out)}, indent=1))
    return out
