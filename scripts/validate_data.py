"""Validate the raw Wisconsin breast cancer data, then save a clean copy.

Reads the raw data file (no header row), names its columns,
checks it against a pandera schema, and stops with an error
listing every failed check. If all checks pass, it writes the
data with column names to the output file.

Usage:
    uv run python scripts/validate_data.py \
        --input data/raw/wdbc.data \
        --output data/processed/cancer_validated.csv
"""

from pathlib import Path

import click
import pandas as pd
import pandera.pandas as pa

# the 10 measurements in the data, each recorded 3 times: mean, se, max
MEASUREMENTS = [
    "radius", "texture", "perimeter", "area", "smoothness",
    "compactness", "concavity", "concave_points", "symmetry",
    "fractal_dimension",
]
COLUMN_NAMES = (
    ["id", "diagnosis"]
    + [f"mean_{m}" for m in MEASUREMENTS]
    + [f"se_{m}" for m in MEASUREMENTS]
    + [f"max_{m}" for m in MEASUREMENTS]
)

# what we expect the data to look like
schema = pa.DataFrameSchema(
    {
        "id": pa.Column(int),
        "diagnosis": pa.Column(str, pa.Check.isin(["M", "B"])),
        "mean_radius": pa.Column(float, pa.Check.between(5, 45)),
        "mean_texture": pa.Column(float, pa.Check.between(5, 45)),
        "mean_area": pa.Column(float, pa.Check.between(100, 3000)),
    },
    # no two rows with the same patient id
    unique=["id"],
    report_duplicates="exclude_first",
    checks=[
        # no row where every value is missing
        pa.Check(
            lambda df: ~df.isna().all(axis="columns"),
            ignore_na=False,
            error="Empty rows found.",
        ),
        # malignant cases: between 20% and 60% of the rows
        pa.Check(
            lambda df: df["diagnosis"].eq("M").mean() >= 0.2
            and df["diagnosis"].eq("M").mean() <= 0.6,
            error="Share of malignant cases is outside 20% to 60%.",
        ),
    ],
)


@click.command()
@click.option("--input", "input_path", type=str, required=True,
              help="Path to the raw data file (comma separated, no header).")
@click.option("--output", "output_path", type=str, required=True,
              help="Path to write the validated data to (.csv).")
def main(input_path, output_path):
    """Validate the raw breast cancer data and save it with column names."""
    if not input_path.endswith((".data", ".csv")):
        raise click.ClickException(f"Expected a .data or .csv file, got {input_path}")

    data = pd.read_csv(input_path, header=None, names=COLUMN_NAMES)

    try:
        # lazy=True: run every check, then report all failures together
        validated = schema.validate(data, lazy=True)
    except pa.errors.SchemaErrors as err:
        failures = (
            err.failure_cases[["column", "check", "failure_case", "index"]]
            # a row-wide check fails once per column: keep one line per row
            .drop_duplicates(subset=["check", "index"])
        )
        click.echo(failures.to_string(index=False))
        raise click.ClickException(f"{len(failures)} failed checks in {input_path}")

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    validated.to_csv(output_path, index=False)
    click.echo(f"All checks passed: {len(validated)} rows saved to {output_path}")


if __name__ == "__main__":
    main()
