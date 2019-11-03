import argparse
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from grades import load_students
from plots import plot_bands, plot_first_and_last, plot_grades, plot_residuals
from report import build_report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--plots")
    args = parser.parse_args(argv)
    frame = load_students(os.path.join(ROOT, "data", "students.csv"))
    print(build_report(frame))
    if args.plots:
        if not os.path.isdir(args.plots):
            os.makedirs(args.plots)
        plot_grades(frame, os.path.join(args.plots, "grades.png"))
        plot_first_and_last(frame, os.path.join(args.plots, "scatter.png"))
        plot_bands(frame, os.path.join(args.plots, "bands.png"))
        plot_residuals(frame, os.path.join(args.plots, "residuals.png"))


if __name__ == "__main__":
    main(sys.argv[1:])
