"""Streamlit interactive dashboard for geospatial business analysis."""
import streamlit as st, pandas as pd, plotly.express as px, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from recommend import score, top_n  # noqa: E402

st.set_page_config(page_title="Geospatial Business Expansion", layout="wide")
st.title("📍 Geospatial Business Expansion Dashboard")

DATA = os.path.join(os.path.dirname(__file__), "..", "data", "business_sales_clean.csv")

@st.cache_data
def load() -> pd.DataFrame:
    return pd.read_csv(DATA)

df = load()

# Sidebar filters
st.sidebar.header("Filters")
regions = st.sidebar.multiselect("Region", sorted(df["Region"].unique()),
                                 default=sorted(df["Region"].unique()))
sales_min, sales_max = int(df["Sales_Amount"].min()), int(df["Sales_Amount"].max())
sales_range = st.sidebar.slider("Sales range ($)", sales_min, sales_max,
                                (sales_min, sales_max))

f = df[df["Region"].isin(regions) &
       df["Sales_Amount"].between(*sales_range)]

# KPIs
c1, c2, c3, c4 = st.columns(4)
c1.metric("Locations", f"{len(f):,}")
c2.metric("Total Sales", f"${f['Sales_Amount'].sum():,.0f}")
c3.metric("Avg Demand", f"{f['Demand_Score'].mean():.1f}")
c4.metric("Avg Growth", f"{f['Growth_Rate'].mean()*100:.1f}%")

# Map
st.subheader("Sales map")
fig = px.scatter_mapbox(
    f, lat="Latitude", lon="Longitude", color="Demand_Score",
    size="Sales_Amount", hover_name="City", hover_data=["State","Revenue"],
    color_continuous_scale="Turbo", zoom=3, height=520,
)
fig.update_layout(mapbox_style="open-street-map",
                  margin={"r":0,"t":0,"l":0,"b":0})
st.plotly_chart(fig, use_container_width=True)

# Charts
col1, col2 = st.columns(2)
with col1:
    st.subheader("Sales by region")
    st.plotly_chart(
        px.bar(f.groupby("Region", as_index=False)["Sales_Amount"].sum(),
               x="Region", y="Sales_Amount", color="Region"),
        use_container_width=True,
    )
with col2:
    st.subheader("Customers vs Sales")
    st.plotly_chart(
        px.scatter(f, x="Number_of_Customers", y="Sales_Amount",
                   color="Region", size="Demand_Score", hover_name="City"),
        use_container_width=True,
    )

# Recommendations
st.subheader("🏆 Top 10 expansion recommendations")
st.dataframe(top_n(f, 10), use_container_width=True)
