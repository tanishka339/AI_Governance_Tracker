import os
import pandas as pd

def load_raw_if_exists(root: str, paths: dict) -> pd.DataFrame | None:
    """
    If a raw input file exists, load it. Otherwise return None.
    """
    raw_path = os.path.join(root, paths.get("raw_file", ""))
    if raw_path and os.path.exists(raw_path):
        df = pd.read_csv(raw_path)
        return df
    return None

def basic_clean(df: pd.DataFrame) -> pd.DataFrame:
    """
    Standardize column names + types.
    Keeps this light so Tableau never breaks.
    """
    df = df.copy()
    df.columns = [c.strip().lower() for c in df.columns]

    # Force expected columns if present
    if "country" in df.columns:
        df["country"] = df["country"].astype(str).str.strip()

    if "year" in df.columns:
        df["year"] = pd.to_numeric(df["year"], errors="coerce").astype("Int64")

    return df