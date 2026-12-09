
"""Main entry point for the Student Server Status Tracker."""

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
        help="input server CSV file",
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
        filtered = process.filter_servers(records)

    except NotImplementedError as error:
        logger.error("{}", error)
        print(
            "A required processing function is not implemented yet.",
            file=sys.stderr,
        )
        return 1

    except (FileNotFoundError, KeyError, ValueError) as error:
        logger.error("{}", error)
        print(f"Error: {error}", file=sys.stderr)
        return 1

    logger.info(
        "Found {} online servers in Asia out of {} records",
        len(filtered),
        len(records),
    )

    io_utils.render_table(
        filtered,
        title=config.get("title", "Asia Online Servers"),
    )

    if args.excel:
        io_utils.save_excel(filtered, args.excel)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
