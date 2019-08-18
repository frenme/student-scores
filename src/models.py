from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.model_selection import KFold
from sklearn.tree import DecisionTreeRegressor

from grades import drop_missing_target, error_rmse, feature_columns, fit_predict


def ridge_rmse(frame, seed, with_grades, alpha):
    y_test, pred = fit_predict(frame, seed, with_grades, Ridge(alpha=alpha))
    return error_rmse(y_test, pred)


def tree_rmse(frame, seed, with_grades):
    model = DecisionTreeRegressor(max_depth=3, random_state=seed)
    y_test, pred = fit_predict(frame, seed, with_grades, model)
    return error_rmse(y_test, pred)


def forest_rmse(frame, seed, with_grades):
    model = RandomForestRegressor(n_estimators=20, random_state=seed)
    y_test, pred = fit_predict(frame, seed, with_grades, model)
    return error_rmse(y_test, pred)


def kfold_rmse(frame, with_grades, folds, seed):
    clean = drop_missing_target(frame)
    x = clean[feature_columns(with_grades)].values
    y = clean["g3"].values
    scores = []
    for train, test in KFold(n_splits=folds, shuffle=True, random_state=seed).split(x):
        model = LinearRegression()
        model.fit(x[train], y[train])
        scores.append(error_rmse(y[test], model.predict(x[test])))
    return scores


def compare_models(frame, seed, with_grades):
    return {
        "linear": error_rmse(*fit_predict(frame, seed, with_grades, LinearRegression())),
        "ridge": ridge_rmse(frame, seed, with_grades, 1.0),
        "tree": tree_rmse(frame, seed, with_grades),
        "forest": forest_rmse(frame, seed, with_grades),
    }


def best_model(frame, seed, with_grades):
    scores = compare_models(frame, seed, with_grades)
    return min(scores, key=scores.get)


def residuals(frame, seed, with_grades):
    y_test, pred = fit_predict(frame, seed, with_grades, LinearRegression())
    return y_test - pred


def largest_errors(frame, seed, with_grades, count):
    values = [float(abs(value)) for value in residuals(frame, seed, with_grades)]
    return sorted(values, reverse=True)[:count]


def forest_importances(frame, seed, with_grades):
    clean = drop_missing_target(frame)
    columns = feature_columns(with_grades)
    model = RandomForestRegressor(n_estimators=20, random_state=seed)
    model.fit(clean[columns].values, clean["g3"].values)
    return dict(zip(columns, [float(value) for value in model.feature_importances_]))
