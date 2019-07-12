import pandas

from grades import drop_missing_target, feature_columns


def build_features(frame, with_grades):
    clean = drop_missing_target(frame)
    numbers = clean[feature_columns(with_grades)]
    flags = pandas.get_dummies(clean[["school", "sex"]])
    return pandas.concat([numbers, flags], axis=1)


def standardize(table):
    spread = table.std(ddof=0).replace(0, 1.0)
    return (table - table.mean()) / spread


def add_absences_squared(table):
    result = table.copy()
    result["absences_sq"] = result["absences"] ** 2
    return result


def add_interactions(table):
    result = table.copy()
    result["study_failures"] = result["studytime"] * result["failures"]
    return result
