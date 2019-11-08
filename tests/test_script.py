import os
import shutil
import subprocess
import sys
import tempfile
import unittest

import context

SCRIPT = os.path.join(context.ROOT, "scripts", "make_report.py")


class ScriptTest(unittest.TestCase):
    def test_prints_report(self):
        out = subprocess.check_output([sys.executable, SCRIPT])
        self.assertIn("students 395", out.decode("utf-8"))

    def test_writes_plots(self):
        folder = os.path.join(tempfile.mkdtemp(), "out")
        try:
            subprocess.check_output([sys.executable, SCRIPT, "--plots", folder])
            self.assertEqual(["bands.png", "grades.png", "residuals.png", "scatter.png"], sorted(os.listdir(folder)))
        finally:
            shutil.rmtree(os.path.dirname(folder))
