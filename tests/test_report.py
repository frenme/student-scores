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

    def test_has_model_lines(self):
        text = report.build_report(FRAME)
        self.assertIn("baseline rmse", text)
        self.assertIn("linear rmse with grades", text)

    def test_model_lines_are_last(self):
        lines = report.build_report(FRAME).split("\n")
        self.assertTrue(lines[-1].startswith("linear rmse with grades"))

    def test_has_school_lines(self):
        text = report.build_report(FRAME)
        self.assertIn("school GP mean", text)
        self.assertIn("school MS mean", text)
