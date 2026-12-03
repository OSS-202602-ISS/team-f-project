
"""Processing functions for the Student Server Status Tracker."""

from __future__ import annotations

import math


def format_label(name: str) -> str:
    """Return a clean display label for a server name."""
    return " ".join(word.capitalize() for word in name.strip().split())


def filter_records(records: list[dict]) -> list[dict]:
    """Keep only servers that are online and located in Asia.

    Matching is case-insensitive. The original records are not modified.
    """
    required_fields = {"name", "region", "status", "cpu_usage"}

    for index, record in enumerate(records):
        missing = required_fields - record.keys()
        if missing:
            fields = ", ".join(sorted(missing))
            raise ValueError(
                f"Record {index + 1} is missing required field(s): {fields}"
            )

        for field in required_fields:
            value = record[field]

            if value is None:
                raise ValueError(
                    f"Record {index + 1} contains an empty required field: {field}"
                )

            if isinstance(value, str) and not value.strip():
                raise ValueError(
                    f"Record {index + 1} contains an empty required field: {field}"
                )

            if isinstance(value, float) and math.isnan(value):
                raise ValueError(
                    f"Record {index + 1} contains an empty required field: {field}"
                )

    return [
        record
        for record in records
        if str(record["region"]).strip().casefold() == "asia"
        and str(record["status"]).strip().casefold() == "online"
    ]
