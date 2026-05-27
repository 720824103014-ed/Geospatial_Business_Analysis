"""ML: sales regression + K-Means hotspot clustering."""
import pandas as pd, numpy as np, os, json
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

FEATURES = ["Population","Number_of_Customers","Existing_Store_Count",
            "Competitor_Count","Demand_Score","Growth_Rate"]

def train_sales_model(df: pd.DataFrame) -> dict:
    X, y = df[FEATURES], df["Sales_Amount"]
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestRegressor(n_estimators=200, random_state=42).fit(Xtr, ytr)
    pred = model.predict(Xte)
    return {
        "mae": float(mean_absolute_error(yte, pred)),
        "r2": float(r2_score(yte, pred)),
        "feature_importance": dict(zip(FEATURES, map(float, model.feature_importances_))),
    }

def cluster_hotspots(df: pd.DataFrame, k: int = 5) -> pd.DataFrame:
    feats = df[["Latitude","Longitude","Sales_Amount","Demand_Score"]]
    scaled = StandardScaler().fit_transform(feats)
    df = df.copy()
    df["Cluster"] = KMeans(n_clusters=k, n_init=10, random_state=42).fit_predict(scaled)
    return df

if __name__ == "__main__":
    base = os.path.dirname(__file__)
    df = pd.read_csv(f"{base}/../data/business_sales_clean.csv")
    metrics = train_sales_model(df)
    with open(f"{base}/../outputs/model_metrics.json", "w") as f:
        json.dump(metrics, f, indent=2)
    clustered = cluster_hotspots(df)
    clustered.to_csv(f"{base}/../outputs/clustered_regions.csv", index=False)
    print("Metrics:", metrics)
