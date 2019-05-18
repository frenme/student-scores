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
