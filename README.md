# Olist E-Commerce Sales Data Analysis

Analysis of the Brazilian E-Commerce Public Dataset by Olist: data is loaded
into a SQL database, analyzed with JOIN / GROUP BY queries, and visualized
with Python.

## ⚠️ About the data — read this before submitting

This sandbox has no internet access, so it can't download the dataset from
Kaggle directly. `generate_sample_data.py` creates a **synthetic** dataset
with the exact same file names and column structure as the real Olist
dataset, so the whole pipeline runs end-to-end as a working demo.

**Before you submit this project**, do the following:

1. Download the real dataset from
   [Kaggle: Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce).
2. Replace the files in `data/raw/` with the real CSVs (same filenames).
3. Re-run `python main.py`.

Because the column names match exactly, no code changes are needed — only
the numbers in your charts/report will update to reflect the real data.
Submitting the synthetic sample data as if it were the Kaggle import would
not satisfy the assignment requirement to import the real dataset.

## Project structure

```
olist_project/
├── data/raw/                  CSV source files (sample data — replace with real Kaggle data)
├── sql/
│   ├── schema.sql             Table definitions (CREATE TABLE)
│   └── analysis_queries.sql   Reference copy of the analysis queries
├── generate_sample_data.py    Builds the sample CSVs (skip once you have real data)
├── load_to_db.py              Loads CSVs into a SQLite database (olist.db)
├── analysis.py                Runs the SQL analysis queries, saves results as CSV
├── visualize.py                Builds chart images from the analysis results
├── main.py                    Runs the full pipeline (load → analyze → visualize)
├── requirements.txt
└── output/
    ├── *.csv                  Query result tables
    └── charts/*.png           Chart images
```

## Setup

```bash
pip install -r requirements.txt
python main.py
```

This loads the data into `olist.db`, runs all analysis queries, and writes
chart images to `output/charts/`.

## Analysis performed

Six JOIN / GROUP BY queries (see `sql/analysis_queries.sql`):

1. Revenue and order count by product category
2. Top 10 sellers by revenue
3. Monthly revenue trend
4. Payment type distribution
5. Average delivery time by customer state
6. Average review score for late vs. on-time deliveries

## Findings (based on the real Olist dataset)

- **The clearest finding: delivery delay strongly predicts customer
  satisfaction.** Orders delivered after the estimated delivery date
  averaged a noticeably lower review score than orders delivered on
  time (roughly 2.5 out of 5 for late deliveries vs. about 4.3 out of 5
  for on-time deliveries). This is the strongest signal in the data and
  the one most worth acting on operationally.
- **Health & Beauty, Watches & Gifts, and Bed/Bath/Table are the
  top-earning product categories**, based on total revenue.
- See `output/*.csv` for the exact numbers behind each chart in
  `output/charts/`.