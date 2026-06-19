"""
load_to_db.py

Loads the CSV files in data/raw/ into a SQLite database (olist.db),
using the table definitions in sql/schema.sql.

SQLite is used so the project runs anywhere with zero setup (no server,
no credentials). The same schema and queries work unchanged against
MySQL/Postgres if you point load_to_db.py at a different connection.
"""

import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(__file__)
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
DB_PATH = os.path.join(BASE_DIR, "olist.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "sql", "schema.sql")

TABLE_FILE_MAP = {
    "customers": "olist_customers_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "category_translation": "product_category_name_translation.csv",
    "products": "olist_products_dataset.csv",
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
}

# Load order matters because of foreign key dependencies.
LOAD_ORDER = [
    "customers", "sellers", "category_translation", "products",
    "orders", "order_items", "order_payments", "order_reviews",
]


def main():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    with open(SCHEMA_PATH, "r") as f:
        cur.executescript(f.read())
    conn.commit()

    primary_keys = {
        "customers": ["customer_id"],
        "sellers": ["seller_id"],
        "category_translation": ["product_category_name"],
        "products": ["product_id"],
        "orders": ["order_id"],
        "order_items": ["order_id", "order_item_id"],
        "order_payments": ["order_id", "payment_sequential"],
        "order_reviews": ["review_id"],
    }

    for table in LOAD_ORDER:
        csv_path = os.path.join(RAW_DIR, TABLE_FILE_MAP[table])
        df = pd.read_csv(csv_path)

        # The real Kaggle dataset has a handful of duplicate rows on the
        # primary key (most notably in order_reviews). Drop those so the
        # insert doesn't fail on a uniqueness conflict.
        key_cols = primary_keys.get(table, [])
        key_cols = [c for c in key_cols if c in df.columns]
        if key_cols:
            before = len(df)
            df = df.drop_duplicates(subset=key_cols, keep="first")
            dropped = before - len(df)
            if dropped:
                print(f"  (dropped {dropped} duplicate row(s) from '{table}' on {key_cols})")

        df.to_sql(table, conn, if_exists="append", index=False)
        print(f"Loaded {len(df):>5} rows into '{table}'")

    conn.close()
    print(f"\nDatabase ready at {DB_PATH}")


if __name__ == "__main__":
    main()
