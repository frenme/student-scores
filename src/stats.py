import pandas

from grades import drop_missing_target


def group_means(frame, column):
    clean = drop_missing_target(frame)
    return clean.groupby(column)["g3"].mean()


def summary(frame):
    columns = ["age", "studytime", "failures", "absences", "g1", "g2", "g3"]
    return frame[columns].describe()


def band(score):
    if score >= 16:
        return "A"
    if score >= 14:
        return "B"
    if score >= 12:
        return "C"
    if score >= 10:
        return "D"
    return "F"


def band_counts(frame):
    clean = drop_missing_target(frame)
    counts = clean["g3"].map(band).value_counts()
    return counts.sort_index()


def pass_rate(frame):
    clean = drop_missing_target(frame)
    return float((clean["g3"] >= 10).mean())


def absence_buckets(frame):
    clean = drop_missing_target(frame)
    labels = ["none", "few", "some", "many"]
    groups = pandas.cut(clean["absences"], [-1, 0, 5, 10, 1000], labels=labels)
    return clean.groupby(groups)["g3"].mean()


def school_gap(frame):
    means = group_means(frame, "school")
    return float(means["GP"] - means["MS"])


def only_sex(frame, sex):
    return frame[frame["sex"] == sex].copy()


def age_between(frame, low, high):
    return frame[(frame["age"] >= low) & (frame["age"] <= high)].copy()


def flag_absences(frame, limit):
    return frame["absences"] > limit


def with_ids(frame):
    result = frame.copy()
    result["id"] = ["s%03d" % (number + 1) for number in range(len(result))]
    return result


def rank_students(frame):
    clean = drop_missing_target(frame)
    ranked = clean.sort_values("g3", ascending=False, kind="mergesort").reset_index(drop=True)
    ranked["rank"] = ranked.index + 1
    return ranked


def target_correlations(frame):
    clean = drop_missing_target(frame)
    columns = ["age", "studytime", "failures", "absences", "g1", "g2", "g3"]
    return clean[columns].corr()["g3"].drop("g3").sort_values(ascending=False)
