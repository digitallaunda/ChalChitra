"""Script + shot list.

`draft` writes projects/<p>/scripts/script.yaml: a shot plan whose structure depends
on the video style. Lines are filled from the brief's verified facts and CTA only.
Claude (the creative director) then rewrites the lines by hand in the session;
`check` makes sure every rewritten line still traces back to the brief.
"""
from __future__ import annotations

import re

import yaml

from .brief import Brief

# Beat structures per style. Each beat: (id, share of total duration, shot kind).
# Shot kinds: creator = presenter on camera, product = product close-up / b-roll,
# lifestyle = product in context, endcard = logo + CTA.
STRUCTURES = {
    "review":           [("hook", .15, "creator"), ("problem", .15, "creator"), ("intro", .15, "product"),
                         ("demo", .25, "lifestyle"), ("benefits", .15, "creator"), ("cta", .15, "endcard")],
    "unboxing":         [("hook", .15, "product"), ("open", .25, "lifestyle"), ("reveal", .2, "product"),
                         ("benefits", .25, "creator"), ("cta", .15, "endcard")],
    "demo":             [("hook", .15, "product"), ("demo", .45, "lifestyle"), ("benefits", .25, "product"),
                         ("cta", .15, "endcard")],
    "problem_solution": [("problem", .25, "creator"), ("solution", .2, "product"), ("demo", .25, "lifestyle"),
                         ("benefits", .15, "product"), ("cta", .15, "endcard")],
    "lifestyle":        [("scene", .35, "lifestyle"), ("product", .25, "product"), ("benefits", .25, "lifestyle"),
                         ("cta", .15, "endcard")],
    "talking_head":     [("hook", .2, "creator"), ("explain", .45, "creator"), ("product", .2, "product"),
                         ("cta", .15, "endcard")],
    "founder":          [("hook", .2, "creator"), ("why", .3, "creator"), ("product", .3, "product"),
                         ("cta", .2, "endcard")],
    "broll_only":       [("hook", .3, "product"), ("detail", .4, "lifestyle"), ("cta", .3, "endcard")],
}


def draft(b: Brief) -> dict:
    total = float(b["duration_s"])
    facts = [f["claim"] for f in b["verified_facts"]]
    beats, t = [], 0.0
    images = list(b["product_images"])
    for i, (bid, share, kind) in enumerate(STRUCTURES[b["video_style"]]):
        dur = round(total * share, 2)
        if bid == "cta":
            line, uses = b["cta"], ["cta"]
        else:
            fi = i % len(facts)
            line, uses = facts[fi], [fi]
        beats.append({
            "id": bid, "start": round(t, 2), "duration": dur, "shot": kind,
            "line": line, "uses_facts": uses,
            "visual": {"image": images[i % len(images)] if kind != "creator" else None,
                       "prompt": "" if kind != "creator" else b["creator"]["description"]},
        })
        t += dur
    plan = {"project": b["project_name"], "style": b["video_style"], "duration_s": total, "beats": beats}
    out = b.project_dir / "scripts" / "script.yaml"
    out.parent.mkdir(exist_ok=True)
    if out.exists():
        out = out.with_name("script.draft.yaml")      # never overwrite a hand-edited script
    out.write_text(yaml.safe_dump(plan, sort_keys=False, allow_unicode=True))
    return {"path": str(out), **plan}


NUMERIC = re.compile(r"[£$€]\s?\d+(?:[.,]\d+)*|\d+(?:[.,]\d+)*\s?%|\b\d+(?:[.,]\d+)*\b")


def check(b: Brief, plan: dict) -> list[str]:
    """Every number/price in a line must appear in the facts, CTA or offer it cites."""
    problems = []
    facts = b["verified_facts"]
    for beat in plan["beats"]:
        uses = beat.get("uses_facts") or []
        sources = []
        for u in uses:
            if u == "cta":
                sources.append(b["cta"])
            elif u == "offer":
                sources.append(b.get("offer") or "")
            elif isinstance(u, int) and 0 <= u < len(facts):
                sources.append(facts[u]["claim"])
            else:
                problems.append(f"beat '{beat['id']}': unknown fact reference {u!r}")
        if not uses and beat.get("line"):
            problems.append(f"beat '{beat['id']}': line has no uses_facts; cite a fact, 'cta' or 'offer'")
        src_text = " ".join(sources)
        for num in NUMERIC.findall(beat.get("line", "")):
            if num.strip() not in src_text:
                problems.append(f"beat '{beat['id']}': '{num.strip()}' is not in the cited facts")
        if b["creator"].get("type") == "synthetic" and re.search(
                r"\b(I|I've|I have|my)\b.*\b(use|used|tried|bought|love|own)\b", beat.get("line", ""), re.I):
            problems.append(f"beat '{beat['id']}': synthetic presenter must not claim personal use")
    return problems


def load_plan(b: Brief) -> dict:
    p = b.project_dir / "scripts" / "script.yaml"
    if not p.exists():
        raise FileNotFoundError("no scripts/script.yaml; run `ugc plan <project>` first")
    return yaml.safe_load(p.read_text())
