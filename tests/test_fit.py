import unittest

import context
import grades

FRAME = grades.load_students(context.DATA)

from sklearn.linear_model import LinearRegression


class FitTest(unittest.TestCase):
    def test_lengths_match(self):
        actual, pred = grades.fit_predict(FRAME, 1, False, LinearRegression())
        self.assertEqual(len(actual), len(pred))
        self.assertEqual(99, len(pred))

    def test_leaked_grades_predict_well(self):
        actual, pred = grades.fit_predict(FRAME, 1, True, LinearRegression())
        self.assertTrue(abs(actual - pred).mean() < 2.0)
