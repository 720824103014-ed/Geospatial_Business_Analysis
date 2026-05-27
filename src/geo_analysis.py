"""Geospatial analysis: interactive Folium maps with markers, heat, clusters."""
import pandas as pd, folium, os
from folium.plugins import HeatMap, MarkerCluster

def build_maps(df: pd.DataFrame, out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)
    center = [df["Latitude"].mean(), df["Longitude"].mean()]

    # 1. Sales heatmap
    m = folium.Map(location=center, zoom_start=4, tiles="CartoDB positron")
    HeatMap(df[["Latitude","Longitude","Sales_Amount"]].values.tolist(),
            radius=14, blur=20).add_to(m)
    m.save(f"{out_dir}/sales_heatmap.html")

    # 2. Cluster map of stores
    m2 = folium.Map(location=center, zoom_start=4, tiles="CartoDB positron")
    cluster = MarkerCluster().add_to(m2)
    for _, r in df.iterrows():
        folium.CircleMarker(
            [r.Latitude, r.Longitude],
            radius=4 + (r.Demand_Score / 25),
            popup=(f"<b>{r.City}, {r.State}</b><br>"
                   f"Sales: ${r.Sales_Amount:,.0f}<br>"
                   f"Demand: {r.Demand_Score:.1f}<br>"
                   f"Stores: {r.Existing_Store_Count} | Competitors: {r.Competitor_Count}"),
            color="#1f77b4", fill=True, fill_opacity=0.6,
        ).add_to(cluster)
    m2.save(f"{out_dir}/business_clusters.html")

    # 3. Underserved regions: high demand, low stores
    underserved = df[(df["Demand_Score"] > df["Demand_Score"].quantile(0.7)) &
                     (df["Existing_Store_Count"] < df["Existing_Store_Count"].quantile(0.3))]
    m3 = folium.Map(location=center, zoom_start=4, tiles="CartoDB positron")
    for _, r in underserved.iterrows():
        folium.Marker(
            [r.Latitude, r.Longitude],
            popup=f"{r.City}, {r.State} — Demand {r.Demand_Score:.0f}, Stores {r.Existing_Store_Count}",
            icon=folium.Icon(color="red", icon="star"),
        ).add_to(m3)
    m3.save(f"{out_dir}/underserved_regions.html")

if __name__ == "__main__":
    base = os.path.dirname(__file__)
    df = pd.read_csv(f"{base}/../data/business_sales_clean.csv")
    build_maps(df, f"{base}/../maps")
    print("Maps saved.")
