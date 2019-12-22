import unittest

import context
import grades
import stats

FRAME = grades.load_students(context.DATA)


class GroupMeansTest(unittest.TestCase):
    def test_schools(self):
        means = stats.group_means(FRAME, "school")
        self.assertEqual(["GP", "MS"], list(means.index))

    def test_failures(self):
        means = stats.group_means(FRAME, "failures")
        self.assertEqual([0, 1, 2, 3], list(means.index))


class SummaryTest(unittest.TestCase):
    def test_counts_rows(self):
        table = stats.summary(FRAME)
        self.assertEqual(395.0, table.loc["count", "g1"])
        self.assertEqual(395.0, table.loc["count", "g3"])

    def test_has_mean_row(self):
        self.assertTrue(stats.summary(FRAME).loc["mean", "g3"] > 0)


class BandTest(unittest.TestCase):
    def test_edges(self):
        self.assertEqual("A", stats.band(16))
        self.assertEqual("B", stats.band(15))
        self.assertEqual("B", stats.band(14))
        self.assertEqual("C", stats.band(13))
        self.assertEqual("C", stats.band(12))
        self.assertEqual("D", stats.band(11))
        self.assertEqual("D", stats.band(10))
        self.assertEqual("F", stats.band(9))
        self.assertEqual("F", stats.band(0))


class BandCountsTest(unittest.TestCase):
    def test_counts_every_student(self):
        counts = stats.band_counts(FRAME)
        self.assertEqual(395, int(counts.sum()))

    def test_index_is_sorted(self):
        names = list(stats.band_counts(FRAME).index)
        self.assertEqual(sorted(names), names)


class PassRateTest(unittest.TestCase):
    def test_matches_count(self):
        clean = grades.drop_missing_target(FRAME)
        expected = float((clean["g3"] >= 10).sum()) / len(clean)
        self.assertAlmostEqual(expected, stats.pass_rate(FRAME))

    def test_is_a_share(self):
        self.assertTrue(0.0 < stats.pass_rate(FRAME) <= 1.0)


class AbsenceBucketsTest(unittest.TestCase):
    def test_labels(self):
        buckets = stats.absence_buckets(FRAME)
        self.assertEqual(["none", "few", "some", "many"], list(buckets.index))

    def test_values_are_grades(self):
        for value in stats.absence_buckets(FRAME):
            self.assertTrue(0.0 <= value <= 20.0)


class SchoolGapTest(unittest.TestCase):
    def test_matches_means(self):
        means = stats.group_means(FRAME, "school")
        self.assertAlmostEqual(means["GP"] - means["MS"], stats.school_gap(FRAME))


class SexFilterTest(unittest.TestCase):
    def test_keeps_only_one_sex(self):
        girls = stats.only_sex(FRAME, "F")
        self.assertTrue((girls["sex"] == "F").all())

    def test_parts_add_up(self):
        total = len(stats.only_sex(FRAME, "F")) + len(stats.only_sex(FRAME, "M"))
        self.assertEqual(len(FRAME), total)


class AgeFilterTest(unittest.TestCase):
    def test_keeps_range(self):
        part = stats.age_between(FRAME, 16, 17)
        self.assertEqual(202, len(part))
        self.assertEqual([16, 17], sorted(set(part["age"])))

    def test_empty_range(self):
        self.assertEqual(0, len(stats.age_between(FRAME, 30, 40)))


class FlagTest(unittest.TestCase):
    def test_counts_students_over_limit(self):
        flags = stats.flag_absences(FRAME, 10)
        self.assertEqual(66, int(flags.sum()))

    def test_high_limit_flags_nobody(self):
        self.assertEqual(0, int(stats.flag_absences(FRAME, 100).sum()))


class IdTest(unittest.TestCase):
    def test_ids_are_unique(self):
        table = stats.with_ids(FRAME)
        self.assertEqual("s001", table.loc[0, "id"])
        self.assertEqual("s040", table.loc[39, "id"])
        self.assertEqual(len(table), len(set(table["id"])))


class RankTest(unittest.TestCase):
    def test_best_grade_first(self):
        ranked = stats.rank_students(FRAME)
        self.assertEqual(1, ranked.loc[0, "rank"])
        self.assertEqual(ranked["g3"].max(), ranked.loc[0, "g3"])

    def test_grades_do_not_go_up(self):
        values = list(stats.rank_students(FRAME)["g3"])
        self.assertEqual(sorted(values, reverse=True), values)


class CorrelationTest(unittest.TestCase):
    def test_grades_come_first(self):
        found = stats.target_correlations(FRAME)
        self.assertEqual(["g1", "g2"], sorted(found.index[:2]))

    def test_target_is_not_listed(self):
        self.assertNotIn("g3", stats.target_correlations(FRAME).index)
