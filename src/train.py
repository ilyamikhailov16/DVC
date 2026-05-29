import pickle
import numpy as np
import polars as pl
from typing import Any

from config import *


def train(X_train, y_train, model, params: dict = {}) -> Any:
    """Обучение и оценка."""

    model = model(**params)
    model.fit(X_train, y_train)
    
    return model


if __name__ == "__main__":
    X_train = pl.read_csv(X_TRAIN_PATH)
    y_train = pl.read_csv(Y_TRAIN_PATH)

    model = train(X_train, y_train, MODEL)
    
    with open(MODEL_SAVE_PATH, "wb") as f:
        pickle.dump(model, f)