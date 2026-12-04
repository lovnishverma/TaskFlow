"""Custom Flask CLI commands for developer convenience.

Why this file exists:
    Registering commands like `flask seed-db` lets beginners populate demo
    data with a single terminal command without writing ad-hoc Python scripts.
"""

import click
from flask import Flask

from app.extensions import db
from app.utils.seed import seed_sample_tasks


def register_cli_commands(app: Flask) -> None:
    """Attach custom CLI commands to the Flask application."""

    @app.cli.command("seed-db")
    @click.option(
        "--if-empty",
        is_flag=True,
        help="Only insert sample tasks if the tasks table is currently empty.",
    )
    def seed_db_command(if_empty: bool) -> None:
        """Populate the database with sample educational tasks."""
        inserted = seed_sample_tasks(if_empty=if_empty)
        if inserted == 0:
            click.echo("Database already contains tasks; skipping seed.")
        else:
            click.echo(f"Seeded {inserted} sample tasks successfully.")

    @app.cli.command("init-db")
    def init_db_command() -> None:
        """Create database tables directly (useful for quick local experiments)."""
        db.create_all()
        click.echo("Database tables initialized.")
