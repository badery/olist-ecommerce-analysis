"""
main.py

Runs the full pipeline in order:
1. Load CSVs into SQLite (load_to_db.py logic)
2. Run analysis queries (analysis.py logic)
3. Generate charts (visualize.py logic)

Usage:
    python main.py
"""

import load_to_db
import analysis
import visualize

if __name__ == "__main__":
    print(">>> Step 1: Loading data into SQLite database")
    load_to_db.main()

    print("\n>>> Step 2: Running SQL analysis queries")
    analysis.main()

    print("\n>>> Step 3: Generating charts")
    visualize.main()

    print("\nPipeline complete. See output/ for CSV results and output/charts/ for charts.")
