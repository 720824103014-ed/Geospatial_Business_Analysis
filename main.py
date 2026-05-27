"""End-to-end pipeline runner."""
import os, sys, pandas as pd

ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(ROOT, "src"))

from generate_dataset import generate
from clean_data import clean
from eda import run_eda
from geo_analysis import build_maps
from recommend import top_n
from ml_models import train_sales_model, cluster_hotspots
import json

def main() -> None:
    data_dir = f"{ROOT}/data"; out_dir = f"{ROOT}/outputs"; maps_dir = f"{ROOT}/maps"
    for d in (data_dir, out_dir, maps_dir): os.makedirs(d, exist_ok=True)

    print("1) Generating dataset...")
    raw = generate(1100); raw.to_csv(f"{data_dir}/business_sales_raw.csv", index=False)

    print("2) Cleaning...")
    df = clean(raw); df.to_csv(f"{data_dir}/business_sales_clean.csv", index=False)

    print("3) EDA charts..."); run_eda(df, out_dir)
    print("4) Maps...");        build_maps(df, maps_dir)

    print("5) Recommendations...")
    top = top_n(df, 10); top.to_csv(f"{out_dir}/top10_expansion.csv", index=False)
    print(top.to_string(index=False))

    print("6) ML...")
    metrics = train_sales_model(df)
    json.dump(metrics, open(f"{out_dir}/model_metrics.json","w"), indent=2)
    cluster_hotspots(df).to_csv(f"{out_dir}/clustered_regions.csv", index=False)
    print("Done. Run dashboard: streamlit run dashboard/app.py")

if __name__ == "__main__":
    main()
