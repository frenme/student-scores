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


class StandardizeTest(unittest.TestCase):
    def test_mean_is_zero(self):
        scaled = features.standardize(features.build_features(FRAME, True))
        self.assertTrue((scaled.mean().abs() < 1e-9).all())

    def test_constant_column_stays_finite(self):
        table = features.build_features(FRAME, False)
        table["same"] = 5.0
        scaled = features.standardize(table)
        self.assertTrue((scaled["same"] == 0.0).all())


class SquaredTest(unittest.TestCase):
    def test_adds_square(self):
        table = features.add_absences_squared(features.build_features(FRAME, False))
        self.assertTrue((table["absences_sq"] == table["absences"] ** 2).all())

    def test_keeps_input_unchanged(self):
        table = features.build_features(FRAME, False)
        features.add_absences_squared(table)
        self.assertNotIn("absences_sq", table.columns)


class InteractionTest(unittest.TestCase):
    def test_adds_product(self):
        table = features.add_interactions(features.build_features(FRAME, False))
        self.assertTrue((table["study_failures"] == table["studytime"] * table["failures"]).all())
