import unittest

import context
import grades
import models

FRAME = grades.load_students(context.DATA)


class RidgeTest(unittest.TestCase):
    def test_small_alpha_is_close_to_linear(self):
        plain = grades.rmse(FRAME, 1, True)
        ridge = models.ridge_rmse(FRAME, 1, True, 0.001)
        self.assertTrue(abs(plain - ridge) < 0.1)

    def test_is_not_negative(self):
        self.assertTrue(models.ridge_rmse(FRAME, 2, False, 1.0) >= 0.0)
