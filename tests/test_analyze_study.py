import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "analyze_study.py"


class AnalyzeStudyTest(unittest.TestCase):
    def test_no_rows_returns_empty_summary(self):
        with tempfile.TemporaryDirectory() as temp:
            temp_path = Path(temp)
            scores = temp_path / "scores.csv"
            scores.write_text(
                "packet_id,environment,recovery_quality,fcs,sce,cfm\n",
                encoding="utf-8",
            )
            summary = temp_path / "summary.json"
            charts = temp_path / "charts"

            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(scores), str(summary), str(charts)],
                check=False,
                capture_output=True,
                text=True,
            )

            self.assertEqual(result.returncode, 0)
            self.assertEqual(json.loads(summary.read_text()), {})
            self.assertEqual(len(list(charts.glob("*.svg"))), 3)

    def test_rows_produce_summary_and_three_charts(self):
        with tempfile.TemporaryDirectory() as temp:
            temp_path = Path(temp)
            scores = temp_path / "scores.csv"
            with scores.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(
                    handle,
                    fieldnames=[
                        "packet_id", "environment", "recovery_quality", "fcs",
                        "sce", "cfm",
                    ],
                )
                writer.writeheader()
                writer.writerow({
                    "packet_id": "P-001",
                    "environment": "A",
                    "recovery_quality": "4",
                    "fcs": "3",
                    "sce": "2",
                    "cfm": "4",
                })
                writer.writerow({
                    "packet_id": "P-002",
                    "environment": "A",
                    "recovery_quality": "5",
                    "fcs": "4",
                    "sce": "2",
                    "cfm": "5",
                })

            summary = temp_path / "summary.json"
            charts = temp_path / "charts"
            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(scores), str(summary), str(charts)],
                check=False,
                capture_output=True,
                text=True,
            )

            self.assertEqual(result.returncode, 0)
            data = json.loads(summary.read_text())
            self.assertEqual(data["A"]["recovery_quality"]["n"], 2)
            self.assertEqual(data["A"]["recovery_quality"]["mean"], 4.5)
            self.assertEqual(len(list(charts.glob("*.svg"))), 3)


if __name__ == "__main__":
    unittest.main()
