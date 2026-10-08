"""Geometry gate artifacts for the Tetris-52 paper v2 runner."""

from __future__ import annotations

from pathlib import Path
from typing import Any
from collections import Counter

from .contracts import ARTIFACT_MEASURED_EVIDENCE, PROTOCOL_PREFIX, artifact_header
from .run_state import read_json, write_json


def _load_optional(path: Path) -> dict[str, Any] | None:
    return read_json(path) if path.exists() else None


def _compact_region_failures(feedback: dict[str, Any] | None) -> list[dict[str, Any]]:
    if not isinstance(feedback, dict):
        return []
    invalid = feedback.get("invalid_variant_diagnostics", {})
    if not isinstance(invalid, dict):
        return []
    summary = invalid.get("region_placement_failure_summary", [])
    return summary if isinstance(summary, list) else []


def _derive_region_failures_from_compiled(compiled: dict[str, Any] | None) -> list[dict[str, Any]]:
    if not isinstance(compiled, dict):
        return []
    counts: Counter[str] = Counter()
    partials: dict[str, list[int]] = {}
    for variant in compiled.get("variants", []):
        if not isinstance(variant, dict) or variant.get("valid"):
            continue
        diagnostics = variant.get("validation_diagnostics", {})
        if not isinstance(diagnostics, dict):
            continue
        for item in diagnostics.get("placement_diagnostics", []):
            if not isinstance(item, dict):
                continue
            requested = int(item.get("requested_blocks") or 0)
            selected = int(item.get("selected_blocks") or 0)
            if requested <= 0 or selected >= requested:
                continue
            region = str(item.get("region") or "?")
            counts[region] += 1
            partials.setdefault(region, []).append(int(item.get("best_partial_count") or selected))
    summary = []
    for region, count in counts.most_common():
        values = partials.get(region, [])
        summary.append(
            {
                "region": region,
                "failed_variant_count": count,
                "best_partial_min": min(values) if values else None,
                "best_partial_max": max(values) if values else None,
                "source": "compiled_variants_fallback",
            }
        )
    return summary


def _contract_evaluation(feedback: dict[str, Any] | None) -> dict[str, Any]:
    if not isinstance(feedback, dict):
        return {}
    evaluation = feedback.get("learning_contract_evaluation", {})
    return evaluation if isinstance(evaluation, dict) else {}


def build_geometry_gate(
    *,
    round_dir: Path,
    min_valid_variants: int,
    allow_contract_fail_fem: bool = False,
) -> dict[str, Any]:
    """Build a runner-facing geometry gate from a backend source round.

    This function does not call the agent. It records the outcome of the
    bounded geometry repair attempts already performed by ``run_round`` and
    decides whether the FEM stage should start.
    """

    compiled = _load_optional(round_dir / "compiled_variants.json")
    feedback = _load_optional(round_dir / "geometry_mock_feedback.json")
    validation = _load_optional(round_dir / "validation_report.json")
    revision_history = _load_optional(round_dir / "geometry_revision_history.json")
    contract = _contract_evaluation(feedback)

    reasons: list[str] = []
    valid_count = 0
    variant_count = 0
    validity_rate = 0.0
    if not isinstance(compiled, dict):
        reasons.append("missing compiled_variants.json")
    else:
        family_metrics = compiled.get("family_metrics", {})
        if isinstance(family_metrics, dict):
            valid_count = int(family_metrics.get("valid_variant_count") or 0)
            variant_count = int(family_metrics.get("variant_count") or 0)
            validity_rate = float(family_metrics.get("validity_rate") or 0.0)
        if valid_count < min_valid_variants:
            reasons.append(f"valid variants {valid_count}/{min_valid_variants} below geometry gate")

    contract_verdict = str(contract.get("verdict") or "contract_pass")
    if contract_verdict == "contract_fail" and not allow_contract_fail_fem:
        reasons.append("learning contract failed and ALLOW_CONTRACT_FAIL_FEM is not enabled")

    recipe_errors = []
    if isinstance(validation, dict):
        recipe_errors = validation.get("recipe_errors", [])
        if recipe_errors:
            reasons.append("recipe validation errors remain")

    if not reasons:
        status = "ready_for_fem"
        should_run_fem = True
    elif any(str(reason).startswith("missing ") for reason in reasons) or recipe_errors:
        status = "invalid_geometry_artifacts"
        should_run_fem = False
    elif contract_verdict == "contract_fail" and not allow_contract_fail_fem:
        status = "contract_fail"
        should_run_fem = False
    else:
        status = "needs_geometry_repair"
        should_run_fem = False

    revision_records = []
    if isinstance(revision_history, dict):
        records = revision_history.get("records", [])
        revision_records = records if isinstance(records, list) else []

    region_failures = _compact_region_failures(feedback)
    if not region_failures:
        region_failures = _derive_region_failures_from_compiled(compiled)
    repair_guidance = [
        "Preserve the mechanism if it is still expressible; repair only geometry/subspace.",
        "Use region_placement_failure_summary to broaden failing regions, rebalance budgets, add flexible shapes, or separate competing regions.",
        "If constrained-first and recipe-order attempts fail in different regions, treat the recipe as over-constrained rather than as a single ordering bug.",
        "Do not send the family to FEM until the geometry gate is ready_for_fem.",
    ]
    if region_failures:
        first = region_failures[0]
        region = first.get("region")
        if region:
            repair_guidance.insert(1, f"Start repair with region `{region}`, the most frequent placement failure.")

    artifact = {
        **artifact_header(
            protocol=f"{PROTOCOL_PREFIX}_geometry_gate_v1",
            artifact_role=ARTIFACT_MEASURED_EVIDENCE,
            audience="runner",
            can_feed_agent=True,
        ),
        "round_dir": str(round_dir),
        "status": status,
        "should_run_fem": should_run_fem,
        "min_valid_variants": int(min_valid_variants),
        "valid_variant_count": valid_count,
        "variant_count": variant_count,
        "validity_rate": validity_rate,
        "contract_verdict": contract_verdict,
        "contract_reasons": contract.get("reasons", []),
        "reasons": reasons,
        "geometry_repair_loop": {
            "mechanism": "bounded_agent_geometry_revisions_inside_run_round",
            "attempt_count": 1 + len(revision_records),
            "revision_records": revision_records,
            "final_valid_variant_count": valid_count,
        },
        "region_placement_failure_summary": region_failures,
        "repair_guidance": repair_guidance,
        "source_files": {
            "compiled": str(round_dir / "compiled_variants.json"),
            "geometry_feedback": str(round_dir / "geometry_mock_feedback.json"),
            "validation_report": str(round_dir / "validation_report.json"),
            "revision_history": str(round_dir / "geometry_revision_history.json"),
        },
    }
    return artifact


def write_geometry_gate(
    path: Path,
    *,
    round_dir: Path,
    min_valid_variants: int,
    allow_contract_fail_fem: bool = False,
) -> dict[str, Any]:
    gate = build_geometry_gate(
        round_dir=round_dir,
        min_valid_variants=min_valid_variants,
        allow_contract_fail_fem=allow_contract_fail_fem,
    )
    write_json(path, gate)
    return gate
