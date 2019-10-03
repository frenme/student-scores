import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from grades import drop_missing_target


def plot_grades(frame, path):
    clean = drop_missing_target(frame)
    figure = plt.figure()
    plt.hist(clean["g3"].values, bins=range(0, 22, 2))
    plt.xlabel("final grade")
    plt.ylabel("students")
    figure.savefig(path)
    plt.close(figure)


def plot_first_and_last(frame, path):
    clean = drop_missing_target(frame)
    figure = plt.figure()
    plt.scatter(clean["g1"].values, clean["g3"].values)
    plt.xlabel("first period grade")
    plt.ylabel("final grade")
    figure.savefig(path)
    plt.close(figure)
