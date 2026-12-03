
from __future__ import annotations

import argparse
import sys

from dotenv import load_dotenv
from loguru import logger

from src import io_utils, process


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Student Server Status Tracker"
    )
    parser.add_argument("--input", default="data/servers.csv")
    parser.add_argument("--config", default="config.yaml")
    parser.add_argument("--excel", default="")
    return parser.parse_args(argv)


def main(argv=None):
    load_dotenv()
    args = parse_args(argv)

    try:
        config = io_utils.load_config(args.config)
        records = io_utils.read_records(args.input)
        kept = process.filter_records(records)
        summary = process.summarize(kept)

    except (FileNotFoundError, KeyError, ValueError) as error:
        logger.error("{}", error)
        print(f"Error: {error}", file=sys.stderr)
        return 1

    io_utils.render_table(
        kept,
        title=config.get("title", "Server Check Results"),
    )

    print(f"{summary['count']} online server(s) in Asia")

    if args.excel:
        io_utils.save_excel(kept, args.excel)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
