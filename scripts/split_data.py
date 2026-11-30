"""Split the validated breast cancer data into a training and a test set.

Usage:
    uv run python scripts/split_data.py \
        --input data/processed/cancer_validated.csv \
        --out-dir data/processed \
        --seed 522
"""

from pathlib import Path

import click
import pandas as pd


@click.command()
@click.option("--input", "input_path", type=str, required=True,
              help="Path to the validated data (.csv).")
@click.option("--out-dir", type=str, required=True,
              help="Folder to write cancer_train.csv and cancer_test.csv to.")
@click.option("--train-size", type=float, default=0.75, show_default=True,
              help="Share of the rows that go into the training set.")
@click.option("--seed", type=int, default=522, show_default=True,
              help="Random seed, so the split is the same every time.")
def main(input_path, out_dir, train_size, seed):
    """Split the data into cancer_train.csv and cancer_test.csv."""
    data = pd.read_csv(input_path)
    train = data.sample(frac=train_size, random_state=seed)
    test = data.drop(index=train.index)

    Path(out_dir).mkdir(parents=True, exist_ok=True)
    train.to_csv(Path(out_dir) / "cancer_train.csv", index=False)
    test.to_csv(Path(out_dir) / "cancer_test.csv", index=False)
    click.echo(f"{len(train)} training rows, {len(test)} test rows saved to {out_dir}")


if __name__ == "__main__":
    main()
