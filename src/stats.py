from grades import drop_missing_target


def group_means(frame, column):
    clean = drop_missing_target(frame)
    return clean.groupby(column)["g3"].mean()


def summary(frame):
    columns = ["age", "studytime", "failures", "absences", "g1", "g2", "g3"]
    return frame[columns].describe()
