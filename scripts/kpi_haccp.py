import pandas as pd

# Load data
df = pd.read_csv("data/haccp.csv")

# KPI 1: compliance (effectue)
total = len(df)
effectue = len(df[df["statut"] == "effectue"])

compliance_rate = (effectue / total) * 100

# KPI 2: anomalies
anomalies = len(df[df["commentaire"] == "Problème détecté"])
anomaly_rate = (anomalies / total) * 100

print("Compliance rate:", round(compliance_rate, 2), "%")
print("Anomaly rate:", round(anomaly_rate, 2), "%")