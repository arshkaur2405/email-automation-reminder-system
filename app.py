import streamlit as st
import pandas as pd
import plotly.express as px
import os
from datetime import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Email Automation System",
    page_icon="📧",
    layout="wide"
)

# ---------------- PATHS ----------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
REPORT_PATH = os.path.join(BASE_DIR, "outputs", "report.csv")
LOG_PATH = os.path.join(BASE_DIR, "logs", "app.log")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
    <style>
        .main-title {
            font-size:40px;
            font-weight:700;
            color:#4A90E2;
        }
        .sub-text {
            font-size:18px;
            color:gray;
        }
        .card {
            padding:20px;
            border-radius:12px;
            background-color:#f4f6f8;
            box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        }
    </style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown("<div class='main-title'>📧 Email Automation Dashboard</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-text'>Real-time monitoring system for automated email workflows</div>", unsafe_allow_html=True)

st.markdown("---")

# ---------------- SIDEBAR ----------------
st.sidebar.header("⚙ Controls")

if st.sidebar.button("🔄 Refresh Dashboard"):
    st.rerun()

show_logs = st.sidebar.checkbox("Show Logs", value=False)

# ---------------- LOAD DATA ----------------
def load_report():
    if os.path.exists(REPORT_PATH):
        return pd.read_csv(REPORT_PATH)
    return pd.DataFrame()

def load_logs():
    if os.path.exists(LOG_PATH):
        with open(LOG_PATH, "r") as f:
            return f.readlines()
    return []

df = load_report()

# ---------------- IF NO DATA ----------------
if df.empty:
    st.warning("⚠ No data found. Run main.py first.")
    st.stop()

# ---------------- KPI METRICS ----------------
total = len(df)
success = len(df[df["Status"] == "SUCCESS"])
failed = total - success

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"<div class='card'>📨 <h2>{total}</h2><p>Total Emails</p></div>", unsafe_allow_html=True)

with col2:
    st.markdown(f"<div class='card'>✅ <h2>{success}</h2><p>Success</p></div>", unsafe_allow_html=True)

with col3:
    st.markdown(f"<div class='card'>❌ <h2>{failed}</h2><p>Failed</p></div>", unsafe_allow_html=True)

st.markdown("---")

# ---------------- CHARTS ----------------
col4, col5 = st.columns(2)

with col4:
    st.subheader("📊 Success vs Failure")
    fig1 = px.pie(df, names="Status", color_discrete_sequence=["green", "red"])
    st.plotly_chart(fig1, use_container_width=True)

with col5:
    st.subheader("📌 Task Distribution")
    if "Task" in df.columns:
        fig2 = px.bar(df, x="Task", color="Status")
        st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# ---------------- TABLE ----------------
st.subheader("📄 Execution Report")

# Add status badges
def highlight_status(val):
    if val == "SUCCESS":
        return "background-color: #d4edda"
    else:
        return "background-color: #f8d7da"

def highlight_status(row):
    color = "background-color: #d4edda" if row["Status"] == "SUCCESS" else "background-color: #f8d7da"
    return [color if col == "Status" else "" for col in row.index]

styled_df = df.style.apply(highlight_status, axis=1)

st.dataframe(styled_df, use_container_width=True)

# ---------------- LOGS ----------------
if show_logs:
    st.markdown("---")
    st.subheader("🧾 System Logs")

    logs = load_logs()
    st.text_area("Logs", "".join(logs[-50:]), height=250)

# ---------------- FOOTER ----------------
st.markdown("---")
st.markdown("🚀 Built with Python + Streamlit | Email Automation System")
st.caption(f"Last updated: {datetime.now()}")
# ...