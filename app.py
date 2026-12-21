
import os
from datetime import datetime

import pandas as pd
import plotly.express as px
import streamlit as st

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Email Automation Dashboard",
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
        font-size: 38px;
        font-weight: 700;
        color: #4A90E2;
    }

    .sub-text {
        font-size: 16px;
        color: gray;
    }

    div[data-testid="stMetric"] {
        background-color: #f4f6f8;
        padding: 16px;
        border-radius: 12px;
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

st.sidebar.header("⚙️ Controls")

if st.sidebar.button("🔄 Refresh Dashboard"):
    st.rerun()

show_logs = st.sidebar.checkbox("Show System Logs", value=False)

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

# ---------------- EMPTY REPORT ----------------

if df.empty:
    st.warning("No execution data found. Run main.py first.")
    st.stop()

if "Status" not in df.columns:
    st.error("The execution report does not contain a Status column.")
    st.stop()

# ---------------- STATUS COUNTS ----------------

total = len(df)

sent = int((df["Status"] == "SENT").sum())
dry_run = int((df["Status"] == "DRY RUN").sum())
scheduled = int((df["Status"] == "SCHEDULED").sum())
already_sent = int((df["Status"] == "ALREADY SENT").sum())

failed = int((df["Status"] == "FAILED").sum())

issues = int(
    df["Status"].isin([
        "FAILED",
        "MISSING TEMPLATE",
        "NO MATCHING CONTACT",
        "CANCELLED",
    ]).sum()
)

# ---------------- KPI DASHBOARD ----------------

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("📧 Total Reminders", total)

with col2:
    st.metric("✅ Successfully Sent", sent)

with col3:
    st.metric("🧪 Dry Run", dry_run)

with col4:
    st.metric("🕒 Scheduled", scheduled)

col5, col6, col7 = st.columns(3)

with col5:
    st.metric("🔁 Already Sent", already_sent)

with col6:
    st.metric("❌ Failed", failed)

with col7:
    st.metric("⚠️ Issues", issues)

st.markdown("---")

# ---------------- CHARTS ----------------

chart1, chart2 = st.columns(2)

with chart1:

    st.subheader("📊 Execution Status")

    status_counts = (
        df["Status"]
        .value_counts()
        .reset_index()
    )

    status_counts.columns = ["Status", "Count"]

    fig1 = px.pie(
        status_counts,
        names="Status",
        values="Count",
        title="Reminder Status Breakdown",
        hole=0.35
    )

    st.plotly_chart(fig1, use_container_width=True)

with chart2:

    st.subheader("📌 Task Distribution")

    if "Task" in df.columns:

        fig2 = px.bar(
            df,
            x="Task",
            color="Status",
            title="Tasks by Execution Status",
            barmode="group"
        )

        st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# ---------------- STATUS FILTER ----------------

st.subheader("📋 Reminder Execution Report")

available_statuses = sorted(df["Status"].dropna().unique())

selected_statuses = st.multiselect(
    "Filter by status",
    options=available_statuses,
    default=available_statuses
)

filtered_df = df[
    df["Status"].isin(selected_statuses)
]

# ---------------- STATUS COLOURS ----------------

def highlight_status(row):

    colors = {
        "SENT": "background-color: #d4edda",
        "DRY RUN": "background-color: #fff3cd",
        "SCHEDULED": "background-color: #dbeafe",
        "ALREADY SENT": "background-color: #e9d5ff",
        "FAILED": "background-color: #f8d7da",
        "MISSING TEMPLATE": "background-color: #f8d7da",
        "NO MATCHING CONTACT": "background-color: #f8d7da",
        "CANCELLED": "background-color: #e5e7eb",
    }

    color = colors.get(row["Status"], "")

    return [
        color if column == "Status" else ""
        for column in row.index
    ]


styled_df = filtered_df.style.apply(
    highlight_status,
    axis=1
)

st.dataframe(
    styled_df,
    use_container_width=True,
    hide_index=True
)

# ---------------- DOWNLOAD REPORT ----------------

st.download_button(
    label="⬇️ Download Execution Report",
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

st.caption(f"Dashboard last refreshed: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
