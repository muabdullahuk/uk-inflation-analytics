import unittest


class InputChecks(unittest.TestCase):
    def test_invalid_month(self):
        from study import check
        with self.assertRaisesRegex(ValueError, "calendar"):
            check({"2020-13": [100, 1], "2021-13": [110, 10]})

    def test_no_matched_months(self):
        from study import check
        with self.assertRaisesRegex(ValueError, "pairs"):
            check({"2020-03": [100, 1]})
