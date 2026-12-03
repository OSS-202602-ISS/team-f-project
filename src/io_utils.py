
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
    with open(path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    logger.info("Loaded config from {}", path)
    return config


def read_records(path: str | Path) -> list[dict]:
    """Read the input CSV into a list of dictionaries."""
    frame = pd.read_csv(path)
    records = frame.to_dict(orient="records")
    logger.info("Read {} records from {}", len(records), path)
    return records


def render_table(records: list[dict], title: str) -> None:
    """Print server records as a terminal table."""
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
            str(record["cpu_usage"]),
        )

    console.print(table)


def save_excel(records: list[dict], path: str | Path) -> None:
    """Save records as an Excel file."""
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(records).to_excel(path, index=False)
    logger.info("Saved {} records to {}", len(records), path)
    console.print(f"Saved [bold]{path}[/bold]")
