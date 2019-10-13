import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt

from grades import drop_missing_target
from models import residuals
from stats import band_counts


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


def plot_bands(frame, path):
    counts = band_counts(frame)
    figure = plt.figure()
    plt.bar(range(len(counts)), counts.values)
    plt.xticks(range(len(counts)), list(counts.index))
    plt.ylabel("students")
    figure.savefig(path)
    plt.close(figure)


def plot_residuals(frame, path):
    values = residuals(frame, 1, False)
    figure = plt.figure()
    plt.bar(range(len(values)), values)
    plt.ylabel("error")
    figure.savefig(path)
    plt.close(figure)
