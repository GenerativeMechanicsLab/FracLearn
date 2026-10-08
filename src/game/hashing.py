from __future__ import annotations

import hashlib
import json
from typing import Any


def canonical_design_payload(design: dict[str, Any]) -> dict[str, Any]:
    """Return the design content used for hashing.

    The hash intentionally excludes design_id so renamed copies of the same
    material layout can hit the same cache entry.
    """
    return {
        "grid_nx": design["grid_nx"],
        "grid_ny": design["grid_ny"],
        "phase_fraction_target": float(design["phase_fraction_target"]),
        "cells": design["cells"],
    }


def design_hash(design: dict[str, Any]) -> str:
    payload = json.dumps(canonical_design_payload(design), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()

