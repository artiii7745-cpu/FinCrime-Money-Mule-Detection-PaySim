# FinCrime-Money-Mule-Detection-PaySim

# Financial Crime & Money Mule Detection Pipeline (SQL + ML + Network Analysis)

## Business Problem
Banks and mobile payment platforms face severe financial and regulatory losses from account takeovers and money mule networks. Because genuine transactions vastly outnumber fraudulent ones (0.18% fraud rate), naive models suffer from either severe false-positive alert fatigue or missed high-value transfers.

## Tech Stack
* **Database & Feature Engineering:** SQLite (Common Table Expressions, Window Functions)
* **Machine Learning & Evaluation:** Python, Scikit-learn (Balanced Random Forest, PR-AUC, Threshold Tuning)
* **Graph Analysis:** NetworkX (Directed Money Mule Funnel Visualization)

## Key Pipeline Steps
1. **Leakage Prevention & Filtering:** Isolated 83,324 high-risk `TRANSFER` and `CASH_OUT` transactions from 200,000 PaySim logs while deliberately excluding post-transaction balance columns to prevent simulator data leakage.
2. **SQL Behavioral & Mule Features:** Engineered `receiver_in_degree` (distinct senders per receiver), `receiver_total_volume`, `hour_of_day`, and `amount_vs_type_avg` using SQL CTEs and `OVER (PARTITION BY)` window functions.
3. **Imbalanced ML & ROI Tuning:** Trained a depth-constrained, class-balanced Random Forest achieving a **0.1222 PR-AUC** (a **68x lift** over the 0.0018 random baseline) and evaluated threshold trade-offs (`0.50` vs. `0.35` vs. `0.25`) to quantify prevented fraud losses.
4. **Mule Network Visualization:** Mapped multi-sender funneling behavior onto a directed `NetworkX` graph to expose high-risk destination accounts.
