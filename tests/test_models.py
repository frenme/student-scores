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


class KFoldTest(unittest.TestCase):
    def test_one_score_per_fold(self):
        self.assertEqual(5, len(models.kfold_rmse(FRAME, True, 5, 1)))

    def test_scores_are_not_negative(self):
        for score in models.kfold_rmse(FRAME, False, 3, 1):
            self.assertTrue(score >= 0.0)


class CompareTest(unittest.TestCase):
    def test_has_all_models(self):
        scores = models.compare_models(FRAME, 1, True)
        self.assertEqual(["forest", "linear", "ridge", "tree"], sorted(scores))

    def test_linear_matches_rmse(self):
        scores = models.compare_models(FRAME, 1, False)
        self.assertAlmostEqual(grades.rmse(FRAME, 1, False), scores["linear"])


class BestModelTest(unittest.TestCase):
    def test_name_has_lowest_score(self):
        scores = models.compare_models(FRAME, 1, True)
        name = models.best_model(FRAME, 1, True)
        self.assertEqual(min(scores.values()), scores[name])


class ResidualTest(unittest.TestCase):
    def test_one_value_per_test_row(self):
        self.assertEqual(99, len(models.residuals(FRAME, 1, False)))

    def test_leaked_grades_leave_small_errors(self):
        self.assertTrue(abs(models.residuals(FRAME, 1, True)).mean() < 2.0)


class LargestErrorsTest(unittest.TestCase):
    def test_sorted_from_largest(self):
        errors = models.largest_errors(FRAME, 1, False, 3)
        self.assertEqual(3, len(errors))
        self.assertEqual(sorted(errors, reverse=True), errors)

    def test_count_above_rows(self):
        self.assertEqual(99, len(models.largest_errors(FRAME, 1, False, 500)))


class ImportanceTest(unittest.TestCase):
    def test_sums_to_one(self):
        found = models.forest_importances(FRAME, 1, True)
        self.assertAlmostEqual(1.0, sum(found.values()), places=6)

    def test_names_match_columns(self):
        found = models.forest_importances(FRAME, 1, False)
        self.assertEqual(sorted(grades.feature_columns(False)), sorted(found))
