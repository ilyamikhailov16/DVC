### Stages:
1) `download` <br>
dvc stage add \
    -n download \
    -d src/download.py \
    -p data.url \
    -o data/raw/data.csv \
    python src/download.py

2) `preprocess` <br>
dvc stage add \
    -n preprocess \
    -d src/preprocess.py \
    -d data/raw/data.csv \
    -o data/processed/train.csv \
    python src/preprocess.py

3) `train` <br>
dvc stage add \
    -n train \
    -d src/train.py \
    -d data/processed/train.csv \
    -p train.lr,train.epochs \
    -o models/model.pkl \
    python src/train.py

4) `evaluate` <br>
dvc stage add \
    -n evaluate \
    -d src/evaluate.py \
    -d models/model.pkl \
    -d data/processed/train.csv \
    -M eval.json \
    python src/evaluate.py