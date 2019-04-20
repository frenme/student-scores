import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from grades import baseline_rmse, drop_missing_target, load_students, rmse


class GradeTest(unittest.TestCase):
    def test_drop_and_leakage(self):
        frame = load_students(os.path.join(ROOT, "data", "students.csv"))
        frame.loc[3, "g3"] = None
        clean = drop_missing_target(frame)
        self.assertEqual(len(clean), len(frame) - 1)
        plain = rmse(frame, 1, False)
        leaked = rmse(frame, 1, True)
        self.assertTrue(leaked < 2.5)
        self.assertTrue(leaked < plain)
        base = baseline_rmse(frame, 1)
        self.assertTrue(base > leaked)


if __name__ == "__main__":
    unittest.main()
