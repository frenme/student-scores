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


class CoefficientTest(unittest.TestCase):
    def test_index_matches_columns(self):
        found = grades.linear_coefficients(FRAME, True)
        self.assertEqual(grades.feature_columns(True), list(found.index))

    def test_second_grade_matters_most(self):
        found = grades.linear_coefficients(FRAME, True)
        self.assertTrue(abs(found["g2"]) > abs(found["age"]))


class PredictTest(unittest.TestCase):
    def test_prediction_follows_grades(self):
        values = {"age": 16, "studytime": 2, "failures": 0, "absences": 3, "g1": 14, "g2": 15}
        self.assertTrue(12.0 < grades.predict_student(FRAME, values, True) < 16.0)

    def test_missing_value_fails(self):
        with self.assertRaises(KeyError):
            grades.predict_student(FRAME, {"age": 16}, False)
