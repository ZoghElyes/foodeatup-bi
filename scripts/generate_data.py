import pandas as pd
import random
from datetime import datetime, timedelta

data = []

products = ["Pizza", "Burger", "Pasta", "Salad"]

for i in range(10000):

    # generate random date (آخر 30 يوم)
    date = datetime.now() - timedelta(days=random.randint(0, 730))

    # weekend logic
    if date.weekday() >= 5:  # Saturday/Sunday
        price = random.randint(25, 50)
    else:
        price = random.randint(10, 30)

    order = {
        "order_id": i + 1,
        "product": random.choice(products),
        "price": price,
        "date": date
    }

    data.append(order)

df = pd.DataFrame(data)

df.to_csv("data/orders.csv", index=False)

print("Realistic data generated ")