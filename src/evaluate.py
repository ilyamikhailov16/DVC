import json
import pickle
import numpy as np
import polars as pl

from config import *


def estimate(model, X_test, y_test, metric_func) -> float | np.ndarray:
    """Обучение и оценка."""

    y_pred = model.predict(X_test)
    metric = metric_func(y_test, y_pred)
    
    return metric


if __name__ == "__main__":
    X_test = pl.read_csv(X_TEST_PATH)
    y_test = pl.read_csv(Y_TEST_PATH)

    model = pickle.load(open(MODEL_SAVE_PATH, "rb"))

    metric_value = estimate(model, X_test, y_test, METRIC_FUNC)
    metric_dict = {"metric": metric_value}
    json.dump(metric_dict, open(METRIC_SAVE_PATH, "w"))
    