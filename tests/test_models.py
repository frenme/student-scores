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


class TreeTest(unittest.TestCase):
    def test_is_not_negative(self):
        self.assertTrue(models.tree_rmse(FRAME, 1, True) >= 0.0)

    def test_same_seed_same_result(self):
        self.assertEqual(models.tree_rmse(FRAME, 3, False), models.tree_rmse(FRAME, 3, False))


class ForestTest(unittest.TestCase):
    def test_same_seed_same_result(self):
        self.assertEqual(models.forest_rmse(FRAME, 2, True), models.forest_rmse(FRAME, 2, True))

    def test_is_not_negative(self):
        self.assertTrue(models.forest_rmse(FRAME, 2, False) >= 0.0)
