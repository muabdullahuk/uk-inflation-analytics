"""Check the public aggregate files without opening source records."""
import json
from pathlib import Path
import unittest
from xml.etree import ElementTree


class Report(unittest.TestCase):
    def test_aggregate_consistency(self):
        root = Path(__file__).parent
        report = json.loads((root / "results.json").read_text())
        self.assertTrue(ElementTree.parse(root / "figure.svg").getroot().tag.endswith("}svg"))
        from study import check
        monthly = json.loads((root / "monthly.json").read_text())
        self.assertEqual(check(monthly), report)
        self.assertEqual(len(monthly), 144)
        self.assertEqual(report["months"], len(monthly) - 12)
