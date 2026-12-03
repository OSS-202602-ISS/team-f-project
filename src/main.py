
"""Entry point for the Student Server Status Tracker.

Run with:
    python -m src.main
    python -m src.main --input data/sample_input.csv
    python -m src.main --excel output/servers.xlsx
"""

from __future__ import annotations

import argparse
import sys

from dotenv import load_dotenv
from loguru import logger

from src import io_utils, process


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Student Server Status Tracker"
    )
    parser.add_argument(
        "--input",
        default="data/servers.csv",
        help="input CSV file",
    )
    parser.add_argument(
        "--config",
        default="config.yaml",
        help="YAML config file",
    )
    parser.add_argument(
        "--excel",
        default="",
        help="optional .xlsx output path",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    load_dotenv()
    args = parse_args(argv)

    try:
        config = io_utils.load_config(args.config)
        records = io_utils.read_records(args.input)
        kept = process.filter_records(records)

    except (FileNotFoundError, KeyError, ValueError) as error:
        logger.error("{}", error)
        print(f"Error: {error}", file=sys.stderr)
        return 1

    title = config.get("title", "Student Server Status Tracker")

    io_utils.render_table(kept, title=title)

    print(f"{len(kept)} online server(s) found in Asia.")

    if not kept:
        print("No matching servers were found.")

    if args.excel:
        io_utils.save_excel(kept, args.excel)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
