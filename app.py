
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

REPORT_PATH = os.path.join(
    BASE_DIR, "outputs", "report.csv"
)

LOG_PATH = os.path.join(
    BASE_DIR, "logs", "app.log"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
    .main-title {
        font-size: 40px;
        font-weight: 700;
        color: #4A90E2;
    }

    .sub-text {
        font-size: 18px;
        color: gray;
    }

    .card {
        padding: 20px;
        border-radius: 12px;
        background-color: #f4f6f8;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------

st.markdown(
    "<div class='main-title'>📧 Email Automation Dashboard</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='sub-text'>Monitoring and reporting for automated email workflows</div>",
    unsafe_allow_html=True
)

st.markdown("---")

# ---------------- SIDEBAR ----------------

st.sidebar.header("⚙ Controls")

if st.sidebar.button("🔄 Refresh Dashboard"):
    st.rerun()

show_logs = st.sidebar.checkbox("Show Logs", value=False)

# ---------------- LOAD DATA ----------------

def load_report():
    if os.path.exists(REPORT_PATH):
        try:
            return pd.read_csv(REPORT_PATH)
        except Exception as error:
            st.error(f"Could not read report: {error}")

    return pd.DataFrame()


def load_logs():
    if os.path.exists(LOG_PATH):
        with open(LOG_PATH, "r", encoding="utf-8") as file:
            return file.readlines()

    return []


df = load_report()

# ---------------- IF NO DATA ----------------

if df.empty:
    st.warning("⚠ No execution data found. Run main.py first.")
    st.stop()

# ---------------- STATUS METRICS ----------------

total = len(df)

sent = len(df[df["Status"] == "SENT"])

dry_run = len(df[df["Status"] == "DRY RUN"])

issues = len(
    df[
        ~df["Status"].isin(["SENT", "DRY RUN"])
    ]
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("📨 Total Emails", total)

with col2:
    st.metric("✅ Actually Sent", sent)

with col3:
    st.metric("🧪 Dry Run", dry_run)

with col4:
    st.metric("⚠ Issues", issues)

st.markdown("---")

# ---------------- CHARTS ----------------

col5, col6 = st.columns(2)

with col5:
    st.subheader("📊 Execution Status")

    status_counts = df["Status"].value_counts().reset_index()
    status_counts.columns = ["Status", "Count"]

    fig1 = px.pie(
        status_counts,
        names="Status",
        values="Count",
        title="Email Execution Breakdown"
    )

    st.plotly_chart(fig1, use_container_width=True)

with col6:
    st.subheader("📌 Task Distribution")

    if "Task" in df.columns:
        fig2 = px.bar(
            df,
            x="Task",
            color="Status",
            title="Tasks by Execution Status"
        )

        st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# ---------------- EXECUTION REPORT ----------------

st.subheader("📄 Execution Report")

def highlight_status(row):

    if row["Status"] == "SENT":
        color = "background-color: #d4edda"

    elif row["Status"] == "DRY RUN":
        color = "background-color: #fff3cd"

    else:
        color = "background-color: #f8d7da"

    return [
        color if column == "Status" else ""
        for column in row.index
    ]


styled_df = df.style.apply(
    highlight_status,
    axis=1
)

st.dataframe(
    styled_df,
    use_container_width=True
)

# ---------------- DOWNLOAD REPORT ----------------

st.download_button(
    label="⬇ Download Execution Report",
    data=df.to_csv(index=False).encode("utf-8"),
    file_name="email_execution_report.csv",
    mime="text/csv"
)

# ---------------- LOGS ----------------

if show_logs:

    st.markdown("---")
    st.subheader("🧾 System Logs")

    logs = load_logs()

    st.text_area(
        "Recent Logs",
        "".join(logs[-50:]),
        height=250
    )

# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    "🚀 Built with Python + Streamlit | Email Automation System"
)

st.caption(f"Last updated: {datetime.now()}")