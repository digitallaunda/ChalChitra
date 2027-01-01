"""Generation providers. Each provider turns one beat of the shot plan into a clip.

Every provider declares how it is paid for and must answer `preflight()` before
it is allowed to run. Anything whose cost cannot be established is refused.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass
class Preflight:
    available: bool
    cost_gbp: float | None          # None = unknown -> refused when stop_if_cost_unknown
    needs_auth: bool
    uploads_assets_to: str | None   # third party that would receive project files
    notes: str = ""


class Provider:
    name = "base"
    kinds = set()                    # beat shot kinds this provider can make

    def __init__(self, cfg: dict):
        self.cfg = cfg

    def preflight(self) -> Preflight:
        raise NotImplementedError

    def generate(self, beat: dict, project_dir: Path, out: Path) -> Path:
        raise NotImplementedError


def registry():
    from .local_broll import LocalBroll
    from .endcard import Endcard
    from .manual_import import ManualImport
    from .hf_space import HFSpace
    return {p.name: p for p in (LocalBroll, Endcard, ManualImport, HFSpace)}
