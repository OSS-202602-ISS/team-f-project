
"""The one file your team is expected to change first.

This module holds the processing step of the tool.
"""

from __future__ import annotations


def format_label(name: str) -> str:
    """Format names while preserving existing uppercase acronyms."""
    formatted_words = []

    for word in name.strip().split():
        parts = word.split("-")
        formatted_parts = [
            part if part.isupper() else part.capitalize()
            for part in parts
        ]
        formatted_words.append("-".join(formatted_parts))

    return " ".join(formatted_words)


def filter_records(records: list[dict], min_score: int) -> list[dict]:
    """Keep only records whose score is greater than or equal to min_score."""
    return [r for r in records if r["score"] >= min_score]


def summarize(records: list[dict]) -> dict:
    """Summarize the filtered records."""
    if not records:
        return {
            "count": 0,
            "highest": None,
            "average": 0.0,
        }

    highest = max(records, key=lambda r: r["score"])
    average = round(sum(r["score"] for r in records) / len(records), 1)

    return {
        "count": len(records),
        "highest": highest,
        "average": average,
    }
