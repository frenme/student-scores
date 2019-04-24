import unittest

import context
import grades

FRAME = grades.load_students(context.DATA)


class ColumnTest(unittest.TestCase):
    def test_base_columns(self):
        self.assertEqual(["age", "studytime", "failures", "absences"], grades.feature_columns(False))

    def test_grade_columns_are_added(self):
        self.assertEqual(["age", "studytime", "failures", "absences", "g1", "g2"], grades.feature_columns(True))

    def test_base_list_is_not_changed(self):
        grades.feature_columns(True)
        self.assertEqual(4, len(grades.BASE_COLUMNS))
