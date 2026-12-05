import streamlit as st
import pandas as pd
import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

st.set_page_config(page_title="FinCrime & Money Mule Detection", layout="wide")

st.title("Financial Crime & Money Mule Detection System")
st.markdown("**SQL Behavioral Engineering + Balanced Random Forest + NetworkX Graph Analysis (PaySim)**")

@st.cache_data
def load_data():
    return pd.read_csv("paysim_scored_alerts.csv")

df = load_data()

# Sidebar Threshold Slider for MBA Cost-Benefit Analysis
st.sidebar.header("Risk Threshold Tuning")
threshold = st.sidebar.slider(
    "Select Fraud Probability Cutoff",
    min_value=0.10,
    max_value=0.80,
    value=0.35,
    step=0.05
)

preds = (df["fraud_prob"] >= threshold).astype(int)
actual = df["actual_fraud"].astype(int)

# Calculate Confusion Matrix & Metrics using pure NumPy/Pandas
tp = int(((preds == 1) & (actual == 1)).sum())
fp = int(((preds == 1) & (actual == 0)).sum())
fn = int(((preds == 0) & (actual == 1)).sum())

prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
rec = tp / (tp + fn) if (tp + fn) > 0 else 0.0

fraud_saved = df[(actual == 1) & (preds == 1)]["amount"].sum()
fraud_missed = df[(actual == 1) & (preds == 0)]["amount"].sum()

# KPI Metrics Row
col1, col2, col3, col4 = st.columns(4)
col1.metric("Alerts Raised", f"{tp + fp:,}", f"{fp} False Blocks")
col2.metric("Precision (Alert Quality)", f"{prec*100:.1f}%")
col3.metric("Recall (Fraud Catch Rate)", f"{rec*100:.1f}%")
col4.metric("Fraud Loss Prevented", f"{fraud_saved:,.0f}", f"-{fraud_missed:,.0f} Missed", delta_color="normal")

st.divider()

# Two-Column Layout: Top Mule Table + NetworkX Graph
left_col, right_col = st.columns([1.1, 1])

with left_col:
    st.subheader("Top Flagged High-Risk Transactions")
    flagged_df = df[preds == 1].sort_values(by="fraud_prob", ascending=False)
    display_cols = ["nameOrig", "nameDest", "amount", "hour_of_day", "receiver_in_degree", "fraud_prob", "actual_fraud"]
    st.dataframe(flagged_df[display_cols].head(15), use_container_width=True)

with right_col:
    st.subheader("Money Mule Network Funnel")
    top_mule = df.sort_values("receiver_in_degree", ascending=False).iloc[0]["nameDest"]
    mule_tx = df[df["nameDest"] == top_mule].head(15)

    G = nx.from_pandas_edgelist(mule_tx, source="nameOrig", target="nameDest", create_using=nx.DiGraph())
    colors = ["salmon" if node == top_mule else "skyblue" for node in G.nodes()]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    nx.draw(G, with_labels=True, node_color=colors, node_size=1400, font_size=7, font_weight="bold", arrows=True, ax=ax)
    ax.set_title(f"Senders Funneling into Mule: {top_mule}", fontsize=10)
    st.pyplot(fig)
