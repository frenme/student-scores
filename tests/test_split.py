import unittest

import context
import grades

FRAME = grades.load_students(context.DATA)


class SplitTest(unittest.TestCase):
    def test_sizes(self):
        columns = grades.feature_columns(False)
        x_train, x_test, y_train, y_test = grades.split_xy(FRAME, columns, 1)
        self.assertEqual(395, len(x_train) + len(x_test))
        self.assertEqual(99, len(x_test))
        self.assertEqual(len(x_train), len(y_train))

    def test_same_seed_same_split(self):
        columns = grades.feature_columns(True)
        first = grades.split_xy(FRAME, columns, 4)
        second = grades.split_xy(FRAME, columns, 4)
        self.assertTrue((first[1] == second[1]).all())
