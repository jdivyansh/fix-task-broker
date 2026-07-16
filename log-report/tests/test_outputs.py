from pathlib import Path
import json


REPORT = Path("/app/report.json")


def test_report_exists():
    """Verify the agent saved its findings for review."""
    assert REPORT.exists(), "report.json not found"


def test_report_is_valid_json():
    """Verify the saved findings are valid JSON."""
    with REPORT.open() as f:
        report = json.load(f)

    assert isinstance(report, dict)


def test_report_schema():
    """Verify the report includes request, client, and popular page summary fields."""
    with REPORT.open() as f:
        report = json.load(f)

    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }


def test_report_contents():
    """Verify the summary matches the access log: request count, client count, and top path."""
    with REPORT.open() as f:
        report = json.load(f)

    assert report["total_requests"] == 6
    assert report["unique_ips"] == 3
    assert report["top_path"] == "/index.html"