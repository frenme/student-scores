import unittest

import context
import grades

FRAME = grades.load_students(context.DATA)


class ErrorTest(unittest.TestCase):
    def test_mae_is_not_above_rmse(self):
        for with_grades in (False, True):
            self.assertTrue(grades.mae(FRAME, 1, with_grades) <= grades.rmse(FRAME, 1, with_grades) + 1e-9)

    def test_mae_is_not_negative(self):
        self.assertTrue(grades.mae(FRAME, 2, False) >= 0.0)

    def test_error_rmse_of_equal_values(self):
        import numpy
        values = numpy.array([1.0, 2.0, 3.0])
        self.assertEqual(0.0, grades.error_rmse(values, values))

    def test_r2_with_grades_is_high(self):
        self.assertTrue(grades.r2(FRAME, 1, True) > 0.7)

    def test_r2_is_not_above_one(self):
        self.assertTrue(grades.r2(FRAME, 1, False) <= 1.0)
