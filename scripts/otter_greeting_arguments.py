"""Greet someone with otters, using positional arguments.

Usage:
    uv run python scripts/otter_greeting_arguments.py 3 "Sky"
"""

import click


@click.command()
@click.argument("count", type=int)
@click.argument("name", type=str)
def hello(count, name):
    """Simple program that greets NAME for a total of COUNT times."""
    for x in range(count):
        click.echo(f"Otter #{x + 1}: Nice to meet you, {name}!")


if __name__ == "__main__":
    hello()
