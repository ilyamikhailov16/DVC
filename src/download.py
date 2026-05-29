import requests
import polars as pl
import polars.selectors as cs

from config import *


def download_file(url: str, output_path: str) -> None:
    """Скачивание файла по ссылке."""

    response = requests.get(url)
    response.raise_for_status()

    with open(output_path, 'wb') as f:
        f.write(response.content)


def load_csv(path: str) -> pl.DataFrame:
    """Загрузка данных с мгновенной обработкой пропусков."""

    # Загрузка данных с корретными null значениями
    null_names = ["NA", "Nan", "NAN", "None", "NULL", "null", "Null", "NaN"]
    df = pl.read_csv(path, null_values=null_names)
    df = df.with_columns(cs.float().fill_nan(None))

    return df


if __name__ == "__main__":
    download_file(DATASET_URL, RAW_DATA_PATH)
    df = load_csv(RAW_DATA_PATH)
    df.write_csv(RAW_DATA_PATH)