import os
import tempfile
import unittest

import context
import grades

FRAME = grades.load_students(context.DATA)
BLANK = FRAME.copy()
BLANK.loc[3, "g3"] = None


class CheckColumnsTest(unittest.TestCase):
    def test_accepts_full_table(self):
        grades.check_columns(FRAME)

    def test_reports_missing_column(self):
        with self.assertRaises(ValueError) as caught:
            grades.check_columns(FRAME.drop("g3", axis=1))
        self.assertIn("g3", str(caught.exception))


class LoaderTest(unittest.TestCase):
    def test_rejects_file_without_grades(self):
        handle = tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False)
        handle.write("school,sex,age\nGP,F,15\n")
        handle.close()
        try:
            with self.assertRaises(ValueError):
                grades.load_students(handle.name)
        finally:
            os.remove(handle.name)


class RangeTest(unittest.TestCase):
    def test_sample_is_clean(self):
        self.assertEqual([], grades.check_ranges(FRAME))

    def test_finds_bad_age_and_grade(self):
        frame = FRAME.copy()
        frame.loc[0, "age"] = 30
        frame.loc[1, "g2"] = 25
        self.assertEqual(["age", "g2"], grades.check_ranges(frame))


class DuplicateTest(unittest.TestCase):
    def test_matches_drop_duplicates(self):
        expected = len(FRAME) - len(FRAME.drop_duplicates())
        self.assertEqual(expected, grades.duplicate_rows(FRAME))

    def test_unique_table_has_none(self):
        self.assertEqual(0, grades.duplicate_rows(FRAME.drop_duplicates()))


class MissingTest(unittest.TestCase):
    def test_only_final_grade_is_missing(self):
        counts = grades.missing_counts(BLANK)
        self.assertEqual(1, int(counts["g3"]))
        self.assertEqual(0, int(counts["g1"]))


class FillTest(unittest.TestCase):
    def test_fills_missing_grade(self):
        filled = grades.fill_with_median(BLANK, "g3")
        self.assertEqual(0, int(filled["g3"].isnull().sum()))
        self.assertEqual(BLANK["g3"].median(), filled.loc[3, "g3"])

    def test_keeps_input_unchanged(self):
        grades.fill_with_median(BLANK, "g3")
        self.assertEqual(1, int(BLANK["g3"].isnull().sum()))
