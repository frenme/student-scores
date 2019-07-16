from sklearn.linear_model import Ridge

from grades import error_rmse, fit_predict


def ridge_rmse(frame, seed, with_grades, alpha):
    y_test, pred = fit_predict(frame, seed, with_grades, Ridge(alpha=alpha))
    return error_rmse(y_test, pred)
