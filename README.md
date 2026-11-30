# DSCI 522 demo: data validation and scripts

Demo code for DSCI 522 (UBC MDS), Section 001, lectures 5 and 6:
data validation with pandera, and non-interactive scripts with click.
The data are the Wisconsin breast cancer data
([UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic)).

Instructor: Sky Sheng

## Setup

You need [uv](https://docs.astral.sh/uv/getting-started/installation/).

```bash
git clone https://github.com/skysheng7/dsci522-scripts-validation-demo.git
cd dsci522-scripts-validation-demo
uv sync
```

## Run the scripts, in order

```bash
# 1. validate the raw data and save it with column names
uv run python scripts/validate_data.py \
    --input data/raw/wdbc.data \
    --output data/processed/cancer_validated.csv

# 2. split it into training and test data
uv run python scripts/split_data.py \
    --input data/processed/cancer_validated.csv \
    --out-dir data/processed \
    --seed 522

# 3. check correlations, on the training data only
uv run python scripts/check_correlations.py \
    --train data/processed/cancer_train.csv \
    --threshold 0.9
```

A new batch of data with problems in it, to see validation fail:

```bash
uv run python scripts/validate_data.py \
    --input data/raw/wdbc_new_batch.data \
    --output data/processed/new_batch_validated.csv
```

## Other examples

- `scripts/otter_greeting_arguments.py` and `scripts/otter_greeting.py`: click arguments and options
- `scripts/main_test.py` and `scripts/import_main_test.py`: what `if __name__ == "__main__":` does
