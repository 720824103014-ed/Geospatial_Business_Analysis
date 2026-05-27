"""Generate a realistic synthetic dataset of US city-level business sales."""
import numpy as np, pandas as pd, os

RNG = np.random.default_rng(42)

# 50 seed US cities with approximate lat/lon, state, region, population
SEEDS = [
    ("New York","NY","Northeast",40.7128,-74.0060,8336817),
    ("Los Angeles","CA","West",34.0522,-118.2437,3979576),
    ("Chicago","IL","Midwest",41.8781,-87.6298,2693976),
    ("Houston","TX","South",29.7604,-95.3698,2320268),
    ("Phoenix","AZ","West",33.4484,-112.0740,1680992),
    ("Philadelphia","PA","Northeast",39.9526,-75.1652,1584064),
    ("San Antonio","TX","South",29.4241,-98.4936,1547253),
    ("San Diego","CA","West",32.7157,-117.1611,1423851),
    ("Dallas","TX","South",32.7767,-96.7970,1343573),
    ("San Jose","CA","West",37.3382,-121.8863,1021795),
    ("Austin","TX","South",30.2672,-97.7431,978908),
    ("Jacksonville","FL","South",30.3322,-81.6557,911507),
    ("Fort Worth","TX","South",32.7555,-97.3308,909585),
    ("Columbus","OH","Midwest",39.9612,-82.9988,898553),
    ("Charlotte","NC","South",35.2271,-80.8431,885708),
    ("Indianapolis","IN","Midwest",39.7684,-86.1581,876384),
    ("San Francisco","CA","West",37.7749,-122.4194,881549),
    ("Seattle","WA","West",47.6062,-122.3321,753675),
    ("Denver","CO","West",39.7392,-104.9903,727211),
    ("Washington","DC","Northeast",38.9072,-77.0369,705749),
    ("Boston","MA","Northeast",42.3601,-71.0589,692600),
    ("El Paso","TX","South",31.7619,-106.4850,681728),
    ("Nashville","TN","South",36.1627,-86.7816,670820),
    ("Detroit","MI","Midwest",42.3314,-83.0458,670031),
    ("Memphis","TN","South",35.1495,-90.0490,651073),
    ("Portland","OR","West",45.5152,-122.6784,654741),
    ("Oklahoma City","OK","South",35.4676,-97.5164,655057),
    ("Las Vegas","NV","West",36.1699,-115.1398,651319),
    ("Louisville","KY","South",38.2527,-85.7585,617638),
    ("Baltimore","MD","Northeast",39.2904,-76.6122,593490),
    ("Milwaukee","WI","Midwest",43.0389,-87.9065,590157),
    ("Albuquerque","NM","West",35.0844,-106.6504,560513),
    ("Tucson","AZ","West",32.2226,-110.9747,548073),
    ("Fresno","CA","West",36.7378,-119.7871,531576),
    ("Sacramento","CA","West",38.5816,-121.4944,513624),
    ("Kansas City","MO","Midwest",39.0997,-94.5786,495327),
    ("Mesa","AZ","West",33.4152,-111.8315,518012),
    ("Atlanta","GA","South",33.7490,-84.3880,506811),
    ("Omaha","NE","Midwest",41.2565,-95.9345,478192),
    ("Raleigh","NC","South",35.7796,-78.6382,474069),
    ("Miami","FL","South",25.7617,-80.1918,467963),
    ("Minneapolis","MN","Midwest",44.9778,-93.2650,429606),
    ("Tulsa","OK","South",36.1540,-95.9928,401190),
    ("Cleveland","OH","Midwest",41.4993,-81.6944,381009),
    ("New Orleans","LA","South",29.9511,-90.0715,390144),
    ("Pittsburgh","PA","Northeast",40.4406,-79.9959,300286),
    ("Salt Lake City","UT","West",40.7608,-111.8910,200591),
    ("Cincinnati","OH","Midwest",39.1031,-84.5120,303940),
    ("St. Louis","MO","Midwest",38.6270,-90.1994,300576),
    ("Orlando","FL","South",28.5383,-81.3792,287442),
]

def generate(n_rows: int = 1100) -> pd.DataFrame:
    """Generate n_rows of realistic business records by sampling neighborhoods around seed cities."""
    rows = []
    for i in range(n_rows):
        base = SEEDS[i % len(SEEDS)]
        city, state, region, lat, lon, pop = base
        # add jitter to represent different neighborhoods / suburbs
        jitter = 0.0 if i < len(SEEDS) else RNG.normal(0, 0.15)
        lat_j = lat + jitter
        lon_j = lon + RNG.normal(0, 0.15) if i >= len(SEEDS) else lon
        pop_local = int(max(15000, pop * RNG.uniform(0.05, 1.0)))
        customers = int(pop_local * RNG.uniform(0.005, 0.04))
        avg_ticket = RNG.uniform(35, 220)
        sales = customers * avg_ticket * RNG.uniform(0.8, 1.3)
        stores = int(np.clip(pop_local / RNG.uniform(60000, 250000), 0, 40))
        competitors = int(np.clip(pop_local / RNG.uniform(40000, 150000) + RNG.integers(0, 5), 0, 60))
        demand = np.clip(
            0.4 * (customers / 5000) + 0.3 * (pop_local / 500000)
            + 0.2 * RNG.uniform(0, 1) - 0.1 * (competitors / 40), 0, 1
        ) * 100
        revenue = sales * RNG.uniform(0.15, 0.35)
        growth = RNG.normal(0.06, 0.05)
        rows.append([
            city, state, round(lat_j, 5), round(lon_j, 5), region,
            pop_local, customers, round(sales, 2), stores, competitors,
            round(demand, 2), round(revenue, 2), round(growth, 4)
        ])
    df = pd.DataFrame(rows, columns=[
        "City","State","Latitude","Longitude","Region","Population",
        "Number_of_Customers","Sales_Amount","Existing_Store_Count",
        "Competitor_Count","Demand_Score","Revenue","Growth_Rate"
    ])
    # inject a few missing/dupes/outliers for realism
    df.loc[RNG.choice(df.index, 8, replace=False), "Sales_Amount"] = np.nan
    df.loc[RNG.choice(df.index, 5, replace=False), "Growth_Rate"] = np.nan
    df = pd.concat([df, df.sample(6, random_state=1)], ignore_index=True)
    df.loc[RNG.choice(df.index, 3, replace=False), "Sales_Amount"] *= 25  # outliers
    return df

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(__file__), "..", "data", "business_sales_raw.csv")
    df = generate(1100)
    df.to_csv(out, index=False)
    print(f"Wrote {len(df)} rows -> {out}")
