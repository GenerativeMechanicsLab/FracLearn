"""Build condition-separated mechanism campaign cards and global memory."""

from __future__ import annotations

import argparse
import json
import re
import statistics
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .run_round import _experiment_root


KNOWLEDGE_CONDITION_DIRS = {
    "none": "no_knowledge",
    "no_knowledge": "no_knowledge",
    "random_cluster_v1": "random_cluster_v1",
}


def _read_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def normalize_knowledge_condition(value: str) -> str:
    key = (value or "none").strip()
    if key not in KNOWLEDGE_CONDITION_DIRS:
        raise ValueError(f"unknown knowledge condition: {value}")
    return KNOWLEDGE_CONDITION_DIRS[key]


def _slug(text: str) -> str:
    slug = re.sub(r"[^A-Za-z0-9_.-]+", "_", text.strip()).strip("_")
    return slug or "mechanism"


def _score(row: dict[str, Any]) -> float | None:
    value = row.get("score")
    return float(value) if isinstance(value, int | float) else None


def _scores(rows: list[dict[str, Any]]) -> list[float]:
    return [float(row["score"]) for row in rows if isinstance(row.get("score"), int | float)]


def _compact_case(row: dict[str, Any]) -> dict[str, Any]:
    terms = row.get("score_terms", {}) if isinstance(row.get("score_terms"), dict) else {}
    metrics = row.get("metrics", {}) if isinstance(row.get("metrics"), dict) else {}
    return {
        "variant_id": row.get("variant_id") or row.get("design_id"),
        "design_id": row.get("design_id") or row.get("variant_id"),
        "source_run_id": row.get("source_run_id"),
        "source_feedback_file": row.get("source_feedback_file"),
        "score": row.get("score"),
        "status": row.get("status"),
        "failure_mode": row.get("failure_mode"),
        "score_terms": {
            key: terms.get(key)
            for key in (
                "crack_surface_creation",
                "total_crack_surface",
                "work_to_target_extension",
                "energy_balance_effective_75nm",
                "stable_crack_growth",
                "residual_load_capacity",
                "instability_penalty",
                "edge_artifact_score",
                "off_path_penalty",
                "daughter_crack_score",
                "phase2_cluster_count",
            )
            if key in terms
        },
        "metrics": {
            key: metrics.get(key)
            for key in ("largest_snap_nm", "final_to_peak_force_ratio", "deleted_element_count")
            if key in metrics
        },
    }


def _selected_from_feedback_files(memory: dict[str, Any]) -> list[dict[str, Any]]:
    provenance = memory.get("provenance") if isinstance(memory.get("provenance"), dict) else {}
    raw_paths = provenance.get("raw_feedback_files") if isinstance(provenance.get("raw_feedback_files"), list) else []
    selected: list[dict[str, Any]] = []
    for feedback_index, raw in enumerate(raw_paths):
        path = Path(str(raw)).expanduser()
        if not path.exists():
            continue
        feedback = _read_json(path)
        designs = feedback.get("selected_designs", []) if isinstance(feedback, dict) else []
        if not isinstance(designs, list):
            continue
        for row in designs:
            if not isinstance(row, dict):
                continue
            enriched = dict(row)
            enriched.setdefault("source_feedback_file", str(path))
            enriched.setdefault("source_feedback_index", feedback_index)
            selected.append(enriched)
    return selected


def _selected_from_memory(memory: dict[str, Any]) -> list[dict[str, Any]]:
    observations = memory.get("observations") if isinstance(memory.get("observations"), dict) else {}
    rows = observations.get("selected_designs") if isinstance(observations.get("selected_designs"), list) else []
    return [row for row in rows if isinstance(row, dict)]


def _latest_reflection(memory: dict[str, Any]) -> dict[str, Any]:
    reflections = memory.get("agent_reflections") if isinstance(memory.get("agent_reflections"), list) else []
    valid = [row for row in reflections if isinstance(row, dict)]
    return _reflection_payload(valid[-1]) if valid else {}


def _reflection_payload(record: dict[str, Any]) -> dict[str, Any]:
    """Return the usable reflection payload from either wrapped or flat records."""
    nested = record.get("reflection")
    if isinstance(nested, dict):
        merged = dict(nested)
        for key in ("source_run_id", "source_reflection_index", "source_reflection_file"):
            if key in record and key not in merged:
                merged[key] = record[key]
        return merged
    return record


def _rounds(memory: dict[str, Any]) -> list[dict[str, Any]]:
    observations = memory.get("observations") if isinstance(memory.get("observations"), dict) else {}
    rounds = observations.get("rounds") if isinstance(observations.get("rounds"), list) else []
    return [row for row in rounds if isinstance(row, dict)]


