# test_forecast.py
from forecast import due_week


def test_due_week_uses_the_80_percent_flag():
    # 12,000 km is exactly the 80% flag: due now.
    assert due_week({"id": "A", "km_since_service": 12000, "avg_daily_km": 100}) == 0
    # 84 km short of the flag at 12 km/day is 7 days away: week 1.
    assert due_week({"id": "B", "km_since_service": 11916, "avg_daily_km": 12}) == 1
    # 12,000 km away at 100 km/day is 120 days: beyond the 12-week horizon.
    assert due_week({"id": "C", "km_since_service": 0, "avg_daily_km": 100}) is None
