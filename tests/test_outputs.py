import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    with REPORT.open() as f:
        return json.load(f)


def test_report_exists_and_is_valid_json():
    """Criterion 1: /app/report.json exists and is a valid JSON object with exactly the keys total_requests, unique_ips, top_path."""
    assert REPORT.exists(), "no /app/report.json found"
    data = _load()
    assert isinstance(data, dict), "report must be a JSON object"
    assert set(data.keys()) == {"total_requests", "unique_ips", "top_path"}, (
        "report must contain exactly the keys total_requests, unique_ips, top_path"
    )


def test_total_requests():
    """Criterion 2: total_requests equals the number of non-empty lines in /app/access.log (6)."""
    data = _load()
    assert data["total_requests"] == 6, f"expected total_requests == 6, got {data['total_requests']!r}"


def test_unique_ips():
    """Criterion 3: unique_ips equals the number of distinct client IPs in the log (3)."""
    data = _load()
    assert data["unique_ips"] == 3, f"expected unique_ips == 3, got {data['unique_ips']!r}"


def test_top_path():
    """Criterion 4: top_path is the most frequently requested path ("/index.html")."""
    data = _load()
    assert data["top_path"] == "/index.html", f"expected top_path == '/index.html', got {data['top_path']!r}"