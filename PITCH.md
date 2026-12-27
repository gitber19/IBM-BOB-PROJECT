# Garage Forecast

**Know which week your workshop will be busy, before the cars show up.**

Garage Forecast turns the KM-Wächter service rule (a car is flagged at 80% of its 15,000 km interval) into a 12-week demand forecast. Each car is projected forward at its own daily distance, and the page shows how many services land in each week and how many mechanics that takes.

## Who it is for
- **Workshop and garage managers** who schedule mechanics and order parts.
- **Fleet operators** (rental, leasing, corporate fleets) who want to send cars in before they are overdue.
- **Fleet-software teams** who want a planning view on top of the data they already collect.

## What it is worth to them
- **Staffing:** you see the busy weeks ahead of time, so you can book mechanics for week 6 instead of finding out in week 6.
- **Fewer surprises:** cars that are already flagged show up as a separate "Due now" bar, so overdue work is not hidden inside a nightly text report.
- **Better parts planning:** the click-through list shows exactly which cars are due in a given week.
- **Cheap to adopt:** it runs on the fleet data a company already has (kilometres since service and average daily distance), with no new hardware and no install.

## What it shows on the sample fleet (fictional, 120 cars)
- 32 cars are already flagged.
- The busiest upcoming weeks are 6 and 8, with 11 services each.
- At 5 services per mechanic per week, week 6 needs 3 mechanics.
- 8 cars are more than 12 weeks away from the flag.

## Honest limits of this first version
- Each car is counted once: after its service it is not projected into a second cycle.
- It assumes every car keeps driving at its recorded average daily distance.
- "Services per mechanic per week" is an adjustable assumption, not measured data.
- The fleet data is fictional and the model has not been checked against real workshop records.

## Run it
```
python forecast.py        # text chart
python forecast_page.py   # builds forecast.html and opens it in your browser
```
