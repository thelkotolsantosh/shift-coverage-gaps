from io import StringIO
import unittest
from coverage import report


class CoverageTests(unittest.TestCase):
    def test_sample(self):
        with open("examples/shifts.csv") as source:
            result = report(source, "09:00", "17:00")
        self.assertEqual(result, {"unstaffed_minutes": 45, "gaps": [
            {"start": "12:00", "end": "12:30"}, {"start": "16:45", "end": "17:00"}]})

    def test_touching_and_nested(self):
        source = StringIO("start,end\n09:00,12:00\n10:00,11:00\n12:00,17:00")
        self.assertEqual(report(source, "09:00", "17:00")["gaps"], [])

    def test_outside_window(self):
        source = StringIO("start,end\n08:00,09:00")
        self.assertEqual(report(source, "23:00", "24:00")["unstaffed_minutes"], 60)

    def test_invalid_shift(self):
        for row in ["25:00,26:00", "12:00,11:00", "09:00", "09:00,10:00,x"]:
            with self.subTest(row=row), self.assertRaisesRegex(ValueError, "line 2"):
                report(StringIO("start,end\n" + row), "00:00", "24:00")
