import unittest

import context
import grades

FRAME = grades.load_students(context.DATA)


class ClipTest(unittest.TestCase):
    def test_limits(self):
        self.assertEqual(0.0, grades.clip_grade(-3))
        self.assertEqual(20.0, grades.clip_grade(25))

    def test_keeps_inside_values(self):
        self.assertEqual(12.5, grades.clip_grade(12.5))

    def test_rounding(self):
        self.assertEqual(12, grades.round_grade(12.4))
        self.assertEqual(13, grades.round_grade(12.5))
        self.assertEqual(20, grades.round_grade(25))
        self.assertEqual(0, grades.round_grade(-1))
