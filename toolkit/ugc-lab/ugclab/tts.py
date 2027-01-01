"""Voiceover adapters. Each returns (wav_path, word_timings[(word, start_s, end_s)]).

Engines:
  edge   Microsoft Edge read-aloud via the `edge-tts` package. Free, no key, natural
         neural voices, gives word timings. Caveat: it uses Microsoft's consumer
         read-aloud endpoint; its terms for commercial ad use are not clearly
         published. Fine for drafts; for final client ads prefer `file` or `kokoro`.
  kokoro Kokoro-82M (Apache-2.0 weights) via kokoro-onnx, fully local CPU. No word
         timings, so captions are spread proportionally.
  file   A user-supplied licensed recording (audio/voiceover.wav). Preferred for
         finals. Captions spread proportionally unless a .words.json sits beside it.
"""
from __future__ import annotations

import asyncio
import json
import subprocess
from pathlib import Path

from . import ROOT


def _run(cmd):
    subprocess.run(cmd, check=True, capture_output=True)


def duration(path: Path) -> float:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", str(path)], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def proportional_words(text: str, start: float, dur: float):
    words = text.split()
    if not words:
        return []
    weights = [len(w) + 2 for w in words]
    total, t, out = sum(weights), start, []
    for w, wt in zip(words, weights):
        d = dur * wt / total
        out.append((w, round(t, 3), round(t + d, 3)))
        t += d
    return out


def _edge(text: str, voice: str, out_mp3: Path, rate: str = "+0%", retries: int = 4):
    import edge_tts

    async def go():
        comm = edge_tts.Communicate(text, voice, rate=rate, boundary="WordBoundary")
        words = []
        with open(out_mp3, "wb") as f:
            async for chunk in comm.stream():
                if chunk["type"] == "audio":
                    f.write(chunk["data"])
                elif chunk["type"] == "WordBoundary":
                    s = chunk["offset"] / 1e7
                    words.append((chunk["text"], round(s, 3), round(s + chunk["duration"] / 1e7, 3)))
        return words

    last = None
    for _ in range(retries):          # the endpoint intermittently returns no audio
        try:
            return asyncio.run(go())
        except Exception as e:        # noqa: BLE001 - surfaced after retries
            last = e
    raise RuntimeError(f"edge-tts failed after {retries} tries: {last}")


def _kokoro(text: str, voice: str, out_wav: Path, model_dir: Path, speed: float = 1.0):
    from kokoro_onnx import Kokoro  # optional dependency
    import wave
    import numpy as np
    k = Kokoro(str(model_dir / "kokoro.onnx"), str(model_dir / "voices.bin"))
    samples, sr = k.create(text, voice=voice, speed=speed, lang="en-gb" if voice.startswith("b") else "en-us")
    pcm = (np.clip(samples, -1, 1) * 32767).astype("<i2").tobytes()
    with wave.open(str(out_wav), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm)


def synthesize_line(text: str, tts_cfg: dict, out_dir: Path, name: str, model_dir: Path | None = None):
    """One line -> 48 kHz mono wav + word timings relative to the line start."""
    out_dir.mkdir(parents=True, exist_ok=True)
    wav = out_dir / f"{name}.wav"
    engine = tts_cfg.get("engine", "edge")
    if engine == "edge":
        mp3 = out_dir / f"{name}.mp3"
        words = _edge(text, tts_cfg["voice"], mp3, tts_cfg.get("rate", "+0%"))
        # Trim the trailing silence edge-tts appends (leading silence is kept so the
        # word offsets stay valid).
        _run(["ffmpeg", "-y", "-v", "error", "-i", str(mp3), "-ac", "1", "-ar", "48000", "-af",
              "areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.05,areverse",
              str(wav)])
        mp3.unlink(missing_ok=True)
    elif engine == "kokoro":
        raw = out_dir / f"{name}.raw.wav"
        _kokoro(text, tts_cfg["voice"], raw, model_dir or Path(tts_cfg.get("model_dir") or ROOT / "models" / "kokoro"),
                float(tts_cfg.get("speed", 1.0)))
        # Trim leading and trailing silence (no word timings to keep in sync).
        trim = "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.03"
        _run(["ffmpeg", "-y", "-v", "error", "-i", str(raw), "-ac", "1", "-ar", "48000", "-af",
              f"{trim},areverse,{trim},areverse", str(wav)])
        raw.unlink(missing_ok=True)
        words = proportional_words(text, 0, duration(wav))
    else:
        raise ValueError(f"engine {engine!r} is per-project (file) or unknown; see build_voiceover")
    return wav, words


