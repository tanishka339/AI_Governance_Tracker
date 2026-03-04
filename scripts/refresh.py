import os
import yaml
import pandas as pd
import numpy as np
from datetime import datetime
from .preprocess import load_raw_if_exists, basic_clean
from .compute_metrics import add_metrics

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_config():
    with open(os.path.join(ROOT, "config.yaml"), "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def ensure_dirs(paths: dict):
    for k in ["raw", "clean"]:
        os.makedirs(os.path.join(ROOT, paths[k]), exist_ok=True)

def build_synthetic_base(countries, start_year, end_year):
    # TEMP: synthetic numbers so Tableau work can start immediately.
    # We’ll replace each block with real data sources in later levels.
    rows = []
    rng = np.random.default_rng(42)

    for c in countries:
        reg = rng.integers(1, 6)
        inv = rng.uniform(1, 20)
        inc = rng.uniform(0.5, 6)

        gdp = rng.uniform(0.3, 26)   # trillions
        pop = rng.uniform(5, 1400)   # millions

        for y in range(start_year, end_year + 1):
            # trending upward over time
            reg_y = reg + (y - start_year) * rng.uniform(0.2, 0.7)
            inv_y = inv + (y - start_year) * rng.uniform(0.8, 3.5)
            inc_y = inc + (y - start_year) * rng.uniform(0.1, 0.6)

            rows.append({
                "country": c,
                "year": y,
                "regulation_score": round(float(reg_y), 2),
                "ai_investment_billion": round(float(inv_y), 2),
                "incident_severity_score": round(float(inc_y), 2),
                "gdp_trillion": round(float(max(gdp, 0.1)), 2),
                "population_millions": round(float(max(pop, 1)), 1),
            })

    return pd.DataFrame(rows)

def add_metrics(df: pd.DataFrame) -> pd.DataFrame:
    # Innovation Intensity: investment normalized by GDP
    df["innovation_intensity"] = df["ai_investment_billion"] / df["gdp_trillion"]

    # Regulation Intensity: use regulation score as-is (later we’ll make it deeper with policy types)
    df["regulation_intensity"] = df["regulation_score"]

    # Signature metric
    df["aggi"] = df["innovation_intensity"] - df["regulation_intensity"]

    # Helpful for Tableau tooltips / ranking
    df["incident_rate_per_10m"] = (df["incident_severity_score"] / df["population_millions"]) * 10

    return df

def main():
    cfg = load_config()
    paths = cfg["paths"]
    ensure_dirs(paths)

    start_year = int(cfg["project"]["start_year"])
    end_year = int(cfg["project"]["end_year"])
    countries = cfg["countries"]

    # 1) Try raw
    df = load_raw_if_exists(ROOT, paths)

    # 2) If no raw, fallback to synthetic
    if df is None:
        df = build_synthetic_base(countries, start_year, end_year)
    else:
        df = basic_clean(df)

    # 3) Compute metrics
    df = add_metrics(df)

    # 4) Save clean output (data_clean folder)
    out_path = os.path.join(ROOT, paths["output_file"])
    df.to_csv(out_path, index=False)

    # 5) Also export copy for Tableau
    tableau_path = os.path.join(ROOT, "tableau", "ai_governance_tracker_country_year.csv")
    os.makedirs(os.path.dirname(tableau_path), exist_ok=True)
    df.to_csv(tableau_path, index=False)

    print("✅ Refresh complete")
    print("Output:", out_path)
    print("Tableau Export:", tableau_path)
    print("Rows:", len(df))
    print("Updated:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

if __name__ == "__main__":
    main()