import os
import subprocess
import sys
import unittest

import context

SCRIPT = os.path.join(context.ROOT, "scripts", "make_report.py")


class ScriptTest(unittest.TestCase):
    def test_prints_report(self):
        out = subprocess.check_output([sys.executable, SCRIPT])
        self.assertIn("students 395", out.decode("utf-8"))
