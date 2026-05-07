import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px


def analytics_page():

    st.title("📊 Healthcare Analytics")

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

    # =========================
    # SIDEBAR FILTERS
    # =========================

    st.sidebar.header("🔍 Analytics Filters")

    city = st.sidebar.multiselect(
        "Select City",
        data["city"].unique(),
        default=data["city"].unique()
    )

    disease = st.sidebar.multiselect(
        "Select Disease",
        data["disease"].unique(),
        default=data["disease"].unique()
    )

    date_range = st.sidebar.date_input(
        "Select Date Range",
        [
            data["date"].min(),
            data["date"].max()
        ]
    )

    # =========================
    # FILTER DATA
    # =========================

    filtered = data[
        (data["city"].isin(city)) &
        (data["disease"].isin(disease)) &
        (data["date"] >= pd.to_datetime(date_range[0])) &
        (data["date"] <= pd.to_datetime(date_range[1]))
    ]

    # =========================
    # FILTER SUMMARY
    # =========================

    st.markdown(f"""
    ### 📌 Active Filters

    **Cities:** {', '.join(city)}

    **Diseases:** {', '.join(disease)}
    """)

    # =========================
    # TREND GRAPH
    # =========================

    st.subheader("📈 Trend Over Time")

    trend = filtered.groupby("date")[
        ["active", "recovered", "death"]
    ].sum().reset_index()

    fig1 = px.line(
        trend,
        x="date",
        y=["active", "recovered", "death"]
    )

    st.plotly_chart(fig1, use_container_width=True)

    # =========================
    # DISEASE COMPARISON
    # =========================

    st.subheader("🦠 Disease Comparison")

    disease_comp = (
        filtered.groupby("disease")[["active"]]
        .sum()
        .reset_index()
    )

    fig2 = px.bar(
        disease_comp,
        x="disease",
        y="active",
        color="disease",
        text_auto=True
    )

    st.plotly_chart(fig2, use_container_width=True)

    # =========================
    # CITY ANALYSIS
    # =========================

    st.subheader("🏙️ City-wise Analysis")

    city_comp = (
        filtered.groupby("city")[["active"]]
        .sum()
        .reset_index()
    )

    fig3 = px.bar(
        city_comp,
        x="city",
        y="active",
        color="city",
        text_auto=True
    )

    st.plotly_chart(fig3, use_container_width=True)

    # =========================
    # PIE CHART
    # =========================

    st.subheader("📊 Case Distribution")

    latest = filtered.groupby("date").sum().iloc[-1]

    fig4 = px.pie(
        names=["active", "recovered", "death"],
        values=[
            latest["active"],
            latest["recovered"],
            latest["death"]
        ]
    )

    st.plotly_chart(fig4)

    # =========================
    # HEATMAP
    # =========================

    st.subheader("🔥 Heatmap")

    pivot = filtered.pivot_table(
        index="city",
        columns="disease",
        values="active",
        aggfunc="sum",
        fill_value=0
    )

    fig5 = px.imshow(
        pivot,
        text_auto=True
    )

    st.plotly_chart(fig5, use_container_width=True)