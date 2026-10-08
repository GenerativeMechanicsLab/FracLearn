from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .hashing import design_hash
from .io import load_json


@dataclass
class BenchmarkCache:
    path: Path
    raw: dict[str, Any]
    by_case_id: dict[str, dict[str, Any]]
    by_design_id: dict[str, dict[str, Any]]
    by_hash: dict[str, dict[str, Any]]

    @classmethod
    def load(cls, path: Path) -> "BenchmarkCache":
        raw = load_json(path)
        entries = raw.get("entries", [])
        by_case_id: dict[str, dict[str, Any]] = {}
        by_design_id: dict[str, dict[str, Any]] = {}
        by_hash: dict[str, dict[str, Any]] = {}
        for entry in entries:
            by_case_id[entry["case_id"]] = entry
            for alias in entry.get("aliases", []):
                by_design_id[alias] = entry
            by_design_id[entry["design"]["design_id"]] = entry
            by_hash[entry["design_hash"]] = entry
        return cls(path=path, raw=raw, by_case_id=by_case_id, by_design_id=by_design_id, by_hash=by_hash)

    def lookup(self, design: dict[str, Any]) -> dict[str, Any] | None:
        design_id = design.get("design_id")
        if isinstance(design_id, str):
            hit = self.by_design_id.get(design_id)
            if hit is not None:
                return hit
        return self.by_hash.get(design_hash(design))

