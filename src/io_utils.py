
"""Input and output helpers for the Student Server Status Tracker."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import yaml
from loguru import logger
from rich.console import Console
from rich.table import Table

console = Console()


def load_config(path: str | Path) -> dict:
    """Read config.yaml into a plain dictionary."""
    with open(path, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    if not isinstance(config, dict):
        raise ValueError("Configuration file must contain a YAML dictionary.")

    logger.info("Loaded config from {}", path)
    return config


def read_records(path: str | Path) -> list[dict]:
    """Read the input CSV into a list of dictionaries."""
    frame = pd.read_csv(path)

    required_columns = {"name", "region", "status", "cpu_usage"}
    missing = required_columns - set(frame.columns)

    if missing:
        fields = ", ".join(sorted(missing))
        raise ValueError(f"CSV is missing required column(s): {fields}")

    records = frame.to_dict(orient="records")
    logger.info("Read {} records from {}", len(records), path)
    return records


def render_table(records: list[dict], title: str) -> None:
    """Print server information in a terminal table."""
    table = Table(title=title)
    table.add_column("Name")
    table.add_column("Region")
    table.add_column("Status")
    table.add_column("CPU Usage", justify="right")

    for record in records:
        table.add_row(
            str(record["name"]),
            str(record["region"]),
            str(record["status"]),
            f"{record['cpu_usage']}%",
        )

    console.print(table)


def save_excel(records: list[dict], path: str | Path) -> None:
    """Save filtered server records as an Excel file."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(
        records,
        columns=["name", "region", "status", "cpu_usage"],
    ).to_excel(path, index=False)

    logger.info("Saved {} records to {}", len(records), path)
    console.print(f"Saved [bold]{path}[/bold]")
