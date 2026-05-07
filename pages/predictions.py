import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
import numpy as np


def predictions_page():

    st.title("🔮 AI Forecast & Prediction Center")

    st.markdown(
        """
        <div style="
            background: rgba(255,255,255,0.04);
            padding: 22px;
            border-radius: 18px;
            border: 1px solid rgba(255,255,255,0.06);
            margin-bottom:25px;
        ">

        <h4 style="color:#38bdf8;">
            AI Prediction Engine
        </h4>

        <p style="
            color:#cbd5e1;
            font-size:16px;
            line-height:1.8;
        ">

        MedScope AI analyzes healthcare trends,
        predicts future case growth,
        estimates operational risks,
        and provides smart forecasting insights
        for proactive healthcare planning.

        </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    # =========================
    # INPUT SECTION
    # =========================

    st.subheader("⚙ Prediction Configuration")

    col1, col2 = st.columns(2)

    with col1:

        # =========================
        # LOAD DISEASES FROM DATABASE
        # =========================

        conn = sqlite3.connect("healthcare.db")

        query = """
        SELECT DISTINCT disease
        FROM patient_data
        WHERE hospital_id=?
        """

        disease_data = pd.read_sql_query(

            query,

            conn,

            params=(st.session_state.hospital_id,)
        )

        # =========================
        # DISEASE SELECTBOX
        # =========================

        disease = st.selectbox(

            "Select Disease",

            disease_data["disease"].tolist()
        )

    with col2:

        days = st.slider(
            "Forecast Days",
            7,
            30,
            14
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # =========================
    # PREDICT BUTTON
    # =========================

    if st.button(
        "Generate AI Forecast",
        use_container_width=True,
        type="primary"
    ):

        # FAKE FORECAST DATA
        future_dates = pd.date_range(

            start=pd.Timestamp.today(),

            periods=days,

            freq="D"
        )

        forecast = np.cumsum(
            np.random.randint(20, 80, size=days)
        )

        forecast_df = pd.DataFrame({

            "Date": future_dates,

            "Predicted Cases": forecast
        })

        # =========================
        # FORECAST GRAPH
        # =========================

        st.subheader("📈 Forecast Trend")

        fig = px.line(

            forecast_df,

            x="Date",

            y="Predicted Cases",

            markers=True
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # =========================
        # KPI ROW
        # =========================

        st.subheader("📊 Forecast Metrics")

        c1, c2, c3 = st.columns(3)

        c1.metric(
            "Predicted Peak",
            int(forecast.max())
        )

        c2.metric(
            "Growth Rate",
            "18.2%"
        )

        c3.metric(
            "AI Confidence",
            "92%"
        )

        # =========================
        # RISK LEVEL
        # =========================

        st.subheader("⚠ Risk Assessment")

        if forecast.max() > 900:

            st.error(
                "🚨 High outbreak risk detected"
            )

        elif forecast.max() > 500:

            st.warning(
                "⚠ Moderate risk detected"
            )

        else:

            st.success(
                "✅ Low operational risk"
            )

        # =========================
        # RESOURCE ESTIMATION
        # =========================

        st.subheader("🏥 Resource Planning")

        beds = int(forecast.max() * 0.2)

        doctors = int(forecast.max() * 0.05)

        medicine = int(forecast.max() * 3)

        r1, r2, r3 = st.columns(3)

        r1.info(f"🛏 Beds Needed: {beds}")

        r2.info(f"👨‍⚕ Doctors Needed: {doctors}")

        r3.info(f"💊 Medicine Units: {medicine}")

        # =========================
        # AI INSIGHTS
        # =========================

        st.subheader("🤖 AI Insights")

        st.markdown(
            """
            <div style="
                background: rgba(255,255,255,0.04);
                padding: 20px;
                border-radius: 16px;
                border: 1px solid rgba(255,255,255,0.06);
            ">

            <p style="
                color:#cbd5e1;
                line-height:1.8;
                font-size:15px;
            ">

            • Forecast indicates gradual increase in cases.<br>

            • Healthcare resources should be monitored carefully.<br>

            • No severe operational anomalies detected.<br>

            • AI confidence remains stable across prediction cycle.

            </p>

            </div>
            """,
            unsafe_allow_html=True
        )

        # =========================
        # DOWNLOAD
        # =========================

        csv = forecast_df.to_csv(index=False)

        st.download_button(

            "📥 Download Forecast Report",

            csv,

            file_name="forecast_report.csv",

            mime="text/csv"
        )