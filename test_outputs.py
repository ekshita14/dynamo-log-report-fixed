import json


def test_total_requests():
    """Success criterion 1: total_requests is the total number of requests in the access log."""
    with open("/app/report.json") as f:
        report = json.load(f)

    assert report["total_requests"] == 6


def test_unique_ips():
    """Success criterion 2: unique_ips is the number of unique client IP addresses."""
    with open("/app/report.json") as f:
        report = json.load(f)

    assert report["unique_ips"] == 3


def test_top_path():
    """Success criterion 3: top_path is the URL path with the highest request count."""
    with open("/app/report.json") as f:
        report = json.load(f)

    assert report["top_path"] == "/index.html"
