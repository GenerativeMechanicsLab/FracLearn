"""Select the next FEM batch inside an existing Tetris-52 subspace."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from .run_round import _experiment_root
from .subspace_optimizer import evaluated_records_from_feedbacks, select_subspace_batch, subspace_search_status


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _parse_feedback_paths(text: str) -> list[Path]:
    if not text or text == "none":
        return []
    return [Path(token).expanduser().resolve() for token in text.split(",") if token.strip()]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True, help="Source Tetris agent run id.")
    parser.add_argument("--round-index", type=int, default=0, help="Source Tetris agent round index.")
    parser.add_argument("--batch-index", type=int, default=0)
    parser.add_argument("--batch-size", type=int, default=5)
    parser.add_argument("--max-batches", type=int, default=3)
    parser.add_argument("--max-evals", type=int)
    parser.add_argument("--min-improvement", type=float, default=0.01)
    parser.add_argument("--patience", type=int, default=2)
    parser.add_argument(
        "--previous-fem-feedback",
        default="none",
        help="Comma-separated tetris_fem_feedback.json files already evaluated inside this subspace.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Optional output JSON path. Defaults to round_XXX/selected_subspace_batch_YYY.json.",
    )
    parser.add_argument(
        "--write-default-selected",
        action="store_true",
        help="Also write round_XXX/selected_variants.json for run_selected_fem default behavior.",
    )
    args = parser.parse_args(argv)

    round_dir = _experiment_root() / args.run_id / f"round_{args.round_index:03d}"
    compiled_path = round_dir / "compiled_variants.json"
    if not compiled_path.exists():
        raise SystemExit(f"compiled variants not found: {compiled_path}")
    feedbacks = []
    for path in _parse_feedback_paths(args.previous_fem_feedback):
        if not path.exists():
            raise SystemExit(f"previous FEM feedback not found: {path}")
        feedbacks.append(_load_json(path))
    expanded = _load_json(compiled_path)
    status = subspace_search_status(
        expanded,
        feedbacks=feedbacks,
        batch_size=args.batch_size,
        max_batches=args.max_batches,
        max_evals=args.max_evals,
        min_improvement=args.min_improvement,
        patience=args.patience,
    )
    if status["should_continue"]:
        selection = select_subspace_batch(
            expanded,
            batch_size=args.batch_size,
            batch_index=args.batch_index,
            evaluated_records=evaluated_records_from_feedbacks(feedbacks),
        )
    else:
        selection = {
            "protocol": "tetris_finite_subspace_batch_optimizer_v1",
            "batch_index": args.batch_index,
            "batch_size": args.batch_size,
            "selected_variant_ids": [],
            "selected_variant_indices": [],
            "selection_records": [],
            "evaluated_variant_ids": status["evaluated_variant_ids"],
            "valid_variant_count": status["valid_variant_count"],
            "remaining_valid_count_before_selection": status["remaining_valid_count"],
            "remaining_valid_count_after_selection": status["remaining_valid_count"],
            "optimizer_note": "Subspace search stopped before selecting another batch.",
        }
    selection["search_status"] = status
    output = args.output or round_dir / f"selected_subspace_batch_{args.batch_index:03d}.json"
    _write_json(output, selection)
    if args.write_default_selected:
        selected_by_id = {
            str(variant["variant_id"]): variant
            for variant in expanded.get("variants", [])
        }
        selected_variants = [selected_by_id[variant_id] for variant_id in selection["selected_variant_ids"] if variant_id in selected_by_id]
        _write_json(
            round_dir / "selected_variants.json",
            {
                "selected_variant_ids": selection["selected_variant_ids"],
                "selected_variant_indices": selection["selected_variant_indices"],
                "selected_variants": selected_variants,
                "selection_metadata": selection,
            },
        )
    print(f"wrote {output}")
    print("should_continue=" + str(status["should_continue"]).lower())
    if status["stop_reasons"]:
        print("stop_reasons=" + ",".join(status["stop_reasons"]))
    print("selected_variant_indices=" + ",".join(str(item) for item in selection["selected_variant_indices"]))
    print("selected_variant_ids=" + ",".join(selection["selected_variant_ids"]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
