from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.tree import DecisionTreeRegressor

from grades import error_rmse, fit_predict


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