def build_campaign_card(
    *,
    campaign_id: str,
    knowledge_condition: str,
    campaign_memory: dict[str, Any],
    mechanism_id: str | None = None,
    max_representatives: int = 5,
) -> dict[str, Any]:
    if campaign_memory.get("protocol") != "tetris52_campaign_memory_v2":
        raise ValueError("campaign_memory must use protocol tetris52_campaign_memory_v2")
    condition = normalize_knowledge_condition(knowledge_condition)
    rounds = _rounds(campaign_memory)
    first_round = rounds[0] if rounds else {}
    latest_round = rounds[-1] if rounds else {}
    family_name = latest_round.get("family_name") or first_round.get("family_name") or campaign_id
    mechanism_id = mechanism_id or _slug(str(family_name))

    # Campaign memory carries the compact cross-cycle ranking. Raw feedback paths
    # may point only to the latest cycle, so prefer memory rows for campaign cards.
    selected = _selected_from_memory(campaign_memory) or _selected_from_feedback_files(campaign_memory)
    scored = [row for row in selected if _score(row) is not None]
    scored_sorted = sorted(scored, key=lambda row: float(row["score"]), reverse=True)
    scores = _scores(scored)
    reflection = _latest_reflection(campaign_memory)
    support_status = str(reflection.get("hypothesis_status") or "unclear")
    positive_lessons = [str(item) for item in reflection.get("next_round_updates", []) if isinstance(item, str)]
    negative_lessons = [str(item) for item in reflection.get("avoid_next_round", []) if isinstance(item, str)]
    representative_rows = scored_sorted[:max_representatives]
    if len(representative_rows) < max_representatives:
        for row in selected:
            if row in representative_rows:
                continue
            representative_rows.append(row)
            if len(representative_rows) >= max_representatives:
                break
    representatives = [_compact_case(row) for row in representative_rows]
    champion_candidate = _compact_case(scored_sorted[0]) if scored_sorted else None
    provenance = campaign_memory.get("provenance") if isinstance(campaign_memory.get("provenance"), dict) else {}

    best_score = max(scores) if scores else None
    mean_score = statistics.mean(scores) if scores else None
    worst_score = min(scores) if scores else None
    best_design_id = None
    if champion_candidate:
        best_design_id = champion_candidate.get("design_id") or champion_candidate.get("variant_id")

    return {
        "protocol": "tetris52_mechanism_campaign_card_v1",
        "knowledge_condition": condition,
        "mechanism_id": mechanism_id,
        "campaign_id": campaign_id,
        "family_name": family_name,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "hypothesis": latest_round.get("mechanistic_hypothesis") or first_round.get("mechanistic_hypothesis"),
        "falsification_rule": None,
        "subspace_cycles": len(rounds),
        "support_status": support_status,
        "score_summary": {
            "evaluated_count": len(scored),
            "best_score": best_score,
            "mean_score": mean_score,
            "worst_score": worst_score,
        },
        # Compatibility aliases for lightweight monitors and summaries.
        "best_score": best_score,
        "mean_score": mean_score,
        "worst_score": worst_score,
        "best_design_id": best_design_id,
        "global_champion_candidate": champion_candidate,
        "positive_lessons": positive_lessons,
        "negative_lessons": negative_lessons,
        "representative_designs": representatives,
        "representative_design_ids": [
            row.get("variant_id") or row.get("design_id")
            for row in representatives
            if row.get("variant_id") or row.get("design_id")
        ],
        "rounds": rounds,
        "raw_evidence_paths": {
            "feedback_files": provenance.get("raw_feedback_files", []),
            "reflection_files": provenance.get("raw_reflection_files", []),
            "source_files": provenance.get("source_files", []),
        },
    }


def update_global_memory(existing: dict[str, Any] | None, card: dict[str, Any]) -> dict[str, Any]:
    condition = normalize_knowledge_condition(str(card.get("knowledge_condition", "none")))
    if existing:
        if existing.get("protocol") != "tetris52_global_mechanism_memory_v1":
            raise ValueError("global memory protocol mismatch")
        existing_condition = normalize_knowledge_condition(str(existing.get("knowledge_condition", "none")))
        if existing_condition != condition:
            raise ValueError(f"knowledge condition mismatch: existing={existing_condition}, card={condition}")
        cards = [row for row in existing.get("campaign_cards", []) if isinstance(row, dict)]
    else:
        cards = []

    cards = [row for row in cards if row.get("campaign_id") != card.get("campaign_id")]
    cards.append(card)
    champions = [
        row.get("global_champion_candidate")
        for row in cards
        if isinstance(row.get("global_champion_candidate"), dict)
    ]
    champions = [row for row in champions if isinstance(row.get("score"), int | float)]
    champions = sorted(champions, key=lambda row: float(row["score"]), reverse=True)
    ranked_cards = sorted(
        cards,
        key=lambda row: float(row.get("score_summary", {}).get("best_score") or -1.0),
        reverse=True,
    )
    negative_findings: list[dict[str, Any]] = []
    for row in cards:
        for lesson in row.get("negative_lessons", []):
            if isinstance(lesson, str):
                negative_findings.append(
                    {
                        "campaign_id": row.get("campaign_id"),
                        "mechanism_id": row.get("mechanism_id"),
                        "lesson": lesson,
                    }
                )
    source_paths: list[str] = []
    for row in cards:
        raw = row.get("raw_evidence_paths") if isinstance(row.get("raw_evidence_paths"), dict) else {}
        for key in ("feedback_files", "reflection_files", "source_files"):
            for path in raw.get(key, []) if isinstance(raw.get(key), list) else []:
                source_paths.append(str(path))

    return {
        "protocol": "tetris52_global_mechanism_memory_v1",
        "knowledge_condition": condition,
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "agent_use_instruction": (
            "Use only this condition's campaign cards as cross-campaign evidence. "
            "Do not mix no-preknowledge and preknowledge memories during the main comparison. "
            "At a new campaign boundary, propose a new clear mechanism; inside a campaign, revise geometry only."
        ),
        "campaign_cards": cards,
        "global_champions": champions[:10],
        "mechanism_rankings": [
            {
                "campaign_id": row.get("campaign_id"),
                "mechanism_id": row.get("mechanism_id"),
                "family_name": row.get("family_name"),
                "support_status": row.get("support_status"),
                "best_score": row.get("score_summary", {}).get("best_score"),
                "mean_score": row.get("score_summary", {}).get("mean_score"),
                "evaluated_count": row.get("score_summary", {}).get("evaluated_count"),
            }
            for row in ranked_cards
        ],
        "negative_findings": negative_findings,
        "provenance": {
            "source_paths": sorted(set(source_paths)),
            "card_count": len(cards),
        },
    }


