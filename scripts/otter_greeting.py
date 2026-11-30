"""Greet someone with otters, from the command line.

Usage:
    uv run python scripts/otter_greeting.py --name "Oyster" --count 3
"""

import click


@click.command()
@click.option("--count", type=int, default=1, help="Number of greetings.")
@click.option("--name", type=str, prompt="Your name", help="The person to greet.")
def hello(count, name):
    """Simple program that greets NAME for a total of COUNT times."""
    for x in range(count):
        click.echo(f"Otter #{x + 1}: Nice to meet you, {name}!")


if __name__ == "__main__":
    hello()
