import pandas as pd
import matplotlib.pyplot as plt

# Load merged data (نعاودو نفس logic)
orders = pd.read_csv("data/orders.csv")
haccp = pd.read_csv("data/haccp.csv")

orders["date"] = pd.to_datetime(orders["date"])
haccp["date_action"] = pd.to_datetime(haccp["date_action"])

orders["day"] = orders["date"].dt.date
haccp["day"] = haccp["date_action"].dt.date

anomalies = haccp[haccp["commentaire"] == "Problème détecté"]
anomalies_per_day = anomalies.groupby("day").size().reset_index(name="anomalies")
orders_per_day = orders.groupby("day").size().reset_index(name="orders")

merged = pd.merge(orders_per_day, anomalies_per_day, on="day", how="left")
merged["anomalies"] = merged["anomalies"].fillna(0)

# Plot
plt.figure()
plt.plot(merged["day"], merged["orders"])
plt.plot(merged["day"], merged["anomalies"])

plt.xticks(rotation=45)
plt.title("Orders vs HACCP anomalies")
plt.xlabel("Day")
plt.ylabel("Count")

plt.tight_layout()
plt.show()