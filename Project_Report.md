# Executive Risk & Compliance Report: Financial Crime & Money Mule Detection System

**Prepared by:** Arti Takle (BSc Computer Science | MBA – Business Analytics)  
**Domain:** Financial Crime (AML/CFT), Transaction Monitoring & Fraud Risk Analytics  
**Tech Stack:** SQL (SQLite CTEs & Window Functions), Python (Scikit-learn, NetworkX), Power BI, Streamlit  

---

## 1. Executive Summary & Business Problem
Financial institutions and digital payment platforms face escalating losses from account takeovers (ATOs) and coordinated money mule networks. Because legitimate transactions account for over **99.8%** of payment volume, traditional rule-based monitoring systems create severe **false-positive alert fatigue** for compliance investigators while still missing high-value, rapid cash-out attacks.

**Objective:** Build an end-to-end transaction monitoring pipeline that isolates high-risk payment flows, engineers behavioral money-mule indicators in SQL, scores fraud risk using imbalanced Machine Learning, and optimizes alert thresholds to maximize prevented financial loss.

---

## 2. Dataset & Data Hygiene Methodology
* **Data Source:** PaySim Mobile Money Transaction Logs (200,000 simulated enterprise payment records across `TRANSFER`, `CASH_OUT`, `PAYMENT`, `CASH_IN`, and `DEBIT`).
* **Risk-Based Scope Reduction:** Exploratory analysis confirmed that fraudulent activity occurs exclusively within **`TRANSFER`** and **`CASH_OUT`** flows. Filtering to these channels reduced noise by **58.3%**, isolating **83,324 high-risk transactions** (containing **147 confirmed frauds**, a **0.18% base rate**).
* **Data Leakage Prevention:** Post-transaction balance fields (`oldbalanceOrg`, `newbalanceOrig`, `oldbalanceDest`, `newbalanceDest`) were deliberately excluded prior to modeling. In simulated banking logs, canceled fraud transactions automatically zero out balances—retaining them creates artificial 99% accuracy scores that fail in live production environments.

---

## 3. SQL Feature Engineering (Behavioral & Network Velocity)
Using SQL Common Table Expressions (`WITH` clauses) and analytical window functions (`OVER (PARTITION BY)`), four domain-specific risk indicators were engineered:

| Engineered Feature | SQL Logic | Financial Crime Rationale |
| :--- | :--- | :--- |
| **`receiver_in_degree`** | `COUNT(DISTINCT nameOrig)` grouped by `nameDest` | Identifies **Money Mule accounts** collecting stolen funds from multiple unrelated victim senders. |
| **`receiver_total_volume`** | `SUM(amount)` grouped by `nameDest` | Measures cumulative illicit fund concentration in high-risk destination accounts. |
| **`amount_vs_type_avg`** | `amount / AVG(amount) OVER (PARTITION BY type)` | Captures sudden transaction size spikes relative to normal channel averages. |
| **`hour_of_day`** | `step % 24` | Detects off-peak night-hour transfers when automated bot attacks peak and customer monitoring is lowest. |

---

## 4. Model Architecture & Imbalanced Evaluation
* **Validation Strategy:** 80/20 Stratified Train-Test Split (`66,659` training flows / `16,665` out-of-sample test flows), preserving the exact **0.18%** fraud prevalence.
* **Algorithm:** Depth-constrained, class-balanced Random Forest (`n_estimators=100`, `max_depth=10`, `class_weight="balanced"`) to prevent overfitting on rare fraud instances.
* **Primary Evaluation Metric (PR-AUC):** Standard accuracy is misleading on 99.8% imbalanced data. Evaluated via **Precision-Recall Area Under the Curve (PR-AUC)**, the model achieved **0.1222** against a random baseline of **0.0018**—representing a **68x lift over random guessing**.
* **Key Risk Drivers (Feature Importance):** `hour_of_day` (**25.9%**), `amount_vs_type_avg` (**25.7%**), and `amount` (**25.0%**) emerged as the strongest behavioral signals, followed by `receiver_total_volume` (**12.9%**) and `receiver_in_degree` (**7.5%**).

---

## 5. Business ROI & Threshold Optimization (MBA Decision Framework)
In compliance operations, missing a high-value fraudulent transfer carries far greater financial and regulatory cost than reviewing an additional alert. Testing multiple probability cutoffs on the **16,665 out-of-sample test transactions** yielded the following operational trade-off:

| Risk Cutoff | Total Alerts Raised | Alert Reduction vs. Manual Review | Fraud Loss Prevented | Operational Recommendation |
| :--- | :--- | :--- | :--- | :--- |
| **0.50 (Default)** | 29 alerts | 99.8% reduction | Lower recall on mid-tier mules | Too conservative; misses high-value transfers. |
| **0.35 (Selected)** | **75 alerts** | **99.5% reduction** | **10.11M prevented** | **Optimal balance of loss prevention and L1 analyst capacity.** |
| **0.25 (Aggressive)** | Higher volume | ~99.0% reduction | Marginal gain in recall | Increases false customer friction and review overhead. |

---

## 6. Network Graph & Executive BI Deliverables
1. **Money Mule Funnel Visualization (`NetworkX`):** Constructed directed transaction graphs (`nameOrig -> nameDest`) exposing star-topology mule hubs receiving funds from up to **50+ distinct senders** prior to cash-out.
2. **Power BI Risk Triage Dashboard:** Built an executive monitoring view tracking **16.665K analyzed flows**, **75 prioritized alerts**, **10.11M in prevented fraud losses**, hourly attack spikes, and top 10 suspected mule accounts.
3. **Interactive Streamlit Simulator:** Deployed a web application allowing risk managers to adjust probability cutoffs in real time and inspect flagged transactions.

---

## 7. Production Limitations & Future Roadmap
* **Multi-Hop Laundering Chains:** Current SQL `GROUP BY` aggregations detect 1-hop funneling (`Victim -> Mule`). Future production scaling would migrate entities (`Customer`, `Account`, `Device/IP`) into a **Neo4j Graph Database** to trace multi-hop layering rings (`Victim -> Mule 1 -> Mule 2 -> Cash Out`).
* **Out-of-Time Validation & Automated SAR Drafting:** Upgrade validation to strict temporal splits and integrate a policy-grounded LLM workflow to auto-draft Suspicious Activity Reports (SARs) for L2 compliance sign-off.
