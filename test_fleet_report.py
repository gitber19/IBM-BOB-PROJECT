# test_fleet_report.py
import pytest

from fleet_report import fleet_summary

SAMPLE = [
    {"id": "VOS-4471", "odometer": 14900, "last_service_km": 0},
    {"id": "VOS-2210", "odometer": 48400, "last_service_km": 45000},
]


def test_summary_counts_due_cars():
    # Only VOS-4471 is nearly worn, so exactly one car is due.
    assert fleet_summary(SAMPLE)["due"] == 1


def test_summary_average_wear_is_not_floored():
    # 14,900 km -> 99.33%, 3,400 km -> 22.67%; the average is 61.0, not a whole-number floor.
    assert fleet_summary(SAMPLE)["average_wear"] == pytest.approx(61.0)


def test_summary_does_not_crash_without_last_service_reading():
    # VOS-7788 has no "last_service_km" (see fleet_sample.json). It must not crash the report,
    # must not be flagged, and must not drag the average wear down.
    fleet = SAMPLE + [{"id": "VOS-7788", "odometer": 92000}]
    summary = fleet_summary(fleet)
    assert summary["count"] == 3
    assert summary["due"] == 1
    assert summary["average_wear"] == pytest.approx(61.0)
