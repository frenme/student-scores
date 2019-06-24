import unittest

import context
import grades

FRAME = grades.load_students(context.DATA)


class CheckColumnsTest(unittest.TestCase):
    def test_accepts_full_table(self):
        grades.check_columns(FRAME)

    def test_reports_missing_column(self):
        with self.assertRaises(ValueError) as caught:
            grades.check_columns(FRAME.drop("g3", axis=1))
        self.assertIn("g3", str(caught.exception))
