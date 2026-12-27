import json
import sys
import unittest
from datetime import date
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import generate_policy_category_history as history
sys.path.pop(0)


class PinHistoryTests(unittest.TestCase):
    def test_pinned_quarters_and_untracked_family(self):
        periods = history.quarter_sequence("2026-27Q2", date(2026, 9, 30))
        def fixture(ref, path):
            self.assertEqual(path, history.PIN_MANIFEST)
            sources = [
                {"short_name": key, "notice_count": 1, "notices": [{}]}
                for key in history.PIN_COLORS if key != "PMPN"
            ]
            return json.dumps({"generated_at_utc": "2026-07-08T00:00:00Z", "sources": sources})

        with patch.object(history, "read_at", side_effect=fixture) as read:
            data = history.pin_history(periods, current=False)
        self.assertEqual([call.args[0] for call in read.call_args_list], list(history.PIN_REFS.values()))
        self.assertEqual([r["snapshot_date"] for r in data["snapshots"]], ["2026-06-30", "2026-09-30"])
        self.assertNotIn("PMPN", data["category_order"])
        self.assertEqual([r["total"] for r in data["snapshots"]], [6, 6])
        svg = history.render_svg(data, pins=True)
        ElementTree.fromstring(svg)
        self.assertIn("Number of notices", svg)
        self.assertNotIn("2025-26Q4", svg)

    def test_history_continues_across_fiscal_years(self):
        periods = history.quarter_sequence("2027-28Q1", date(2027, 4, 3))
        self.assertEqual(periods[-2], ("2026-27Q4", date(2027, 3, 31)))
        self.assertEqual(periods[-1], ("2027-28Q1", date(2027, 4, 3)))
