from __future__ import annotations

import csv
import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class ReleaseRecordTests(unittest.TestCase):
    def test_no_packaged_build_artifacts(self) -> None:
        self.assertFalse((ROOT / ".fraclearn_generated_build.json").exists())
        manifest = json.loads(
            (ROOT / "manifests" / "release_files.json").read_text(encoding="utf-8")
        )
        destinations = [record["destination"] for record in manifest["files"]]
        self.assertFalse(any("__pycache__" in destination for destination in destinations))
        self.assertFalse(any(destination.endswith((".pyc", ".pyo")) for destination in destinations))

    def test_release_identity(self) -> None:
        license_text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("© 2026 Generative Mechanics Lab", license_text)
        self.assertNotIn("© 2026 Carnegie Mellon University", license_text)

        citation_text = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertIn("title: FracLearn", citation_text)
        self.assertIn("family-names: Ni", citation_text)
        self.assertIn("https://orcid.org/0000-0003-2537-591X", citation_text)
        self.assertNotIn("preferred-citation:", citation_text)

    def test_campaign_directories(self) -> None:
        expected = {
            "stage_I": {f"c{i:03d}" for i in range(6)},
            "stage_II": {"p2_c006", "p2_c008", "p2_c009", "p2_c014", "p2_c015"},
            "controls": {"p2_control_no_prior_001"},
        }
        base = ROOT / "records" / "campaigns"
        for section, campaigns in expected.items():
            actual = {path.name for path in (base / section).iterdir() if path.is_dir()}
            self.assertEqual(actual, campaigns)

    def test_score_anchors(self) -> None:
        expected = {
            ("p2_c006", "s005"): 0.6001852311850173,
            ("p2_c008", "s000"): 0.604642123268463,
            ("p2_c009", "s006"): 0.5805530429395742,
            ("p2_c015", "s007"): 0.6566019367837501,
        }
        rows = {}
        for filename in ("phase1_learning_curves.csv", "phase2_learning_curves.csv"):
            path = ROOT / "records" / "tables" / filename
            with path.open("r", encoding="utf-8", newline="") as handle:
                for row in csv.DictReader(handle):
                    rows[(row["campaign"], row["cycle"])] = float(row["score"])
        for key, score in expected.items():
            self.assertAlmostEqual(rows[key], score, places=12)

    def test_no_embedded_secret_or_private_path(self) -> None:
        patterns = (
            re.compile(r"/(?:trace|home)/"),
            re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
        )
        suffixes = {".csv", ".ipynb", ".json", ".md", ".py", ".toml", ".txt"}
        for path in ROOT.rglob("*"):
            if not path.is_file() or path.suffix.lower() not in suffixes:
                continue
            text = path.read_text(encoding="utf-8")
            for pattern in patterns:
                self.assertIsNone(pattern.search(text), str(path.relative_to(ROOT)))

    def test_movie_records(self) -> None:
        path = ROOT / "assets" / "supplementary_movies.json"
        manifest = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual([movie["movie_id"] for movie in manifest["movies"]], ["S1", "S2"])


if __name__ == "__main__":
    unittest.main()
