import unittest
from study import check
from pathlib import Path
import json


class Inflation(unittest.TestCase):
    def test_calendar(self):
        out=check({'2020-01':[100,0],'2021-01':[110,10],'2022-02':[130,3]})
        self.assertEqual(out['months'],1)
        self.assertAlmostEqual(out['max_rounding_gap_pp'],0)

    def test_snapshot(self):
        out=check(json.loads(Path('monthly.json').read_text()))
        self.assertEqual((out['months'],out['peak_month']),(132,'2022-10'))
