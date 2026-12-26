import pytest
from checks import DiskSpaceCheck, FolderSizeCheck
import main
from unittest.mock import patch
import requests
from checks import WebsiteCheck

# TEST 1: Disk Space Threshold
@pytest.mark.parametrize(
    "free_space, expected_status",
    [
        (30, "OK"),
        (15, "WARN"),
        (5, "FAIL")
    ]
)
def test_disk_space_threshold(free_space, expected_status):

    total = 100
    used = total - free_space
    free = free_space

    with pytest.MonkeyPatch.context() as mp:

        mp.setattr(
            "checks.shutil.disk_usage",
            lambda path: (total, used, free)
        )

        check = DiskSpaceCheck(
            path="D:\\",
            min_free_percent=20,
            fail_free_percent=10
        )

        result = check.run()

        assert result["status"] == expected_status


# TEST 2: Folder Size Threshold
@pytest.mark.parametrize(
    "folder_size_mb, expected_status",
    [
        (100, "OK"),
        (500, "WARN"),
        (1000, "FAIL")
    ]
)
def test_folder_size_threshold(folder_size_mb, expected_status):

    with pytest.MonkeyPatch.context() as mp:

        mp.setattr(
            "checks.os.walk",
            lambda path: [
                ("test_folder", [], ["test_file.txt"])
            ]
        )

        mp.setattr(
            "checks.os.path.getsize",
            lambda path: folder_size_mb * 1024 * 1024
        )

        check = FolderSizeCheck(
            path="test_folder",
            max_folder_mb=500,
            fail_folder_mb=1000
        )

        result = check.run()

        assert result["status"] == expected_status
# TEST 3: Consecutive Failure Alert
def test_alert_after_two_consecutive_failures(monkeypatch):

    logged_messages = []

    # Prevent the test from writing to the actual alerts.log file
    monkeypatch.setattr(
        main,
        "log_alert",
        lambda message: logged_messages.append(message)
    )

    failure_counts = {}
    alerted_checks = set()

    failed_result = {
        "name": "Website Check",
        "url": "https://example.invalid",
        "status": "FAIL"
    }

    # First failure: no alert
    main.check_alerts(
        [failed_result],
        failure_counts,
        alerted_checks
    )

    assert len(logged_messages) == 0

    # Second consecutive failure: alert should trigger
    main.check_alerts(
        [failed_result],
        failure_counts,
        alerted_checks
    )

    assert len(logged_messages) == 1
    assert "ALERT" in logged_messages[0]

    # Third failure: no duplicate alert
    main.check_alerts(
        [failed_result],
        failure_counts,
        alerted_checks
    )

    assert len(logged_messages) == 1

    # Recovery: check becomes OK
    recovered_result = {
        "name": "Website Check",
        "url": "https://example.invalid",
        "status": "OK"
    }

    main.check_alerts(
        [recovered_result],
        failure_counts,
        alerted_checks
    )

    assert len(logged_messages) == 2
    assert "RECOVERED" in logged_messages[1]
# TEST 4: Uptime Report Mathematics
def test_uptime_report_calculations():

    rows = [
        {
            "url": "https://example.com",
            "status_code": "200",
            "response_ms": "100"
        },
        {
            "url": "https://example.com",
            "status_code": "500",
            "response_ms": "300"
        },
        {
            "url": "https://example.com",
            "status_code": "200",
            "response_ms": "200"
        }
    ]

    result = main.calculate_uptime_statistics(rows)

    website = result["https://example.com"]

    assert website["uptime_percent"] == pytest.approx(66.67, abs=0.01)
    assert website["average_response_ms"] == pytest.approx(200)
    assert website["total_checks"] == 3
# TEST 5: Website Connection Failure
@patch("checks.requests.get")
def test_website_connection_failure(mock_get):

    mock_get.side_effect = requests.exceptions.ConnectionError(
        "Network unavailable"
    )

    check = WebsiteCheck(
        url="https://example.invalid",
        slow_response_ms=1000
    )

    result = check.run()

    assert result["status"] == "FAIL"
    assert result["status_code"] is None
    assert "Connection failed" in result["detail"]

    mock_get.assert_called_once_with(
        "https://example.invalid",
        timeout=5
    )