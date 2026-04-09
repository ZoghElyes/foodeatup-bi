import pandas as pd

# Load data
orders = pd.read_csv("data/orders.csv")
haccp = pd.read_csv("data/haccp.csv")

# Convert dates
orders["date"] = pd.to_datetime(orders["date"])
haccp["date_action"] = pd.to_datetime(haccp["date_action"])

# Create day column
orders["day"] = orders["date"].dt.date
haccp["day"] = haccp["date_action"].dt.date

# Count anomalies per day
anomalies = haccp[haccp["commentaire"] == "Problème détecté"]
anomalies_per_day = anomalies.groupby("day").size().reset_index(name="anomalies")

# Count orders per day
orders_per_day = orders.groupby("day").size().reset_index(name="orders")

# Merge
merged = pd.merge(orders_per_day, anomalies_per_day, on="day", how="left")
merged["anomalies"] = merged["anomalies"].fillna(0)

print(merged.head())