"""Load and validate a project brief (projects/<name>/brief.yaml).

The brief is the only place client facts live. Validation is strict on purpose:
nothing downstream may invent facts, so anything the script or captions say must
trace back to `verified_facts`, `offer` or `cta` here.
"""
from __future__ import annotations

import copy
from dataclasses import dataclass, field
from pathlib import Path

import yaml

from . import CONFIG_DIR, PROJECTS_DIR

REQUIRED = [
    "project_name", "brand_name", "product_name", "product_category",
    "target_country", "target_audience", "language", "accent",
    "product_images", "verified_facts", "cta", "creator", "video_style",
    "duration_s", "aspect_ratio", "disclosure", "budget_ceiling_gbp",
    "preferred_provider",
]
STYLES = {"review", "unboxing", "demo", "problem_solution", "lifestyle",
          "talking_head", "founder", "broll_only"}
IMAGE_EXT = {".jpg", ".jpeg", ".png", ".webp"}
PLACEHOLDER = "REPLACE_ME"


@dataclass
class Brief:
    path: Path
    data: dict
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def project_dir(self) -> Path:
        return self.path.parent

    def __getitem__(self, k):
        return self.data[k]

    def get(self, k, default=None):
        return self.data.get(k, default)

    @property
    def ok(self) -> bool:
        return not self.errors


def deep_merge(base: dict, over: dict) -> dict:
    out = copy.deepcopy(base)
    for k, v in (over or {}).items():
        out[k] = deep_merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def load_defaults() -> dict:
    return yaml.safe_load((CONFIG_DIR / "defaults.yaml").read_text())


def project_path(name_or_path: str) -> Path:
    p = Path(name_or_path)
    if p.is_dir():
        return p.resolve()
    return (PROJECTS_DIR / name_or_path).resolve()


def load(name_or_path: str) -> Brief:
    pdir = project_path(name_or_path)
    bpath = pdir / "brief.yaml"
    if not bpath.exists():
        raise FileNotFoundError(f"no brief at {bpath}")
    raw = yaml.safe_load(bpath.read_text()) or {}
    b = Brief(bpath, raw)
    b.data["settings"] = deep_merge(load_defaults(), raw.get("settings", {}))
    validate(b)
    return b


def _has_placeholder(v) -> bool:
    if isinstance(v, str):
        return PLACEHOLDER in v
    if isinstance(v, dict):
        return any(_has_placeholder(x) for x in v.values())
    if isinstance(v, list):
        return any(_has_placeholder(x) for x in v)
    return False


def validate(b: Brief) -> Brief:
    d = b.data
    for k in REQUIRED:
        if k not in d or d[k] in (None, "", []):
            b.errors.append(f"missing required field: {k}")
    for k, v in d.items():
        if k != "settings" and _has_placeholder(v):
            b.errors.append(f"field '{k}' still contains {PLACEHOLDER}")

    if d.get("video_style") and d["video_style"] not in STYLES:
        b.errors.append(f"video_style must be one of {sorted(STYLES)}")
    if d.get("aspect_ratio") not in (None, "9:16"):
        b.warnings.append("only 9:16 is templated today; other ratios need new caption/safe-zone templates")
    dur = d.get("duration_s")
    if dur is not None and not (5 <= int(dur) <= 60):
        b.errors.append("duration_s must be between 5 and 60")

    # Facts: every claim must be a short, sourced statement.
    for i, f in enumerate(d.get("verified_facts") or []):
        if not isinstance(f, dict) or not f.get("claim") or not f.get("source"):
            b.errors.append(f"verified_facts[{i}] needs 'claim' and 'source' (where the fact was verified)")

    # Images: must exist inside this project's folder (keeps clients isolated).
    for img in d.get("product_images") or []:
        p = (b.project_dir / img).resolve()
        if not p.exists():
            b.errors.append(f"product image not found: {img}")
        elif p.suffix.lower() not in IMAGE_EXT:
            b.errors.append(f"unsupported image type: {img}")
        elif b.project_dir not in p.parents:
            b.errors.append(f"image outside the project folder (client isolation): {img}")

    # Synthetic creators must be disclosed, and must not claim first-hand use.
    creator = d.get("creator") or {}
    disc = d.get("disclosure") or {}
    if creator.get("type") == "synthetic":
        if not disc.get("show_ai_label", False):
            b.errors.append("creator.type is synthetic, so disclosure.show_ai_label must be true")
        if creator.get("claims_personal_use"):
            b.errors.append("a synthetic creator cannot claim personal use of the product")
    if creator.get("type") == "real_person" and not creator.get("consent_on_file"):
        b.errors.append("real person likeness/voice requires creator.consent_on_file: true")

    if float(d.get("budget_ceiling_gbp", 0) or 0) > 0:
        b.warnings.append("budget ceiling > 0: paid providers still require explicit per-request approval")
    return b
