import pandas
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split


def load_students(path):
    return pandas.read_csv(path)


def rmse(frame, seed, with_grades):
    columns = ["age", "studytime", "failures", "absences"]
    if with_grades:
        columns = columns + ["g1", "g2"]
    x = frame[columns].values
    y = frame["g3"].values
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.25, random_state=seed)
    model = LinearRegression()
    model.fit(x_train, y_train)
    pred = model.predict(x_test)
    err = ((pred - y_test) ** 2).mean() ** 0.5
    return float(err)
