# forecast_page.py
# Builds forecast.html, a one-page Garage Forecast chart, from the real forecast and opens it.
# Run:  python forecast_page.py

import json
import webbrowser
from pathlib import Path

from forecast import WEEKS, forecast, load_cars
from km_wachter import SERVICE_INTERVAL_KM, WARN_AT_PERCENT

OUTPUT_FILE = Path("forecast.html")

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Garage Forecast</title>
<style>
  body { font-family: system-ui, sans-serif; max-width: 860px; margin: 2rem auto; padding: 0 1rem; color: #1b1f24; }
  h1 { margin-bottom: 0; }
  .sub { color: #5a6570; margin-top: .25rem; }
  .headline { background: #fff4e5; border-left: 5px solid #f08c00; padding: .8rem 1rem; margin: 1.2rem 0; font-size: 1.15rem; }
  .row { display: flex; align-items: center; margin: 6px 0; }
  .label { width: 70px; text-align: right; padding-right: 10px; color: #5a6570; }
  .bar { height: 26px; background: #1c7ed6; border-radius: 3px; min-width: 2px; }
  .bar.now { background: #e03131; }
  .bar.peak { background: #f08c00; }
  .count { padding-left: 8px; font-weight: 600; }
  .note { color: #5a6570; font-size: .9rem; margin-top: 1.5rem; }
</style>
</head>
<body>
<h1>Garage Forecast</h1>
<p class="sub">When will each car reach the service flag? Fictional Vossberg Mobility fleet, __CARS__ cars.</p>
<div class="headline" id="headline"></div>
<div id="chart"></div>
<p class="note">Rule used: a car is flagged at __WARN__% of its __INTERVAL__ km service interval (the real KM-W&auml;chter rule).
Each car is projected forward at its own average daily distance.</p>
<script>
const DATA = __DATA__;
const rows = DATA.weeks.map((ids, week) => ({ week, count: ids.length }));
const peak = rows.filter(r => r.week > 0).reduce((a, b) => b.count > a.count ? b : a);
const max = Math.max(...rows.map(r => r.count));
document.getElementById("headline").textContent =
  `${rows[0].count} cars are already flagged. Busiest upcoming week: week ${peak.week} with ${peak.count} services.`;
document.getElementById("chart").innerHTML = rows.map(r => {
  const cls = r.week === 0 ? "now" : (r.week === peak.week ? "peak" : "");
  const label = r.week === 0 ? "Due now" : `Week ${r.week}`;
  return `<div class="row"><div class="label">${label}</div>` +
         `<div class="bar ${cls}" style="width:${r.count / max * 70}%"></div>` +
         `<div class="count">${r.count}</div></div>`;
}).join("");
</script>
</body>
</html>
"""


def build_page() -> str:
    """Return the page HTML with the real forecast embedded."""
    cars = load_cars()
    weeks = forecast(cars)
    data = {"weeks": [weeks[w] for w in range(WEEKS + 1)]}
    return (
        PAGE.replace("__DATA__", json.dumps(data))
        .replace("__CARS__", str(len(cars)))
        .replace("__WARN__", str(WARN_AT_PERCENT))
        .replace("__INTERVAL__", str(SERVICE_INTERVAL_KM))
    )


def main() -> None:
    """Write forecast.html and open it in the default browser."""
    OUTPUT_FILE.write_text(build_page(), encoding="utf-8")
    print(f"Wrote {OUTPUT_FILE.resolve()}")
    webbrowser.open(OUTPUT_FILE.resolve().as_uri())


if __name__ == "__main__":
    main()