def build_voiceover(brief, plan: dict) -> dict:
    """Synthesize every beat line, place it at the beat start, write audio/voiceover.wav
    and audio/words.json (absolute timings). Lines that overrun their beat are reported."""
    pdir = brief.project_dir
    tts_cfg = brief.get("tts") or {}
    audio_dir = pdir / "audio"
    audio_dir.mkdir(exist_ok=True)
    total = float(plan["duration_s"])
    words_all, report = [], []

    if tts_cfg.get("engine") == "file":
        src = pdir / tts_cfg["voice"]
        vo = audio_dir / "voiceover.wav"
        _run(["ffmpeg", "-y", "-v", "error", "-i", str(src), "-ac", "1", "-ar", "48000", "-t", str(total), str(vo)])
        side = src.with_suffix(".words.json")
        if side.exists():
            words_all = json.loads(side.read_text())
        else:
            for beat in plan["beats"]:
                words_all += proportional_words(beat.get("line", ""), beat["start"], beat["duration"])
        (audio_dir / "words.json").write_text(json.dumps(words_all))
        return {"voiceover": str(vo), "words": len(words_all), "overruns": []}

    # 1) Synthesize every line first so the beats can be timed to the real speech.
    lines = []
    for i, beat in enumerate(plan["beats"]):
        if beat.get("line"):
            # `say` is an optional spoken form (numbers written out, brand pronunciation);
            # captions always show `line`, spread over the spoken audio.
            spoken = beat.get("say") or beat["line"]
            wav, words = synthesize_line(spoken, tts_cfg, audio_dir / "lines", f"{i:02d}_{beat['id']}")
            d = duration(wav)
            if beat.get("say"):
                lead = words[0][1] if words else 0.0
                words = proportional_words(beat["line"], lead, max(d - lead, 0.1))
            lines.append((wav, words, d))
        else:
            lines.append((None, [], 0.0))

    # 2) Re-time: each beat gets at least its speech + a short breath, the spare time
    #    is shared out in proportion to the original plan, and the total stays fixed.
    pad = 0.35
    need = [max(d + pad, 0.8) for _, _, d in lines]
    if sum(need) > total + 0.01:
        raise ValueError(f"the voiceover needs {sum(need):.1f}s but the video is {total:.1f}s: "
                         f"shorten lines, use a faster tts.rate (e.g. '+10%'), or raise duration_s")
    spare = total - sum(need)
    shares = [b["duration"] for b in plan["beats"]]
    t = 0.0
    for beat, nd, sh in zip(plan["beats"], need, shares):
        new = round(nd + spare * sh / sum(shares), 2)
        if abs(new - beat["duration"]) > 0.01:
            report.append(f"beat '{beat['id']}' retimed {beat['duration']}s -> {new}s to fit the voiceover")
        beat["start"], beat["duration"] = round(t, 2), new
        t += new
    plan["beats"][-1]["duration"] = round(total - plan["beats"][-1]["start"], 2)
    (pdir / "scripts" / "script.yaml").write_text(
        __import__("yaml").safe_dump(plan, sort_keys=False, allow_unicode=True))

    inputs, filters = [], []
    for i, (beat, (wav, words, d)) in enumerate(zip(plan["beats"], lines)):
        if wav is None:
            continue
        delay = int(beat["start"] * 1000)
        inputs += ["-i", str(wav)]
        filters.append(f"[{len(inputs)//2 - 1}]adelay={delay}|{delay}[a{i}]")
        words_all += [(w, round(s + beat["start"], 3), round(e + beat["start"], 3)) for w, s, e in words]
    labels = "".join(f[f.rindex('['):] for f in filters)
    graph = ";".join(filters) + f";{labels}amix=inputs={len(filters)}:normalize=0,apad,atrim=0:{total}[out]"
    vo = audio_dir / "voiceover.wav"
    _run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", graph, "-map", "[out]",
          "-ac", "1", "-ar", "48000", str(vo)])
    (audio_dir / "words.json").write_text(json.dumps(words_all))
    return {"voiceover": str(vo), "words": len(words_all), "overruns": report}
