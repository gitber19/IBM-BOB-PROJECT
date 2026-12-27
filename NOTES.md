# What I checked, and what the agent got wrong

## Bugs fixed
- `wear_percent` used floor division (`//`), so a car at 14,900 of 15,000 km read 0% wear and was never flagged. It now returns a real percentage (99.3%).
- A missing `last_service_km` was treated as 0, so a car with no reading looked fully worn and was flagged. `needs_service` now returns False for it.
- `car_wear` crashed with a `KeyError` on a car with no reading, and the fleet average used `//`, so it was floored. `car_wear` now returns None for such cars, and the average uses true division over the cars that have a reading.
- `MILES_PER_KM` was 1.609, which is km per mile, so 100 km printed as 160.9 miles. It is now 0.621371 (about 62.1 miles). A test in `test_fleet_utils.py` guards it.
- The 15000 km interval, the 80% threshold and `settings.cfg` were not changed.

## What the agent got wrong that I caught
I asked it to tell me what it found in the helper modules BEFORE it fixed anything. It listed the inverted `MILES_PER_KM` and then fixed it in the same turn, without waiting for me to decide. The fix was correct, but it ignored the order I set.

## What I checked before I accepted its work
I ran `pytest` and `python verify.py` and read the output, not the agent's summary. I confirmed the 12,000 km boundary is flagged and 11,999 km is not, and that `SERVICE_INTERVAL_KM` and `WARN_AT_PERCENT` still read 15000 and 80.

## What the data actually said
Total mileage and age look like the obvious causes of breakdowns, but they are not. `odometer_km` (correlation 0.002) and `age_years` (-0.001) are the same for cars that broke down and cars that did not. What does separate them is `km_since_service` (0.40), `avg_daily_km` (0.25) and `load_factor` (0.22): cars that broke down were further past their last service and were driven harder and heavier. `analyze.py` therefore ignores odometer and age and scores risk from those three columns only, weighted by correlation. This is 120 cars, so it is a strong hint, not proof.
