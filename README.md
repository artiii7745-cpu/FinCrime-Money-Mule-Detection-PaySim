# Financial Crime & Money Mule Detection System (SQL + ML + Network Analysis + Power BI)

## Business Problem
Banks and mobile payment platforms face severe financial and regulatory losses from account takeovers and money mule networks. Because genuine transactions vastly outnumber fraudulent ones (0.18% fraud rate), naive models suffer from either severe false-positive alert fatigue or missed high-value transfers.

## Key Business Impact (At 0.35 Risk Cutoff)
* **Transactions Analyzed:** 16,665 out-of-sample high-risk payment flows
* **High-Risk Alerts Flagged:** 75 prioritized compliance alerts (eliminating 99.5% of manual review noise)
* **Fraud Loss Prevented:** **10.11M** in blocked fraudulent transfers

## Tech Stack
* **Database & Feature Engineering:** SQLite (Common Table Expressions, Window Functions)
* **Machine Learning & Evaluation:** Python, Scikit-learn (Balanced Random Forest, PR-AUC, Threshold Tuning)
* **Graph Analysis & BI:** NetworkX (Directed Money Mule Funnel), Power BI, Streamlit

## Pipeline Architecture
1. **Leakage Prevention & Filtering:** Isolated 83,324 high-risk `TRANSFER` and `CASH_OUT` transactions from 200,000 PaySim logs while excluding post-transaction balance columns to prevent simulator data leakage.
2. **SQL Behavioral & Mule Features:** Engineered `receiver_in_degree` (distinct senders per receiver), `receiver_total_volume`, `hour_of_day`, and `amount_vs_type_avg` using SQL CTEs and `OVER (PARTITION BY)` window functions.
3. **Imbalanced ML & ROI Tuning:** Trained a class-balanced Random Forest achieving a **0.1222 PR-AUC (68x lift over random guessing)** and tuned the probability threshold to `0.35` to prevent **10.11M** in fraud losses.
4. **Executive BI & Network Visualization:** Built an interactive Streamlit threshold simulator, a directed `NetworkX` mule funnel graph, and a Power BI Risk Triage Dashboard.

![Power BI Risk Dashboard](powerbi_dashboard.png)
