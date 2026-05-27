# Final Business Report — Geospatial Expansion Analysis

## 1. Objective
Identify the most attractive US metropolitan areas for opening new stores, by combining sales performance, customer demand, competitive density, and growth signals into a single, defensible ranking.

## 2. Methodology
1. **Data**: 1,100 city-level records (50 seed metros + suburb jitter) with coordinates, population, customers, sales, stores, competitors, demand, revenue, and growth.
2. **Cleaning**: deduplication, coordinate validation (-90/90, -180/180), median imputation for missing sales/growth, IQR outlier capping at Q3 + 3·IQR.
3. **EDA**: regional aggregates, top-city ranking, customer/sales correlation, demand boxplots, growth histograms.
4. **Geospatial**: Folium heatmap, marker-clustered store map, and an "underserved" map flagging high-demand / low-store cities.
5. **Recommendation engine**: weighted score
   `0.30·Demand + 0.20·Population + 0.20·LowCompetition + 0.15·Growth + 0.15·StoreGap`.
6. **ML**: Random Forest Regressor for sales (R² ≈ 0.75, MAE ≈ $515k) and K-Means (k=5) on lat/lon/sales/demand to surface hotspots.

## 3. Data Analysis Highlights
- The **South** and **West** regions account for the largest share of total sales and the highest average demand scores.
- Customer count is the dominant sales driver (RF feature importance ≈ 0.81), confirming foot-traffic remains the strongest predictor.
- Growth rates cluster between 1–11% with a long tail of high-growth metros — those are the most attractive expansion candidates when competition is moderate.

## 4. Geographic Insights
- Coastal metros (CA, FL, NY corridor) show high sales but also high competitor saturation → expansion ROI is compressed.
- Several mid-size metros in the South (Memphis, Louisville) and Midwest (Columbus, Cleveland) combine very high demand with extremely low existing store counts — the clearest white-space opportunities.
- Underserved-region map highlights ~30 cities with demand in the top 30% but store count in the bottom 30%.

## 5. Expansion Strategy
- **Phase 1 (0–6 mo):** Open in the Top 5 ranked cities (Memphis TN, Sacramento CA, Miami FL, Baltimore MD, Portland OR) — strong demand, manageable competition.
- **Phase 2 (6–12 mo):** Expand into Las Vegas NV, Columbus OH, Cleveland OH, Louisville KY, Tucson AZ.
- **Phase 3:** Reassess with live sales data; re-train the scoring model with actual store-level performance.

## 6. Recommended Cities (Top 10)
See `outputs/top10_expansion.csv`. Memphis TN tops the ranking (score 69.9) on the strength of zero existing stores against a maxed-out demand score and low competitor count.

## 7. Conclusion
The pipeline successfully fuses geospatial visualization with a reproducible scoring engine and predictive ML to produce an actionable expansion shortlist. The same code can be re-run on real CRM/POS exports by replacing `data/business_sales_raw.csv`.
