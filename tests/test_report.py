import unittest

import context
import grades
import report

FRAME = grades.load_students(context.DATA)


class ReportTest(unittest.TestCase):
    def test_first_line_counts_students(self):
        self.assertEqual("students 395", report.build_report(FRAME).split("\n")[0])

    def test_has_bands(self):
        text = report.build_report(FRAME)
        self.assertIn("band B", text)

    def test_has_pass_rate(self):
        self.assertIn("pass rate", report.build_report(FRAME))
