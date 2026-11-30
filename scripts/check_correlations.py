"""Check the training data for suspiciously strong correlations.

Runs on the training data only, so the test data stay unseen.
Stops with an error if a feature is almost perfectly correlated
with the target (a sign of a leak), and warns about pairs of
features that are almost copies of each other.

Usage:
    uv run python scripts/check_correlations.py \
        --train data/processed/cancer_train.csv \
        --threshold 0.9
"""

import click
import pandas as pd


@click.command()
@click.option("--train", "train_path", type=str, required=True,
              help="Path to the training data (.csv).")
@click.option("--threshold", type=float, default=0.9, show_default=True,
              help="Absolute correlation above which a check fails.")
def main(train_path, threshold):
    """Check feature-target and feature-feature correlations."""
    train = pd.read_csv(train_path)
    features = train.filter(like="mean_")
    target = train["diagnosis"].eq("M").astype(int)

    # checklist item 10: feature vs target, too strong means a leak: stop
    with_target = features.corrwith(target).abs()
    if (with_target > threshold).any():
        raise click.ClickException(
            f"Feature-target correlation above {threshold}:\n{with_target[with_target > threshold]}"
        )
    click.echo(f"Feature-target: all below {threshold} (highest {with_target.max():.2f})")

    # checklist item 11: feature vs feature, too strong means near copies: warn
    pairs = features.corr().abs().stack()
    pairs = pairs[pairs.index.get_level_values(0) < pairs.index.get_level_values(1)]
    strong = pairs[pairs > threshold].round(2)
    if strong.empty:
        click.echo(f"Feature-feature: all below {threshold}")
    else:
        click.echo(f"Warning: {len(strong)} feature pairs above {threshold}:")
        click.echo(strong.to_string())


if __name__ == "__main__":
    main()
