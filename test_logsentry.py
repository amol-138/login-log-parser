import pytest
from datetime import datetime, timedelta
from logsentry import detect_suspicious_ips
def test_detect_suspicious_ip():
    failed_logins = []

    for i in range(5):
        failed_logins.append({
            "ip": "192.168.1.200",
            "datetime": datetime(2026, 12, 3, 8, 40, 0) + timedelta(seconds=i * 20)
        })

    result = detect_suspicious_ips(failed_logins)

    assert "192.168.1.200" in result
def test_normal_logins_not_suspicious():
    failed_logins = []

    for i in range(5):
        failed_logins.append({
            "ip": "192.168.1.150",
            "datetime": datetime(2026, 12, 3, 8, 0, 0) + timedelta(minutes=i * 15)
        })

    result = detect_suspicious_ips(failed_logins)

    assert "192.168.1.150" not in result
def test_empty_failed_logins():
    result = detect_suspicious_ips([])

    assert result == []