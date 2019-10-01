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
