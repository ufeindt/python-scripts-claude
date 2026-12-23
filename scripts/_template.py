#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "typer>=0.15",
# ]
# ///
"""Template for a self-contained script. Copy this file to start a new one."""

from typing import Annotated

import typer

app = typer.Typer(add_completion=False)


@app.command()
def main(
    name: Annotated[str, typer.Argument(help="Who to greet.")],
    shout: Annotated[bool, typer.Option("--shout", "-s", help="Uppercase the output.")] = False,
) -> None:
    """Greet NAME."""
    message = f"Hello, {name}!"
    typer.echo(message.upper() if shout else message)


if __name__ == "__main__":
    app()
