import streamlit as st
import numpy as np
import pandas as pd

st.set_page_config(page_title="CapEx Evaluation Dashboard", layout="wide")

st.title("📊 Capital Expenditure (CapEx) Evaluation Tool")
st.write("Evaluate investment proposals using ROI, utilization, maintenance history, and risk scoring.")

st.sidebar.header("📌 Input Parameters")

investment_cost = st.sidebar.number_input("Initial Investment Cost ($)", min_value=0.0, value=100000.0)
annual_savings = st.sidebar.number_input("Expected Annual Savings ($)", min_value=0.0, value=25000.0)
project_life = st.sidebar.number_input("Project Life (Years)", min_value=1, value=5)

utilization_rate = st.sidebar.slider("Asset Utilization Rate (%)", 0, 100, 70)
maintenance_cost = st.sidebar.number_input("Annual Maintenance Cost ($)", min_value=0.0, value=5000.0)

downtime_days = st.sidebar.number_input("Annual Downtime (Days)", min_value=0, value=10)
historical_failures = st.sidebar.number_input("Past Failures (last 3 years)", min_value=0, value=2)

# ---- ROI CALCULATION ----
total_benefit = (annual_savings * project_life) - (maintenance_cost * project_life)
roi = ((total_benefit - investment_cost) / investment_cost) * 100

# Payback period
net_annual_benefit = annual_savings - maintenance_cost
payback_period = investment_cost / net_annual_benefit if net_annual_benefit > 0 else np.inf

# ---- RISK SCORING ----
risk_score = 0

if utilization_rate < 50:
    risk_score += 30
elif utilization_rate < 75:
    risk_score += 15

if maintenance_cost > (0.2 * investment_cost / project_life):
    risk_score += 20

if downtime_days > 15:
    risk_score += 25
elif downtime_days > 5:
    risk_score += 10

risk_score += historical_failures * 10

risk_level = (
    "Low Risk" if risk_score < 30 else
    "Moderate Risk" if risk_score < 60 else
    "High Risk"
)

# ---- DECISION LOGIC ----
if roi > 20 and risk_score < 60:
    decision = "✅ APPROVE"
elif roi > 10 and risk_score < 80:
    decision = "⚠️ REVIEW BEFORE APPROVAL"
else:
    decision = "❌ REJECT / REVISE"

# ---- OUTPUT ----
col1, col2, col3 = st.columns(3)

col1.metric("ROI (%)", f"{roi:.2f}")
col2.metric("Payback Period (Years)", f"{payback_period:.2f}")
col3.metric("Risk Level", risk_level)

st.subheader("📌 Decision Recommendation")
st.markdown(f"### {decision}")

st.subheader("📊 Summary Table")

data = {
    "Investment Cost": [investment_cost],
    "Annual Savings": [annual_savings],
    "Maintenance Cost": [maintenance_cost],
    "Utilization Rate": [utilization_rate],
    "Downtime (Days)": [downtime_days],
    "Failures": [historical_failures],
    "ROI (%)": [roi],
    "Risk Score": [risk_score],
}

df = pd.DataFrame(data)
st.dataframe(df, use_container_width=True)

st.subheader("📉 Interpretation")
st.write(
    "This tool combines financial return (ROI), operational efficiency (utilization, downtime), "
    "and historical reliability (failures, maintenance) to generate a structured CapEx recommendation."
)