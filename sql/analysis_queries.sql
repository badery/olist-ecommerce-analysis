-- analysis_queries.sql
-- Reference copy of the analytical queries used in analysis.py.
-- Run these directly against olist.db with any SQLite client if you want
-- to inspect results outside of Python.

-- 1. Total revenue and order count by product category (English name)
SELECT
    ct.product_category_name_english AS category,
    COUNT(DISTINCT oi.order_id)      AS order_count,
    ROUND(SUM(oi.price), 2)          AS total_revenue
FROM order_items oi
JOIN products p            ON oi.product_id = p.product_id
JOIN category_translation ct ON p.product_category_name = ct.product_category_name
GROUP BY ct.product_category_name_english
ORDER BY total_revenue DESC;

-- 2. Top 10 sellers by revenue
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

-- 3. Monthly revenue trend
SELECT
    strftime('%Y-%m', o.order_purchase_timestamp) AS month,
    ROUND(SUM(oi.price), 2)                        AS revenue,
    COUNT(DISTINCT o.order_id)                      AS orders
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
GROUP BY month
ORDER BY month;

-- 4. Payment type distribution
SELECT
    payment_type,
    COUNT(*)                  AS payment_count,
    ROUND(SUM(payment_value), 2) AS total_value
FROM order_payments
GROUP BY payment_type
ORDER BY total_value DESC;

-- 5. Average delivery time (days) by customer state, delivered orders only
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

-- 6. Review score vs. delivery delay (late vs on-time)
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
