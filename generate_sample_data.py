"""
generate_sample_data.py

IMPORTANT:
This environment has no internet access, so the real Kaggle "Brazilian
E-Commerce Public Dataset by Olist" cannot be downloaded automatically here.

This script generates a SYNTHETIC dataset that exactly mirrors the column
names and table structure of the real Olist dataset, so every downstream
script (load_to_db.py, analysis.py, visualize.py) runs against the same
schema as the real data.

BEFORE YOU SUBMIT: download the real dataset from
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
and drop the real CSVs into data/raw/, overwriting these sample files.
Because column names match exactly, nothing else needs to change.
"""

import csv
import random
from datetime import datetime, timedelta
import os

random.seed(42)

OUT_DIR = os.path.join(os.path.dirname(__file__), "data", "raw")
os.makedirs(OUT_DIR, exist_ok=True)

N_CUSTOMERS = 400
N_SELLERS = 40
N_PRODUCTS = 120
N_ORDERS = 600

STATES = ["SP", "RJ", "MG", "RS", "PR", "BA", "SC", "DF", "GO", "PE"]
CITIES = {
    "SP": "sao paulo", "RJ": "rio de janeiro", "MG": "belo horizonte",
    "RS": "porto alegre", "PR": "curitiba", "BA": "salvador",
    "SC": "florianopolis", "DF": "brasilia", "GO": "goiania", "PE": "recife",
}
CATEGORIES = [
    "bed_bath_table", "health_beauty", "sports_leisure", "computers_accessories",
    "furniture_decor", "watches_gifts", "telephony", "garden_tools",
    "auto", "toys", "cool_stuff", "perfumery", "baby", "electronics",
    "stationery", "pet_shop", "office_furniture", "fashion_bags_accessories",
]
CATEGORY_TRANSLATION = {c: c.replace("_", " ").title() for c in CATEGORIES}

PAYMENT_TYPES = ["credit_card", "boleto", "voucher", "debit_card"]
ORDER_STATUSES = ["delivered", "shipped", "canceled", "processing", "delivered", "delivered"]

START_DATE = datetime(2017, 1, 1)
END_DATE = datetime(2018, 8, 31)


def random_date(start, end):
    delta = end - start
    return start + timedelta(seconds=random.randint(0, int(delta.total_seconds())))


# ---------- customers ----------
customers = []
for i in range(N_CUSTOMERS):
    state = random.choice(STATES)
    customers.append({
        "customer_id": f"cust_{i:05d}",
        "customer_unique_id": f"uniq_{i:05d}",
        "customer_zip_code_prefix": random.randint(10000, 99999),
        "customer_city": CITIES[state],
        "customer_state": state,
    })

