
from src.process import filter_records, format_label, summarize

SAMPLE = [
    {"name": "Asia-Disk", "region": "Asia", "status": "online", "cpu_usage": 45},
    {"name": "Asia-Memory", "region": "Asia", "status": "online", "cpu_usage": 62},
    {"name": "Asia-Network", "region": "Asia", "status": "offline", "cpu_usage": 30},
    {"name": "Asia-Backup", "region": "Asia", "status": "online", "cpu_usage": 75},
    {"name": "Europe-CPU", "region": "Europe", "status": "online", "cpu_usage": 55},
]


def test_format_label():
    assert format_label("  disk usage ") == "Disk Usage"


def test_filter_records_keeps_only_online_asia_servers():
    kept = filter_records(SAMPLE)
    assert [record["name"] for record in kept] == [
        "Asia-Disk",
        "Asia-Memory",
        "Asia-Backup",
    ]
    assert len(SAMPLE) == 5


def test_summarize_counts_records():
    assert summarize(SAMPLE)["count"] == 5
    assert summarize([]) == {"count": 0}
