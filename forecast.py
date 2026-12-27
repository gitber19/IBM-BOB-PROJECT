# forecast.py
# Garage Forecast: predicts how many cars will hit the service flag in each of the next 12 weeks,
# so a garage can plan mechanics and parts ahead of demand.
# It reuses the real KM-Waechter rule (km_wachter.needs_service, 15000 km interval, 80% flag).

import csv
from math import ceil

from km_wachter import SERVICE_INTERVAL_KM, WARN_AT_PERCENT, needs_service

HISTORY_FILE = "fleet_history.csv"
WEEKS = 12


def load_cars(path: str = HISTORY_FILE) -> list[dict]:
    """Read the fleet history and keep what the forecast needs for each car."""
    with open(path, newline="", encoding="utf-8") as f:
        return [
            {
                "id": row["car_id"],
                "km_since_service": int(row["km_since_service"]),
                "avg_daily_km": int(row["avg_daily_km"]),
            }
            for row in csv.DictReader(f)
        ]


def due_week(car: dict) -> int | None:
    """Return the week the car reaches the service flag: 0 = already flagged, None = beyond WEEKS."""
    as_reading = {"id": car["id"], "odometer": car["km_since_service"], "last_service_km": 0}
    if needs_service(as_reading):
        return 0
    flag_km = SERVICE_INTERVAL_KM * WARN_AT_PERCENT / 100
    days = (flag_km - car["km_since_service"]) / car["avg_daily_km"]
    week = ceil(days / 7)
    return week if week <= WEEKS else None


def forecast(cars: list[dict]) -> dict[int, list[str]]:
    """Return car ids per week (0 = due now, 1..WEEKS = due that week); later cars are left out."""
    weeks: dict[int, list[str]] = {w: [] for w in range(WEEKS + 1)}
    for car in cars:
        week = due_week(car)
        if week is not None:
            weeks[week].append(car["id"])
    return weeks


def main() -> None:
    """Print the 12-week demand as a text bar chart."""
    cars = load_cars()
    weeks = forecast(cars)
    print(f"Garage Forecast: {len(cars)} cars, flag at {WARN_AT_PERCENT}% of {SERVICE_INTERVAL_KM} km")
    for week, ids in weeks.items():
        label = "Due now" if week == 0 else f"Week {week:>2}"
        print(f"{label:>8} | {'#' * len(ids):<20} {len(ids)}")
    later = len(cars) - sum(len(ids) for ids in weeks.values())
    print(f"{'Later':>8} | {later} cars are more than {WEEKS} weeks away")


if __name__ == "__main__":
    main()