with open(os.path.join(OUT_DIR, "olist_customers_dataset.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=customers[0].keys())
    w.writeheader()
    w.writerows(customers)

# ---------- sellers ----------
sellers = []
for i in range(N_SELLERS):
    state = random.choice(STATES)
    sellers.append({
        "seller_id": f"seller_{i:04d}",
        "seller_zip_code_prefix": random.randint(10000, 99999),
        "seller_city": CITIES[state],
        "seller_state": state,
    })

with open(os.path.join(OUT_DIR, "olist_sellers_dataset.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=sellers[0].keys())
    w.writeheader()
    w.writerows(sellers)

# ---------- products ----------
products = []
for i in range(N_PRODUCTS):
    products.append({
        "product_id": f"prod_{i:05d}",
        "product_category_name": random.choice(CATEGORIES),
        "product_name_lenght": random.randint(15, 60),
        "product_description_lenght": random.randint(100, 2000),
        "product_photos_qty": random.randint(1, 8),
        "product_weight_g": random.randint(100, 15000),
        "product_length_cm": random.randint(10, 100),
        "product_height_cm": random.randint(5, 80),
        "product_width_cm": random.randint(10, 90),
    })

with open(os.path.join(OUT_DIR, "olist_products_dataset.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=products[0].keys())
    w.writeheader()
    w.writerows(products)

# ---------- category translation ----------
with open(os.path.join(OUT_DIR, "product_category_name_translation.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["product_category_name", "product_category_name_english"])
    for c, eng in CATEGORY_TRANSLATION.items():
        w.writerow([c, eng])

# ---------- orders, order_items, payments, reviews ----------
orders = []
order_items = []
payments = []
reviews = []
item_counter = 0

for i in range(N_ORDERS):
    order_id = f"order_{i:05d}"
    customer = random.choice(customers)
    purchase_ts = random_date(START_DATE, END_DATE)
    status = random.choice(ORDER_STATUSES)

    approved = purchase_ts + timedelta(hours=random.randint(1, 48))
    delivered_carrier = approved + timedelta(days=random.randint(1, 3))
    delivery_days = random.randint(2, 25)
    delivered_customer = delivered_carrier + timedelta(days=delivery_days)
    estimated = purchase_ts + timedelta(days=random.randint(10, 35))

    orders.append({
        "order_id": order_id,
        "customer_id": customer["customer_id"],
        "order_status": status,
        "order_purchase_timestamp": purchase_ts.isoformat(sep=" "),
        "order_approved_at": approved.isoformat(sep=" "),
        "order_delivered_carrier_date": delivered_carrier.isoformat(sep=" ") if status != "canceled" else "",
        "order_delivered_customer_date": delivered_customer.isoformat(sep=" ") if status == "delivered" else "",
        "order_estimated_delivery_date": estimated.isoformat(sep=" "),
    })

    n_items = random.choice([1, 1, 1, 2, 2, 3])
    order_total = 0.0
    for j in range(n_items):
        product = random.choice(products)
        seller = random.choice(sellers)
        price = round(random.uniform(15, 600), 2)
        freight = round(random.uniform(7, 45), 2)
        order_total += price
        order_items.append({
            "order_id": order_id,
            "order_item_id": j + 1,
            "product_id": product["product_id"],
            "seller_id": seller["seller_id"],
            "shipping_limit_date": (purchase_ts + timedelta(days=5)).isoformat(sep=" "),
            "price": price,
            "freight_value": freight,
        })
        item_counter += 1

    payment_type = random.choice(PAYMENT_TYPES)
    payments.append({
        "order_id": order_id,
        "payment_sequential": 1,
        "payment_type": payment_type,
        "payment_installments": random.choice([1, 1, 2, 3, 6, 10]) if payment_type == "credit_card" else 1,
        "payment_value": round(order_total, 2),
    })

    if status == "delivered":
        # later delivery -> more likely lower review score
        base_score = 5 if delivery_days < 10 else (3 if delivery_days < 18 else 1)
        score = max(1, min(5, base_score + random.randint(-1, 1)))
        reviews.append({
            "review_id": f"rev_{i:05d}",
            "order_id": order_id,
            "review_score": score,
            "review_comment_title": "",
            "review_comment_message": "",
            "review_creation_date": delivered_customer.isoformat(sep=" "),
            "review_answer_timestamp": (delivered_customer + timedelta(days=1)).isoformat(sep=" "),
        })

with open(os.path.join(OUT_DIR, "olist_orders_dataset.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=orders[0].keys())
    w.writeheader()
    w.writerows(orders)

with open(os.path.join(OUT_DIR, "olist_order_items_dataset.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=order_items[0].keys())
    w.writeheader()
    w.writerows(order_items)

with open(os.path.join(OUT_DIR, "olist_order_payments_dataset.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=payments[0].keys())
    w.writeheader()
    w.writerows(payments)

with open(os.path.join(OUT_DIR, "olist_order_reviews_dataset.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=reviews[0].keys())
    w.writeheader()
    w.writerows(reviews)

print(f"Generated {N_CUSTOMERS} customers, {N_SELLERS} sellers, {N_PRODUCTS} products, "
      f"{N_ORDERS} orders, {item_counter} order items, {len(payments)} payments, "
      f"{len(reviews)} reviews into {OUT_DIR}")
