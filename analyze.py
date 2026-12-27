# analyze.py
# Summary: km_since_service, avg_daily_km and load_factor separate cars that broke down from those
# that did not (correlations about 0.40, 0.25, 0.22); odometer_km and age_years do not (about 0.00).
# So the risk score uses only those three, weighted by how strongly each one tracks breakdowns.

import pandas as pd

HISTORY_FILE = "fleet_history.csv"
RISK_COLUMNS = ["km_since_service", "avg_daily_km", "load_factor"]
TOP_N = 15


def risk_scores(df: pd.DataFrame) -> pd.DataFrame:
    """Return the cars with a 0-100 risk score, highest risk first."""
    weights = df[RISK_COLUMNS].corrwith(df["broke_down"]).abs()
    weights = weights / weights.sum()
    low, high = df[RISK_COLUMNS].min(), df[RISK_COLUMNS].max()
    scaled = (df[RISK_COLUMNS] - low) / (high - low)
    ranked = df[["car_id", *RISK_COLUMNS, "broke_down"]].copy()
    ranked["risk_score"] = (scaled * weights).sum(axis=1) * 100
    return ranked.sort_values("risk_score", ascending=False).reset_index(drop=True)


def main() -> None:
    """Print the factor strengths and the highest-risk cars."""
    df = pd.read_csv(HISTORY_FILE)
    print("Correlation with broke_down:")
    print(df.drop(columns="car_id").corr()["broke_down"].drop("broke_down").round(3).to_string())
    ranked = risk_scores(df)
    print(f"\nTop {TOP_N} cars by breakdown risk (0-100):")
    print(ranked.head(TOP_N).round({"risk_score": 1, "load_factor": 2}).to_string(index=False))


if __name__ == "__main__":
    main()
