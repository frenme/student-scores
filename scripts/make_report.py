import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))

from grades import load_students
from report import build_report


def main():
    frame = load_students(os.path.join(ROOT, "data", "students.csv"))
    print(build_report(frame))


if __name__ == "__main__":
    main()
