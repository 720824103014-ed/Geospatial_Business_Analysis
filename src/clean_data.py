"""Clean the raw business dataset: missing values, dupes, outliers, validation."""
import pandas as pd, numpy as np, os

def clean(df: pd.DataFrame) -> pd.DataFrame:
    df = df.drop_duplicates().copy()
    # standardize text
    for col in ["City", "State", "Region"]:
        df[col] = df[col].astype(str).str.strip().str.title()
    df["State"] = df["State"].str.upper()
    # validate coordinates
    df = df[df["Latitude"].between(-90, 90) & df["Longitude"].between(-180, 180)]
    # impute numeric
    for col in ["Sales_Amount", "Growth_Rate", "Revenue"]:
        df[col] = df[col].fillna(df[col].median())
    # outlier clip using IQR for Sales
    q1, q3 = df["Sales_Amount"].quantile([0.25, 0.75])
    iqr = q3 - q1
    cap = q3 + 3 * iqr
    df["Sales_Amount"] = df["Sales_Amount"].clip(upper=cap)
    return df.reset_index(drop=True)

if __name__ == "__main__":
    base = os.path.join(os.path.dirname(__file__), "..", "data")
    raw = pd.read_csv(os.path.join(base, "business_sales_raw.csv"))
    cleaned = clean(raw)
    cleaned.to_csv(os.path.join(base, "business_sales_clean.csv"), index=False)
    print(f"Cleaned: {len(raw)} -> {len(cleaned)} rows")
