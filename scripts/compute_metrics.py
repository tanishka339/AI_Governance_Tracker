import pandas as pd
import numpy as np

def add_metrics(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Safety: avoid divide-by-zero
    df["gdp_trillion"] = df["gdp_trillion"].replace(0, np.nan)

    # Innovation Intensity: investment normalized by GDP
    df["innovation_intensity"] = df["ai_investment_billion"] / df["gdp_trillion"]

    # Regulation Intensity: proxy from regulation_score
    df["regulation_intensity"] = df["regulation_score"]

    # Prototype composite index (MVP)
    df["aggi"] = df["innovation_intensity"] - df["regulation_intensity"]

    # Exposure scaled per 10M (population in millions)
    df["incident_rate_per_10m"] = (df["incident_severity_score"] / df["population_millions"]) * 10

    return df