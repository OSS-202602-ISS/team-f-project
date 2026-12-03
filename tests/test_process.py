
"""Tests for the Student Server Status Tracker."""

import pytest

from src.process import filter_records, format_label


SAMPLE = [
    {"name": "disk", "region": "Asia", "status": "online", "cpu_usage": 45},
    {"name": "memory", "region": "Asia", "status": "offline", "cpu_usage": 80},
    {"name": "network", "region": "Asia", "status": "online", "cpu_usage": 65},
    {"name": "backup", "region": "Europe", "status": "online", "cpu_usage": 30},
    {"name": "cpu", "region": "Asia", "status": "online", "cpu_usage": 90},
]


def test_format_label():
    assert format_label("  disk usage ") == "Disk Usage"


def test_filter_keeps_only_online_asia_servers():
    kept = filter_records(SAMPLE)

    assert [record["name"] for record in kept] == [
        "disk",
        "network",
        "cpu",
    ]


def test_filter_does_not_modify_original_records():
    original = [record.copy() for record in SAMPLE]

    filter_records(SAMPLE)

    assert SAMPLE == original


def test_filter_is_case_insensitive():
    records = [
        {
            "name": "server",
            "region": "aSiA",
            "status": "ONLINE",
            "cpu_usage": 50,
        }
    ]

    assert len(filter_records(records)) == 1


def test_filter_returns_empty_list_when_no_server_matches():
    records = [
        {
            "name": "server",
            "region": "Europe",
            "status": "online",
            "cpu_usage": 50,
        }
    ]

    assert filter_records(records) == []


def test_filter_rejects_missing_required_fields():
    records = [
        {"name": "server", "region": "Asia", "status": "online"}
    ]

    with pytest.raises(ValueError, match="cpu_usage"):
        filter_records(records)


@pytest.mark.parametrize("empty_value", [None, "", "   ", float("nan")])
def test_filter_rejects_empty_required_values(empty_value):
    records = [
        {
            "name": "server",
            "region": empty_value,
            "status": "online",
            "cpu_usage": 50,
        }
    ]

    with pytest.raises(ValueError, match="empty required field"):
        filter_records(records)


def test_filter_handles_empty_input():
    assert filter_records([]) == []
