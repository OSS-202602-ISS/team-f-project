
"""Processing functions for the Student Server Status Tracker."""

from __future__ import annotations


def format_label(name: str) -> str:
    """Return a display label for a server name."""
    return " ".join(word.capitalize() for word in name.strip().split())


def filter_records(records: list[dict]) -> list[dict]:
    """Keep only online servers in the Asia region."""
    return [
        record
        for record in records
        if record["region"].strip().lower() == "asia"
        and record["status"].strip().lower() == "online"
    ]


def summarize(records: list[dict]) -> dict:
    """Summarize the filtered server records."""
    return {
        "count": len(records),
    }
