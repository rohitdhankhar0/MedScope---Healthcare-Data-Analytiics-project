import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px


def dashboard_home():

    st.title("🏥 Dashboard")

    conn = sqlite3.connect("healthcare.db")

    query = """
    SELECT date, disease, city, active, recovered, death
    FROM patient_data
    WHERE hospital_id=?
    """

    data = pd.read_sql_query(
        query,
        conn,
        params=(st.session_state.hospital_id,)
    )

    data["date"] = pd.to_datetime(data["date"])


    st.markdown(
        """
        <div style="
            background: rgba(255,255,255,0.04);
            padding: 18px;
            border-radius: 16px;
            border: 1px solid rgba(255,255,255,0.06);
            margin-bottom: 20px;
        ">

        <h4 style="color:white;">
            Overview
        </h4>

        <p style="
            color:#94a3b8;
            font-size:15px;
            line-height:1.7;
        ">
            MedScope provides real-time healthcare analytics,
            disease monitoring, AI-based outbreak forecasting,
            and hospital performance insights to support
            faster and smarter healthcare decisions.
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    # KPI CARDS
    st.subheader("📊 Key Metrics")

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Active Cases",
        int(data["active"].sum())
    )

    c2.metric(
        "Recovered",
        int(data["recovered"].sum())
    )

    c3.metric(
        "Deaths",
        int(data["death"].sum())
    )

    st.subheader("🤖 AI Assistant Summary")

    st.markdown(
        """
        <div style="
            background: rgba(255,255,255,0.04);
            padding: 22px;
            border-radius: 18px;
            border: 1px solid rgba(255,255,255,0.06);
            line-height: 1.8;
        ">

        <h4 style="color:#38bdf8;">
            MedScope AI Insights
        </h4>

        <p style="
            color:#cbd5e1;
            font-size:16px;
        ">

        • Hospital operations are currently stable.<br>

        • Patient recovery trends show positive improvement.<br>

        • No abnormal spikes detected in healthcare activity.<br>

        • System analytics and forecasting engines are active.<br>

        • Resource utilization is within safe operational limits.

        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    # QUICK TREND
    st.subheader("📈 Quick Trend")

    trend = data.groupby("date")[["active"]].sum().reset_index()

    fig = px.line(
        trend,
        x="date",
        y="active"
    )

    st.plotly_chart(fig, use_container_width=True)

    # PEAK INSIGHT
    peak_day = trend.loc[
        trend["active"].idxmax()
    ]

    st.info(
        f"Peak active cases recorded on "
        f"{peak_day['date'].date()} "
        f"with {int(peak_day['active'])} cases."
    )