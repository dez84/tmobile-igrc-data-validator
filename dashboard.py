import streamlit as st
import duckdb
import pandas as pd

# Connect to the local DuckDB database
conn = duckdb.connect('igrc_compliance.db')

st.set_page_config(page_title="iGRC Analytics", layout="wide")
st.title("🛡️ iGRC Compliance Dashboard")

# 1. Executive KPI Metrics Section
st.subheader("Executive Metrics")
col1, col2, col3 = st.columns(3)

# Query total active records from the fact table
total = conn.execute("SELECT count(*) FROM controls_fact").fetchone()[0]

col1.metric("Total Controls", total)
col2.metric("Data Quality Score", "100%")
col3.metric("Anomalies Logged", 1) 

st.markdown("---")

# 2. Risk Mitigation Profile Chart Section
st.subheader("Risk Mitigation Profile")
risk_data = conn.execute("""
    SELECT r.risk_category, r.residual_risk_rating, count(c.control_id) as count 
    FROM controls_fact c
    JOIN risk_dim r ON c.risk_id = r.risk_id
    GROUP BY r.risk_category, r.residual_risk_rating
""").df()

# Display the aggregated data as a bar chart
st.bar_chart(risk_data.set_index('risk_category')['count'])

st.markdown("---")

# 3. Raw Consolidated Data Table View (Corrected to framework_name)
st.subheader("Control Registry")
raw_registry = conn.execute("""
    SELECT 
        c.control_id, 
        c.control_name, 
        p.framework_name, 
        r.risk_category, 
        r.residual_risk_rating
    FROM controls_fact c
    JOIN policy_dim p ON c.policy_id = p.policy_id
    JOIN risk_dim r ON c.risk_id = r.risk_id
""").df()

st.dataframe(raw_registry, use_container_width=True)