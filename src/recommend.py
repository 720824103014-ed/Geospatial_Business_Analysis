"""Expansion recommendation engine: weighted scoring model + Top 10 ranking."""
import pandas as pd, numpy as np, os

WEIGHTS = {
    "Demand_Score": 0.30,
    "Population": 0.20,
    "Low_Competition": 0.20,   # 1 - normalized competitors
    "Growth_Rate": 0.15,
    "Store_Gap": 0.15,         # demand vs stores gap
}

def _norm(s: pd.Series) -> pd.Series:
    rng = s.max() - s.min()
    return (s - s.min()) / rng if rng else pd.Series(0, index=s.index)

def score(df: pd.DataFrame) -> pd.DataFrame:
    d = df.copy()
    d["n_demand"] = _norm(d["Demand_Score"])
    d["n_pop"] = _norm(d["Population"])
    d["n_low_comp"] = 1 - _norm(d["Competitor_Count"])
    d["n_growth"] = _norm(d["Growth_Rate"])
    d["n_gap"] = _norm(d["Demand_Score"] / (d["Existing_Store_Count"] + 1))
    d["Expansion_Score"] = (
        WEIGHTS["Demand_Score"] * d["n_demand"]
        + WEIGHTS["Population"] * d["n_pop"]
        + WEIGHTS["Low_Competition"] * d["n_low_comp"]
        + WEIGHTS["Growth_Rate"] * d["n_growth"]
        + WEIGHTS["Store_Gap"] * d["n_gap"]
    ) * 100
    return d.sort_values("Expansion_Score", ascending=False)

def top_n(df: pd.DataFrame, n: int = 10) -> pd.DataFrame:
    cols = ["City","State","Region","Population","Demand_Score",
            "Existing_Store_Count","Competitor_Count","Growth_Rate","Expansion_Score"]
    return score(df).drop_duplicates(subset=["City","State"]).head(n)[cols]

if __name__ == "__main__":
    base = os.path.dirname(__file__)
    df = pd.read_csv(f"{base}/../data/business_sales_clean.csv")
    top = top_n(df, 10)
    out = f"{base}/../outputs/top10_expansion.csv"
    top.to_csv(out, index=False)
    print(top.to_string(index=False))
    print(f"\nSaved -> {out}")
