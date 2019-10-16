import os
import shutil
import tempfile
import unittest

import context
import grades
import plots

FRAME = grades.load_students(context.DATA)


class PlotTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.folder)

    def test_grade_histogram(self):
        path = os.path.join(self.folder, "grades.png")
        plots.plot_grades(FRAME, path)
        self.assertTrue(os.path.getsize(path) > 0)

    def test_scatter(self):
        path = os.path.join(self.folder, "scatter.png")
        plots.plot_first_and_last(FRAME, path)
        self.assertTrue(os.path.getsize(path) > 0)

    def test_bands(self):
        path = os.path.join(self.folder, "bands.png")
        plots.plot_bands(FRAME, path)
        self.assertTrue(os.path.getsize(path) > 0)

    def test_residuals(self):
        path = os.path.join(self.folder, "residuals.png")
        plots.plot_residuals(FRAME, path)
        self.assertTrue(os.path.getsize(path) > 0)
