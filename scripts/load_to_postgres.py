import pandas as pd
import psycopg2

# connect to PostgreSQL
conn = psycopg2.connect(
    dbname="foodeatup_bi",
    user="elyeszoghlami",  # اسم اليوزر متاعك
    password="",
    host="localhost"
)

cursor = conn.cursor()

# load CSV
orders = pd.read_csv("data/orders.csv")

# -------- DIM_PRODUCT --------
products = orders["product"].unique()

product_map = {}
product_id = 1

for p in products:
    cursor.execute(
        "INSERT INTO dim_product (product_id, product_name, category) VALUES (%s, %s, %s)",
        (product_id, p, "food")
    )
    product_map[p] = product_id
    product_id += 1

# -------- DIM_TIME --------
orders["date"] = pd.to_datetime(orders["date"])
dates = orders["date"].dt.date.unique()

date_map = {}
date_id = 1

for d in dates:
    cursor.execute(
        "INSERT INTO dim_time (date_id, date, day, month, year) VALUES (%s, %s, %s, %s, %s)",
        (date_id, d, d.day, d.month, d.year)
    )
    date_map[d] = date_id
    date_id += 1

# -------- FACT_ORDERS --------
for i, row in orders.iterrows():
    cursor.execute(
        "INSERT INTO fact_orders (order_id, date_id, product_id, revenue) VALUES (%s, %s, %s, %s)",
        (
            int(row["order_id"]),
            date_map[row["date"].date()],
            product_map[row["product"]],
            float(row["price"])
        )
    )

conn.commit()
cursor.close()
conn.close()

print("ETL completed successfully")