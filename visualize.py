"""
visualize.py

Reads the CSV result tables produced by analysis.py and generates chart
images saved to output/charts/.
"""

import pandas as pd
import matplotlib.pyplot as plt
import os

BASE_DIR = os.path.dirname(__file__)
OUT_DIR = os.path.join(BASE_DIR, "output")
CHART_DIR = os.path.join(OUT_DIR, "charts")
os.makedirs(CHART_DIR, exist_ok=True)

plt.rcParams["figure.figsize"] = (9, 5)


def save(fig, name):
    path = os.path.join(CHART_DIR, name)
    fig.savefig(path, bbox_inches="tight", dpi=130)
    plt.close(fig)
    print(f"Saved {path}")


def chart_revenue_by_category():
    df = pd.read_csv(os.path.join(OUT_DIR, "revenue_by_category.csv")).head(10)
    fig, ax = plt.subplots()
    ax.barh(df["category"], df["total_revenue"], color="#4C72B0")
    ax.set_xlabel("Total revenue (BRL)")
    ax.set_title("Top 10 Product Categories by Revenue")
    ax.invert_yaxis()
    save(fig, "revenue_by_category.png")


def chart_monthly_revenue():
    df = pd.read_csv(os.path.join(OUT_DIR, "monthly_revenue.csv"))
    fig, ax = plt.subplots()
    ax.plot(df["month"], df["revenue"], marker="o", color="#55A868")
    ax.set_xlabel("Month")
    ax.set_ylabel("Revenue (BRL)")
    ax.set_title("Monthly Revenue Trend")
    ax.tick_params(axis="x", rotation=60)
    save(fig, "monthly_revenue.png")


def chart_payment_distribution():
    df = pd.read_csv(os.path.join(OUT_DIR, "payment_distribution.csv"))
    fig, ax = plt.subplots()
    ax.pie(df["total_value"], labels=df["payment_type"], autopct="%1.0f%%",
           colors=["#4C72B0", "#DD8452", "#55A868", "#C44E52"])
    ax.set_title("Revenue Share by Payment Type")
    save(fig, "payment_distribution.png")


def chart_delivery_time_by_state():
    df = pd.read_csv(os.path.join(OUT_DIR, "delivery_time_by_state.csv"))
    fig, ax = plt.subplots()
    ax.bar(df["customer_state"], df["avg_delivery_days"], color="#8172B2")
    ax.set_xlabel("Customer state")
    ax.set_ylabel("Avg. delivery time (days)")
    ax.set_title("Average Delivery Time by State")
    save(fig, "delivery_time_by_state.png")


def chart_review_vs_delay():
    df = pd.read_csv(os.path.join(OUT_DIR, "review_vs_delay.csv"))
    fig, ax = plt.subplots()
    ax.bar(df["delivery_status"], df["avg_review_score"], color=["#C44E52", "#55A868"])
    ax.set_ylabel("Average review score (1-5)")
    ax.set_title("Average Review Score: Late vs. On-Time Delivery")
    ax.set_ylim(0, 5)
    save(fig, "review_vs_delay.png")


def main():
    chart_revenue_by_category()
    chart_monthly_revenue()
    chart_payment_distribution()
    chart_delivery_time_by_state()
    chart_review_vs_delay()


if __name__ == "__main__":
    main()
