"""Post-render checks on an exported MP4. Writes qa/<variant>_report.json and a
contact sheet of sampled frames for visual review (by Claude or a human).

What this can catch: wrong size/fps/codec/duration, missing or silent audio,
black frames, frozen video, loudness off target, clipping, captions outside the
safe zone, missing disclosure label. What it cannot judge: whether faces look
real, whether the product is rendered faithfully, or ad-policy compliance.
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path


def _probe(path: Path) -> dict:
    out = subprocess.run(["ffprobe", "-v", "error", "-print_format", "json", "-show_streams",
                          "-show_format", str(path)], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def _stderr(cmd) -> str:
    return subprocess.run(cmd, capture_output=True, text=True).stderr


def check(brief, video: Path, variant: str = "v1") -> dict:
    cfg = brief["settings"]
    o = cfg["output"]
    want_dur = float(brief["duration_s"])
    r = {"file": str(video), "checks": [], "frames": None}

    def add(name, ok, detail=""):
        r["checks"].append({"check": name, "ok": bool(ok), "detail": detail})

    add("file exists", video.exists())
    if not video.exists():
        return r
    size = video.stat().st_size
    add("file size > 100 KB", size > 100_000, f"{size/1e6:.2f} MB")
    p = _probe(video)
    v = next((s for s in p["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in p["streams"] if s["codec_type"] == "audio"), None)
    add("video stream", v is not None)
    add("audio stream", a is not None)
    if v:
        add("resolution", (v["width"], v["height"]) == (o["width"], o["height"]), f"{v['width']}x{v['height']}")
        num, den = map(int, v["r_frame_rate"].split("/"))
        add("frame rate", abs(num / den - o["fps"]) < 0.01, f"{num/den:.2f}")
        add("codec h264", v["codec_name"] == "h264", v["codec_name"])
        add("pixel format yuv420p", v.get("pix_fmt") == "yuv420p", v.get("pix_fmt"))
    if a:
        add("codec aac", a["codec_name"] == "aac", a["codec_name"])
    dur = float(p["format"]["duration"])
    add("duration", abs(dur - want_dur) < 0.25, f"{dur:.2f}s (target {want_dur}s)")
    if v and a:
        vd, ad = float(v.get("duration", dur)), float(a.get("duration", dur))
        add("audio/video length match", abs(vd - ad) < 0.1, f"video {vd:.2f}s, audio {ad:.2f}s")

    err = _stderr(["ffmpeg", "-v", "info", "-i", str(video), "-vf", "blackdetect=d=0.3:pix_th=0.08",
                   "-an", "-f", "null", "-"])
    blacks = re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", err)
    add("no black segments >= 0.3s", not blacks, str(blacks[:5]))

    err = _stderr(["ffmpeg", "-v", "info", "-i", str(video), "-vf", "freezedetect=n=0.001:d=2.5",
                   "-an", "-f", "null", "-"])
    freezes = re.findall(r"freeze_start: ([\d.]+)", err)
    add("no frozen video >= 2.5s", not freezes, str(freezes[:5]))

    if a:
        err = _stderr(["ffmpeg", "-v", "info", "-i", str(video), "-af", "ebur128=peak=true", "-vn", "-f", "null", "-"])
        m = re.search(r"Integrated loudness:\s+I:\s+(-?[\d.]+) LUFS", err)
        pk = re.search(r"True peak:\s+Peak:\s+(-?[\d.inf]+) dBFS", err)
        lufs = float(m.group(1)) if m else None
        add("loudness near target", lufs is not None and abs(lufs - o["loudness_lufs"]) <= 1.5,
            f"{lufs} LUFS (target {o['loudness_lufs']})")
        if pk and pk.group(1) not in ("-inf",):
            add("no clipping (true peak <= -0.5 dBFS)", float(pk.group(1)) <= -0.5, f"{pk.group(1)} dBFS")
        err = _stderr(["ffmpeg", "-v", "info", "-i", str(video), "-af", "silencedetect=n=-45dB:d=3",
                       "-vn", "-f", "null", "-"])
        sil = re.findall(r"silence_start: ([\d.]+)", err)
        add("no silence >= 3s", not sil, str(sil[:5]))

    edit = brief.project_dir / "edits" / variant / "edit.json"
    if edit.exists():
        e = json.loads(edit.read_text())
        add("captions inside safe zone", not e["caption_safe_zone_issues"], str(e["caption_safe_zone_issues"]))
        plan_p = brief.project_dir / "scripts" / "script.yaml"
        has_presenter = plan_p.exists() and "shot: creator" in plan_p.read_text()
        needs_label = has_presenter and brief["creator"].get("type") == "synthetic" and brief["disclosure"].get("show_ai_label")
        add("AI disclosure label present", (not needs_label) or cfg["disclosure"]["synthetic_creator_label"] in e["label"],
            e["label"])

    # Contact sheet: 8 evenly spaced frames, for visual inspection.
    qa_dir = brief.project_dir / "qa"
    qa_dir.mkdir(exist_ok=True)
    sheet = qa_dir / f"{variant}_contact_sheet.jpg"
    step = max(dur / 8, 0.1)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vf",
                    f"fps=1/{step:.3f},scale=270:-1,tile=8x1", "-frames:v", "1", "-q:v", "3", str(sheet)])
    r["frames"] = str(sheet) if sheet.exists() else None

    log = qa_dir / "providers_log.json"
    if log.exists():
        uploads = sorted({x["uploaded_to"] for x in json.loads(log.read_text()) if x.get("uploaded_to")})
        r["third_parties_received_assets"] = uploads
    r["passed"] = all(c["ok"] for c in r["checks"])
    (qa_dir / f"{variant}_report.json").write_text(json.dumps(r, indent=1))
    return r
