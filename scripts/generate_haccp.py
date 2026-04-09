import pandas as pd
import random
from datetime import datetime, timedelta

data = []

statuses = ["effectue", "en_cours", "reporte"]

for i in range(100):

    date = datetime.now() - timedelta(days=random.randint(0, 30))

    # simulate anomalies
    if random.random() < 0.2:
        commentaire = "Problème détecté"
    else:
        commentaire = "OK"

    record = {
        "action_id": i + 1,
        "date_action": date,
        "statut": random.choice(statuses),
        "commentaire": commentaire
    }

    data.append(record)

df = pd.DataFrame(data)

df.to_csv("data/haccp.csv", index=False)

print("HACCP data generated ")