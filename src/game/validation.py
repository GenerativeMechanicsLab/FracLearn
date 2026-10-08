from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ValidationResult:
    valid: bool
    errors: list[str]


def validate_design(
    design: dict[str, Any],
    *,
    grid_nx: int = 20,
    grid_ny: int = 9,
    phase_fraction_target: float = 0.30,
    phase2_count: int = 54,
) -> ValidationResult:
    errors: list[str] = []
    allowed_keys = {"design_id", "grid_nx", "grid_ny", "phase_fraction_target", "cells"}
    extra = sorted(set(design) - allowed_keys)
    if extra:
        errors.append(f"unexpected keys: {extra}")
    for key in sorted(allowed_keys):
        if key not in design:
            errors.append(f"missing required key: {key}")
    if errors:
        return ValidationResult(False, errors)

    if not isinstance(design["design_id"], str) or not design["design_id"].strip():
        errors.append("design_id must be a nonempty string")
    if design["grid_nx"] != grid_nx:
        errors.append(f"grid_nx must be {grid_nx}, got {design['grid_nx']!r}")
    if design["grid_ny"] != grid_ny:
        errors.append(f"grid_ny must be {grid_ny}, got {design['grid_ny']!r}")
    if abs(float(design["phase_fraction_target"]) - phase_fraction_target) > 1.0e-12:
        errors.append(
            f"phase_fraction_target must be {phase_fraction_target}, got {design['phase_fraction_target']!r}"
        )

    cells = design["cells"]
    if not isinstance(cells, list) or len(cells) != grid_ny:
        errors.append(f"cells must have {grid_ny} rows")
        return ValidationResult(False, errors)

    count2 = 0
    for iy, row in enumerate(cells):
        if not isinstance(row, list) or len(row) != grid_nx:
            errors.append(f"cells[{iy}] must have {grid_nx} columns")
            continue
        for ix, value in enumerate(row):
            if value not in (1, 2):
                errors.append(f"cells[{iy}][{ix}] must be phase 1 or 2, got {value!r}")
            if value == 2:
                count2 += 1
    if count2 != phase2_count:
        errors.append(f"phase 2 count must be exactly {phase2_count}, got {count2}")
    return ValidationResult(not errors, errors)

