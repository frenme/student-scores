import os
import tempfile
import unittest

import context
import grades

FRAME = grades.load_students(context.DATA)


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
