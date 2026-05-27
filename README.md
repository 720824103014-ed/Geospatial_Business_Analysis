# Geospatial Business Expansion Analysis

Analyze location-based business and sales data to identify the best US regions for expansion. Combines geospatial analysis, EDA, a weighted recommendation engine, and ML.

## Features
- Realistic 1,100-row synthetic dataset (50 seed US cities + suburbs)
- Cleaning pipeline: missing values, duplicates, coordinate validation, outlier capping
- EDA: sales by region, top cities, customer/sales correlation, demand boxplots
- Interactive Folium maps: heatmap, marker clusters, underserved-region map
- Weighted **Expansion Score** ranking Top 10 cities to enter
- ML: Random Forest sales regression + K-Means hotspot clustering
- Streamlit dashboard with filters, KPI cards, Plotly map, recommendations table

## Tech Stack
Python, Pandas, NumPy, GeoPandas, Folium, Matplotlib, Seaborn, Plotly, Scikit-learn, Streamlit.

## Project Structure
```
Geospatial_Business_Analysis/
├── data/         # raw + cleaned CSVs
├── notebooks/    # exploratory notebooks
├── src/          # modular pipeline code
├── dashboard/    # Streamlit app
├── outputs/      # charts, CSVs, metrics
├── maps/         # interactive HTML maps
├── reports/      # business report
├── requirements.txt
├── README.md
└── main.py
```

## Installation
```bash
git clone <your-repo-url>
cd Geospatial_Business_Analysis
python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## How to Run
```bash
python main.py                          # full pipeline
streamlit run dashboard/app.py          # interactive dashboard
```

## Sample Outputs
- `outputs/top10_expansion.csv` – Top 10 cities ranked for expansion
- `outputs/model_metrics.json` – Random Forest MAE / R²
- `maps/sales_heatmap.html` – heatmap of sales density
- `maps/business_clusters.html` – clustered store markers with popups
- `maps/underserved_regions.html` – high-demand / low-store markers
- `reports/final_report.md` – business insight write-up

## Screenshots
*(Add screenshots of the dashboard and maps here after running locally.)*

## Deployment
- **Streamlit Community Cloud**: push to GitHub, then go to share.streamlit.io → New app → select repo → entrypoint `dashboard/app.py`.
- **Hugging Face Spaces**: create a Streamlit Space, push the repo.
- **Render / Railway**: add a `Procfile` with `web: streamlit run dashboard/app.py --server.port=$PORT --server.address=0.0.0.0`.

## Push to GitHub
```bash
git init
git add .
git commit -m "Geospatial business expansion analysis"
git branch -M main
git remote add origin https://github.com/<user>/Geospatial_Business_Analysis.git
git push -u origin main
```

## Future Improvements
- Integrate real APIs (Census, Yelp, Google Places) for live data
- Add demographic & income overlays
- Time-series forecasting (Prophet/ARIMA) per city
- Drive-time isochrones for catchment areas
- Auth + multi-tenant filtering in the dashboard
