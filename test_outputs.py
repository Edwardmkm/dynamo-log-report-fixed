"""
Success Criterion 1: The report contains the correct total number of requests.
Success Criterion 2: The report contains the correct number of unique IPs.
Success Criterion 3: The report identifies the correct top requested path.
"""

import json
import pytest

EXPECTED_TOTAL_REQUESTS = 10
EXPECTED_UNIQUE_IPS = 4
EXPECTED_TOP_PATH = "/index.html"

def load_report():
    with open("/workspace/report.json") as f:
        return json.load(f)

def test_total_requests():
    """Verifies Success Criterion 1: correct total request count."""
    report = load_report()
    assert report["total_requests"] == EXPECTED_TOTAL_REQUESTS

def test_unique_ips():
    """Verifies Success Criterion 2: correct unique IP count."""
    report = load_report()
    assert report["unique_ips"] == EXPECTED_UNIQUE_IPS

def test_top_path():
    """Verifies Success Criterion 3: correct top requested path."""
    report = load_report()
    assert report["top_path"] == EXPECTED_TOP_PATH
