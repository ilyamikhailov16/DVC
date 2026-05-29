from sklearn.ensemble import GradientBoostingRegressor
from sklearn.metrics import r2_score

FILE_ID = "1kH4LjA5z6r2fQ8X7PaliE0bOL4-9s1WC"
DATASET_URL = f"https://drive.google.com/uc?id={FILE_ID}&export=download"

DATA_FOLDER = "./data/"
RAW_DATA_PATH = DATA_FOLDER + "raw/data.csv"

DROP_NULLS = True
DROP_DUPLICATED = True
COLS_CONVERSION = {
    "cols_to_delete": ["case"],
    "cols_to_float": ["age", "foot_length"],
    "cols_to_str": ["site"],
}
TARGET_COL = "age"
RANDOM_STATE = 42

X_TRAIN_PATH = DATA_FOLDER + "processed/X_train.csv"
X_TEST_PATH = DATA_FOLDER + "processed/X_test.csv"
Y_TRAIN_PATH = DATA_FOLDER + "processed/y_train.csv"
Y_TEST_PATH = DATA_FOLDER + "processed/y_test.csv"

MODEL_SAVE_PATH = "./models/model.pkl"
MODEL = GradientBoostingRegressor
METRIC_FUNC = r2_score

METRIC_SAVE_PATH = "./metrics.json"