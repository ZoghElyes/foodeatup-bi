import pandas as pd

# Load data
orders = pd.read_csv("data/orders.csv")
haccp = pd.read_csv("data/haccp.csv")

# Clean dates
orders["date"] = pd.to_datetime(orders["date"])
haccp["date_action"] = pd.to_datetime(haccp["date_action"])

# Create time table
time_df = pd.DataFrame()
time_df["date"] = pd.date_range(start=orders["date"].min(), end=orders["date"].max())

time_df["day"] = time_df["date"].dt.day
time_df["month"] = time_df["date"].dt.month
time_df["year"] = time_df["date"].dt.year

# Save clean tables
orders.to_csv("data/bi_orders.csv", index=False)
haccp.to_csv("data/bi_haccp.csv", index=False)
time_df.to_csv("data/bi_time.csv", index=False)

print("BI data ready ")