def render_campaign_card_markdown(card: dict[str, Any]) -> str:
    summary = card.get("score_summary", {}) if isinstance(card.get("score_summary"), dict) else {}
    champion = card.get("global_champion_candidate") if isinstance(card.get("global_champion_candidate"), dict) else {}
    lines = [
        f"# Mechanism Campaign Card: `{card.get('campaign_id')}`",
        "",
        f"- knowledge condition: `{card.get('knowledge_condition')}`",
        f"- mechanism id: `{card.get('mechanism_id')}`",
        f"- family name: `{card.get('family_name')}`",
        f"- support status: `{card.get('support_status')}`",
        f"- evaluated designs: `{summary.get('evaluated_count')}`",
        f"- best / mean / worst score: `{summary.get('best_score')}` / `{summary.get('mean_score')}` / `{summary.get('worst_score')}`",
        f"- champion candidate: `{champion.get('variant_id') or champion.get('design_id')}` score `{champion.get('score')}`",
        "",
        "## Hypothesis",
        "",
        str(card.get("hypothesis") or "n/a"),
        "",
        "## Positive Lessons",
        "",
    ]
    lines.extend(f"- {item}" for item in card.get("positive_lessons", []) or ["n/a"])
    lines.extend(["", "## Negative Lessons", ""])
    lines.extend(f"- {item}" for item in card.get("negative_lessons", []) or ["n/a"])
    lines.extend(["", "## Representative Designs", "", "| design | score | status |", "|---|---:|---|"])
    for row in card.get("representative_designs", []):
        lines.append(f"| `{row.get('variant_id') or row.get('design_id')}` | {row.get('score')} | `{row.get('status')}` |")
    lines.append("")
    return "\n".join(lines)


def default_memory_root(condition: str) -> Path:
    return _experiment_root() / "tetris52_mechanism_memory" / normalize_knowledge_condition(condition)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--campaign-id", required=True)
    parser.add_argument("--knowledge-condition", required=True, choices=sorted(KNOWLEDGE_CONDITION_DIRS))
    parser.add_argument("--campaign-memory", required=True)
    parser.add_argument("--mechanism-id", default=None)
    parser.add_argument("--memory-root", default=None)
    parser.add_argument("--card-json", default=None)
    parser.add_argument("--card-md", default=None)
    parser.add_argument("--global-memory", default=None)
    parser.add_argument("--max-representatives", type=int, default=5)
    args = parser.parse_args(argv)

    condition = normalize_knowledge_condition(args.knowledge_condition)
    memory_root = Path(args.memory_root).expanduser().resolve() if args.memory_root else default_memory_root(condition)
    card_json = Path(args.card_json).expanduser().resolve() if args.card_json else memory_root / "cards" / f"{args.campaign_id}.json"
    card_md = Path(args.card_md).expanduser().resolve() if args.card_md else memory_root / "cards" / f"{args.campaign_id}.md"
    global_memory_path = (
        Path(args.global_memory).expanduser().resolve()
        if args.global_memory
        else memory_root / "global_mechanism_memory.json"
    )

    campaign_memory = _read_json(Path(args.campaign_memory).expanduser().resolve())
    card = build_campaign_card(
        campaign_id=args.campaign_id,
        knowledge_condition=condition,
        campaign_memory=campaign_memory,
        mechanism_id=args.mechanism_id,
        max_representatives=args.max_representatives,
    )
    existing = _read_json(global_memory_path) if global_memory_path.exists() else None
    global_memory = update_global_memory(existing, card)
    _write_json(card_json, card)
    _write_text(card_md, render_campaign_card_markdown(card))
    _write_json(global_memory_path, global_memory)
    print(f"wrote mechanism campaign card: {card_json}")
    print(f"wrote mechanism campaign card markdown: {card_md}")
    print(f"wrote global mechanism memory: {global_memory_path}")
    print(f"knowledge_condition={condition}")
    print(f"campaign_card_count={len(global_memory['campaign_cards'])}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
