"""Greet someone with otters, using optional arguments.

Usage:
    uv run python scripts/greet_otters.py --count 3 --enthusiasm high "Sky"
"""

import click

@click.command()
@click.argument("name", type=str)
@click.option("--count", type=int, default=1, help="Number of otters.")
@click.option("--enthusiasm", type=click.Choice(["low", "medium", "high"]),
              default="medium", help="How excited the otters are.")
def greet_otters(name, count, enthusiasm):
    """Greet NAME with adorable otters."""
    messages = {
        "low": f"hello {name}.",
        "medium": f"Hello {name}! 🌊",
        "high": f"HELLO {name.upper()}!!! The otters are SO excited to see you! 🎊"
    }
    for i in range(count):
        click.echo(f"🦦 Otter #{i + 1}: {messages[enthusiasm]}")

if __name__ == "__main__":
    greet_otters()