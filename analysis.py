"""
analysis.py

Runs the JOIN / GROUP BY analysis queries from sql/analysis_queries.sql
against olist.db using pandas, prints a summary to the console, and saves
each result as a CSV in output/ for the report and for charting.
"""

import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(__file__)
DB_PATH = os.path.join(BASE_DIR, "olist.db")
OUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUT_DIR, exist_ok=True)

QUERIES = {
    "revenue_by_category": """
        SELECT
            ct.product_category_name_english AS category,
            COUNT(DISTINCT oi.order_id)      AS order_count,
            ROUND(SUM(oi.price), 2)          AS total_revenue
        FROM order_items oi
        JOIN products p              ON oi.product_id = p.product_id
        JOIN category_translation ct ON p.product_category_name = ct.product_category_name
        GROUP BY ct.product_category_name_english
        ORDER BY total_revenue DESC;
    """,
    "top_sellers": """
        SELECT
            s.seller_id,
            s.seller_state,
            ROUND(SUM(oi.price), 2) AS total_revenue,
            COUNT(*)                AS items_sold
        FROM order_items oi
        JOIN sellers s ON oi.seller_id = s.seller_id
        GROUP BY s.seller_id
        ORDER BY total_revenue DESC
        LIMIT 10;
    """,
    "monthly_revenue": """
        SELECT
            strftime('%Y-%m', o.order_purchase_timestamp) AS month,
            ROUND(SUM(oi.price), 2)                        AS revenue,
            COUNT(DISTINCT o.order_id)                      AS orders
        FROM orders o
        JOIN order_items oi ON o.order_id = oi.order_id
        GROUP BY month
        ORDER BY month;
    """,
    "payment_distribution": """
        SELECT
            payment_type,
            COUNT(*)                     AS payment_count,
            ROUND(SUM(payment_value), 2) AS total_value
        FROM order_payments
        GROUP BY payment_type
        ORDER BY total_value DESC;
    """,
    "delivery_time_by_state": """
        SELECT
            c.customer_state,
            ROUND(AVG(
                (julianday(o.order_delivered_customer_date) - julianday(o.order_purchase_timestamp))
            ), 1) AS avg_delivery_days,
            COUNT(*) AS delivered_orders
        FROM orders o
        JOIN customers c ON o.customer_id = c.customer_id
        WHERE o.order_status = 'delivered'
        GROUP BY c.customer_state
        ORDER BY avg_delivery_days DESC;
    """,
    "review_vs_delay": """
        SELECT
            CASE
                WHEN julianday(o.order_delivered_customer_date) > julianday(o.order_estimated_delivery_date)
                THEN 'late'
                ELSE 'on_time'
            END AS delivery_status,
            ROUND(AVG(r.review_score), 2) AS avg_review_score,
            COUNT(*) AS num_orders
        FROM orders o
        JOIN order_reviews r ON o.order_id = r.order_id
        WHERE o.order_status = 'delivered'
        GROUP BY delivery_status;
    """,
}


def main():
    conn = sqlite3.connect(DB_PATH)
    results = {}

    for name, query in QUERIES.items():
        df = pd.read_sql_query(query, conn)
        results[name] = df
        out_path = os.path.join(OUT_DIR, f"{name}.csv")
        df.to_csv(out_path, index=False)
        print(f"\n=== {name} ===")
        print(df.to_string(index=False))

    conn.close()
    print(f"\nAll result tables saved as CSV files in {OUT_DIR}")
    return results


if __name__ == "__main__":
    main()
