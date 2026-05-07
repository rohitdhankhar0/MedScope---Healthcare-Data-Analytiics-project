import streamlit as st

from streamlit_option_menu import option_menu

from pages.dashboard_home import dashboard_home
from pages.analytics import analytics_page
from pages.predictions import predictions_page
from pages.reports import reports_page


def dashboard():

    # HEADER
    col1, col2 = st.columns([1, 6])

    with col1:
        st.image("assets/logo.png", width=80)

    with col2:
        st.markdown(
            "## MedScope - Healthcare Analytics Dashboard"
        )

    # SIDEBAR
    with st.sidebar:

        selected = option_menu(

            menu_title="MedScope",

            options=[
                "Dashboard",
                "Analytics",
                "Predictions",
                "Reports",
                "Logout"
            ],

            icons=[
                "grid-fill",
                "bar-chart-fill",
                "activity",
                "file-earmark-text-fill",
                "box-arrow-left"
            ],

            menu_icon="heart-pulse-fill",

            default_index=0,

            styles={

                "container": {
                    "padding": "12px",
                    "background-color": "transparent",
                },

                "icon": {
                    "color": "white",
                    "font-size": "18px"
                },

                "nav-link": {
                    "font-size": "17px",
                    "text-align": "left",
                    "margin": "8px 0px",
                    "--hover-color": "rgba(56,189,248,0.15)",
                },

                "nav-link-selected": {
                    "background":
                    "linear-gradient(90deg,#2563eb,#38bdf8)",
                },
            }
        )

    # NAVIGATION
    if selected == "Dashboard":

        dashboard_home()

    elif selected == "Analytics":

        analytics_page()

    elif selected == "Predictions":

        predictions_page()

    elif selected == "Reports":

        reports_page()

    elif selected == "Logout":

        st.session_state.logged_in = False
        st.session_state.hospital_id = None

        st.rerun()