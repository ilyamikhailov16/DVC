### Stages:
1) `download` <br>
dvc stage add \
    -n download \
    -d src/download.py \
    -o data/raw/data.csv \
    python src/download.py

2) `preprocess` <br>
dvc stage add \
    -n preprocess \
    -d src/preprocess.py \
    -d data/raw/data.csv \
    -o data/processed/X_train.csv \
    -o data/processed/X_test.csv \
    -o data/processed/y_train.csv \
    -o data/processed/y_test.csv \
    python src/preprocess.py

3) `train` <br>
dvc stage add \
    -n train \
    -d src/train.py \
    -d data/processed/X_train.csv \
    -d data/processed/y_train.csv \
    -o models/model.pkl \
    python src/train.py

4) `evaluate` <br>
dvc stage add \
    -n evaluate \
    -d src/evaluate.py \
    -d models/model.pkl \
    -d data/processed/X_test.csv \
    -d data/processed/y_test.csv \
    -M eval.json \
    python src/evaluate.py

### Execute pipeline
dvc repro