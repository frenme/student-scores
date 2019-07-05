import unittest

import context
import features
import grades

FRAME = grades.load_students(context.DATA)


class BuildTest(unittest.TestCase):
    def test_rows_and_columns(self):
        table = features.build_features(FRAME, False)
        self.assertEqual(395, len(table))
        self.assertEqual(8, len(table.columns))

    def test_grades_add_two_columns(self):
        self.assertEqual(10, len(features.build_features(FRAME, True).columns))

    def test_school_flags(self):
        table = features.build_features(FRAME, False)
        self.assertIn("school_GP", table.columns)
        self.assertIn("sex_M", table.columns)
