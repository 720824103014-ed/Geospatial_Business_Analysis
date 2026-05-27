"""Exploratory data analysis charts."""
import pandas as pd, matplotlib.pyplot as plt, seaborn as sns, os

sns.set_theme(style="whitegrid")

def run_eda(df: pd.DataFrame, out_dir: str) -> None:
    os.makedirs(out_dir, exist_ok=True)

    # 1. Sales by region
    plt.figure(figsize=(8, 5))
    sns.barplot(data=df, x="Region", y="Sales_Amount", estimator=sum, errorbar=None,
                palette="viridis")
    plt.title("Total Sales by Region")
    plt.ylabel("Total Sales ($)")
    plt.tight_layout()
    plt.savefig(f"{out_dir}/sales_by_region.png", dpi=130); plt.close()

    # 2. Top 15 cities by sales
    top = df.groupby("City")["Sales_Amount"].sum().nlargest(15).reset_index()
    plt.figure(figsize=(9, 6))
    sns.barplot(data=top, y="City", x="Sales_Amount", palette="rocket")
    plt.title("Top 15 Cities by Sales")
    plt.tight_layout()
    plt.savefig(f"{out_dir}/top_cities.png", dpi=130); plt.close()

    # 3. Customers vs Sales scatter
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x="Number_of_Customers", y="Sales_Amount",
                    hue="Region", alpha=0.7)
    plt.title("Customer Density vs Sales")
    plt.tight_layout()
    plt.savefig(f"{out_dir}/customers_vs_sales.png", dpi=130); plt.close()

    # 4. Demand score distribution
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x="Region", y="Demand_Score", palette="Set2")
    plt.title("Demand Score Distribution by Region")
    plt.tight_layout()
    plt.savefig(f"{out_dir}/demand_by_region.png", dpi=130); plt.close()

    # 5. Growth rate histogram
    plt.figure(figsize=(8, 5))
    sns.histplot(df["Growth_Rate"], bins=30, kde=True, color="teal")
    plt.title("Revenue Growth Rate Distribution")
    plt.tight_layout()
    plt.savefig(f"{out_dir}/growth_rate.png", dpi=130); plt.close()

if __name__ == "__main__":
    base = os.path.dirname(__file__)
    df = pd.read_csv(f"{base}/../data/business_sales_clean.csv")
    run_eda(df, f"{base}/../outputs")
    print("EDA charts saved.")
