"""Portfolio-added tests of archived aggregate evidence; models are not retrained."""
import csv
import json
import pathlib
import subprocess
import sys
import unittest
from tempfile import TemporaryDirectory

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "analysis"))
from audit_dataset import audit

class EvidenceTests(unittest.TestCase):
    def test_metrics_match_archive(self):
        result = subprocess.check_output([sys.executable, str(ROOT / "analysis/verify_metrics.py")])
        self.assertEqual(json.loads(result), json.loads((ROOT / "evidence/verified_metrics.json").read_text()))
    def test_class_totals(self):
        with (ROOT / "evidence/confusion_matrices.csv").open() as f:
            rows = list(csv.DictReader(f))
        for row in rows:
            tn, fp, fn, tp = (int(row[x]) for x in ("tn", "fp", "fn", "tp"))
            self.assertEqual((tn + fp, fn + tp), (8937, 1061))
    def test_synthetic_audit(self):
        with TemporaryDirectory() as tmp:
            p = pathlib.Path(tmp) / "synthetic.csv"
            p.write_text("Customer_id,Loan_defaulted\na,0\nb,1\nc,\nd,2\n", encoding="utf-8")
            out = audit(p)
            self.assertEqual([out[k] for k in ("total_rows", "known_labels", "missing_label", "invalid_label")], [4, 2, 1, 1])
            self.assertEqual(out["default_rate_pct"], 50)
    def test_separate_dashboard_denominator(self):
        dash = json.loads((ROOT / "evidence/dashboard_snapshot.json").read_text())
        raw = json.loads((ROOT / "evidence/raw_data_audit.json").read_text())
        self.assertEqual(raw["known_labels"] - dash["total_customers"], 68)
        self.assertNotEqual(raw["defaulted"], dash["defaulted_customers"])

if __name__ == "__main__":
    unittest.main()
