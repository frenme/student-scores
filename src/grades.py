import pandas
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split


def load_students(path):
    frame = pandas.read_csv(path)
    check_columns(frame)
    return frame


def drop_missing_target(frame):
    return frame.dropna(subset=["g3"]).copy()


BASE_COLUMNS = ["age", "studytime", "failures", "absences"]
GRADE_COLUMNS = ["g1", "g2"]


def feature_columns(with_grades):
    if with_grades:
        return BASE_COLUMNS + GRADE_COLUMNS
    return list(BASE_COLUMNS)


def rmse(frame, seed, with_grades):
    y_test, pred = fit_predict(frame, seed, with_grades, LinearRegression())
    return error_rmse(y_test, pred)


def baseline_rmse(frame, seed):
    clean = drop_missing_target(frame)
    y = clean["g3"].values
    index = list(range(len(clean)))
    train_i, test_i = train_test_split(index, test_size=0.25, random_state=seed)
    total = 0.0
    for i in train_i:
        total += float(y[i])
    mean = total / float(len(train_i))
    err = 0.0
    for i in test_i:
        err += (float(y[i]) - mean) ** 2
    return (err / float(len(test_i))) ** 0.5


def correlations(frame):
    clean = drop_missing_target(frame)
    return clean[["studytime", "failures", "absences", "g3"]].corr()


def split_xy(frame, columns, seed):
    clean = drop_missing_target(frame)
    x = clean[columns].values
    y = clean["g3"].values
    return train_test_split(x, y, test_size=0.25, random_state=seed)


def fit_predict(frame, seed, with_grades, model):
    x_train, x_test, y_train, y_test = split_xy(frame, feature_columns(with_grades), seed)
    model.fit(x_train, y_train)
    return y_test, model.predict(x_test)


def error_rmse(actual, pred):
    return float(((pred - actual) ** 2).mean() ** 0.5)


def mae(frame, seed, with_grades):
    y_test, pred = fit_predict(frame, seed, with_grades, LinearRegression())
    return float(abs(pred - y_test).mean())


def r2(frame, seed, with_grades):
    y_test, pred = fit_predict(frame, seed, with_grades, LinearRegression())
    spread = ((y_test - y_test.mean()) ** 2).sum()
    if spread == 0:
        return 0.0
    return float(1.0 - ((y_test - pred) ** 2).sum() / spread)


REQUIRED_COLUMNS = ["school", "sex", "age", "studytime", "failures", "absences", "g1", "g2", "g3"]


def check_columns(frame):
    missing = [name for name in REQUIRED_COLUMNS if name not in frame.columns]
    if missing:
        raise ValueError("missing columns: %s" % ", ".join(missing))


def linear_coefficients(frame, with_grades):
    clean = drop_missing_target(frame)
    columns = feature_columns(with_grades)
    model = LinearRegression()
    model.fit(clean[columns].values, clean["g3"].values)
    return pandas.Series(model.coef_, index=columns)


def predict_student(frame, values, with_grades):
    clean = drop_missing_target(frame)
    columns = feature_columns(with_grades)
    model = LinearRegression()
    model.fit(clean[columns].values, clean["g3"].values)
    row = [[values[name] for name in columns]]
    return float(model.predict(row)[0])


def clip_grade(value):
    return min(20.0, max(0.0, float(value)))


def round_grade(value):
    return int(clip_grade(value) + 0.5)


def check_ranges(frame):
    problems = []
    if (frame["age"] < 15).any() or (frame["age"] > 22).any():
        problems.append("age")
    if (frame["studytime"] < 1).any() or (frame["studytime"] > 4).any():
        problems.append("studytime")
    if (frame["absences"] < 0).any():
        problems.append("absences")
    for name in ("g1", "g2", "g3"):
        values = frame[name].dropna()
        if (values < 0).any() or (values > 20).any():
            problems.append(name)
    return problems


def duplicate_rows(frame):
    return int(frame.duplicated().sum())


def missing_counts(frame):
    return frame.isnull().sum()


def fill_with_median(frame, column):
    result = frame.copy()
    result[column] = result[column].fillna(result[column].median())
    return result
