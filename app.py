import streamlit as st
from auth import (
    authenticate_user,
    register_page,
    reset_password_page
)
from dashboard import dashboard

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="MedScope",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# PREMIUM CSS
# =========================
def load_css():

    st.markdown("""
    <style>

    /* MAIN APP */
    .stApp {

        background-color: #0f172a;
        color: white;
        font-family: 'Segoe UI', sans-serif;
        height: 100vh;
        overflow: hidden;
    }
                
    /* REMOVE SCROLLBAR */

    html, body, [class*="css"]  {

        overflow: hidden;
    }

    /* SIDEBAR */
    section[data-testid="stSidebar"] {
        background-color: #111827;
        border-right: 1px solid #1e293b;
    }

    /* TITLE */
    .title {
        font-size: 48px;
        font-weight: 700;
        color: #f8fafc;
        margin-top: 10px;
    }

    /* SUBTITLE */
    .subtitle {
        font-size: 18px;
        color: #94a3b8;
        margin-bottom: 25px;
    }

    /* LOGIN CONTAINER */
    .login-box {
        background: linear-gradient(145deg, #1e293b, #0f172a);
        padding: 30px;
        border-radius: 25px;
        border: 1px solid #334155;
        box-shadow: 0px 8px 25px rgba(0,0,0,0.25);
        margin-top: 20px;
    }


    /* PRIMARY LOGIN BUTTON */

    div[data-testid="stButton"] button[kind="primary"] {

        width: 100%;

        height: 58px;

        border-radius: 14px;

        border: none;

        background: linear-gradient(
            90deg,
            #38bdf8,
            #0ea5e9
        );

        color: white;

        font-size: 18px;

        font-weight: bold;

        transition: 0.3s;
    }

    div[data-testid="stButton"] button[kind="primary"]:hover {

        transform: scale(1.02);

        box-shadow: 0px 4px 20px rgba(56,189,248,0.4);
    }
                
    /* REGISTER TEXT BUTTON */

    div[data-testid="stButton"] button[kind="secondary"] {

        background: transparent !important;

        border: none !important;

        color: #38bdf8 !important;

        font-size: 16px !important;

        font-weight: bold !important;

        box-shadow: none !important;

        padding: 0px !important;

        height: auto !important;
    }

    .stButton > button:hover {

        transform: scale(1.02);

        box-shadow: 0px 4px 20px rgba(56,189,248,0.4);
    }

    .stButton>button:hover {
        transform: scale(1.03);
        box-shadow: 0px 4px 20px rgba(56,189,248,0.4);
    }

    /* INPUT BOXES */

    .stTextInput > div > div > input {

        background-color: #1e293b !important;

        color: white !important;

        border-radius: 14px !important;

        border: 1px solid #334155 !important;

        font-size: 18px !important;

        padding: 14px 16px !important;

        min-height: 58px !important;

        box-sizing: border-box !important;
    }

    /* FIX PLACEHOLDER */

    .stTextInput input::placeholder {

        color: #94a3b8 !important;

        opacity: 1 !important;
    }

    /* SELECTBOX */
    .stSelectbox div[data-baseweb="select"] {
        background-color: #1e293b;
        border-radius: 10px;
    }


    /* SIDEBAR TITLE */
    .sidebar-title {
        font-size: 28px;
        font-weight: bold;
        color: white;
    }

    /* DIVIDER */
    hr {
        border: 1px solid #1e293b;
    }
                
    /* GLASS LOGIN CARD */

    [data-testid="stVerticalBlock"]:has(.glass-login) {

        background: rgba(17, 24, 39, 0.55);

        backdrop-filter: blur(14px);

        -webkit-backdrop-filter: blur(14px);

        padding: 55px;

        border-radius: 30px;

        border: 1px solid rgba(255,255,255,0.08);

        box-shadow: 0 8px 32px rgba(0,0,0,0.35);

    }
                
    /* REGISTER BUTTON */

    div[data-testid="stButton"] button[kind="secondary"] {

        background: transparent !important;

        border: none !important;

        color: #38bdf8 !important;

        font-size: 16px !important;

        font-weight: bold !important;

        box-shadow: none !important;

        padding-top: 0px !important;
    }
                

    /* SIDEBAR */

    section[data-testid="stSidebar"] {

        background: linear-gradient(
            180deg,
            #071126,
            #0b1730
        );

        border-right: 1px solid rgba(255,255,255,0.06);
    }

    /* OPTION MENU CONTAINER */

    div[data-testid="stSidebar"] .nav-link {

        margin-top: 8px;

        border-radius: 14px;

        padding: 14px 18px;

        font-size: 17px;

        font-weight: 500;

        transition: all 0.3s ease;

        background: transparent;
    }

    /* HOVER EFFECT */

    div[data-testid="stSidebar"] .nav-link:hover {

        background: rgba(56,189,248,0.12);

        transform: translateX(4px);

        color: #38bdf8;
    }

    /* ACTIVE TAB */

    div[data-testid="stSidebar"] .nav-link.active {

        background: linear-gradient(
            90deg,
            #2563eb,
            #38bdf8
        );

        color: white !important;

        font-weight: 600;

        box-shadow: 0 4px 18px rgba(56,189,248,0.35);
    }

    /* ICONS */

    div[data-testid="stSidebar"] .nav-link i {

        font-size: 18px;

        margin-right: 10px;
    }

    /* SIDEBAR TITLE */

    .sidebar-title {

        font-size: 28px;

        font-weight: bold;

        color: white;

        margin-bottom: 25px;
    }
                
    /* HIDE DEFAULT STREAMLIT MULTIPAGE SIDEBAR */

    [data-testid="stSidebarNav"] {
        display: none;
    }
                


    </style>
    """, unsafe_allow_html=True)


load_css()



# =========================
# SESSION STATE
# =========================
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "hospital_id" not in st.session_state:
    st.session_state.hospital_id = None

if "auth_mode" not in st.session_state:
    st.session_state.auth_mode = "Login"

if "reset_mode" not in st.session_state:
    st.session_state.reset_mode = False

# =========================
# HIDE SIDEBAR ON LOGIN PAGE
# =========================

if not st.session_state.logged_in:

    st.markdown("""
    <style>

    [data-testid="stSidebar"] {
        margin-left: -21rem;
    }

    </style>
    """, unsafe_allow_html=True)

else:

    st.markdown("""
    <style>

    [data-testid="stSidebar"] {
        margin-left: 0rem;
    }

    </style>
    """, unsafe_allow_html=True)

if not st.session_state.logged_in:

    query_params = st.query_params

    if "register" in query_params:

        st.session_state.auth_mode = "Register"

# =========================
# TOP LEFT BRANDING
# =========================

    col1, col2 = st.columns([0.6, 8])

    with col1:
        st.image("assets/logo.png", width=85)

    with col2:

        st.markdown(
            """
            <h1 style="
                color:white;
                margin-bottom:0px;
                margin-top:-15px;
                font-size:42px;
                font-weight:bold;
            ">
                MedScope
            </h1>

            <p style="
                color:#94a3b8;
                margin-top:-10px;
                font-size:16px;
            ">
                Smart Healthcare Analytics Platform
            </p>
            """,
            unsafe_allow_html=True
        )
        

    if st.session_state.reset_mode:

        left, center, right = st.columns([1, 1.8, 1])

        with center:

            st.markdown(
                '<div class="glass-login"></div>',
                unsafe_allow_html=True
            )

            reset_password_page()


    elif st.session_state.auth_mode == "Login":

        # =========================
        # LOGIN CARD
        # =========================

        left, center, right = st.columns([1, 1.8, 1])

        with center:

            st.markdown(
                '<div class="glass-login"></div>',
                unsafe_allow_html=True
            )

            # TITLE
            st.markdown(
                """
                <h1 style="
                    text-align:center;
                    color:white;
                    margin-top:-35px;
                    margin-bottom:20px;
                    font-size:56px;
                    font-weight:bold;
                ">
                    User Login
                </h1>
                """,
                unsafe_allow_html=True
            )

            # USERNAME
            username = st.text_input(
                "Username",
                placeholder="Enter Username",
                label_visibility="collapsed"
            )

            # PASSWORD
            password = st.text_input(
                "Password",
                placeholder="Enter Password",
                type="password",
                label_visibility="collapsed"
            )

            # FORGOT PASSWORD TEXT

            forgot_col1, forgot_col2 = st.columns([3.5, 1.5])

            with forgot_col2:

                if st.button(
                    "Forgot Password?",
                    type="secondary",
                    key="forgot_password"
                ):

                    st.session_state.reset_mode = True

                    st.rerun()

            st.markdown("<br>", unsafe_allow_html=True)

            # LOGIN BUTTON
            if st.button(
                "Login",
                type="primary",
                use_container_width=True
            ):

                hospital_id = authenticate_user(
                    username,
                    password
                )

                if hospital_id:

                    st.session_state.logged_in = True
                    st.session_state.hospital_id = hospital_id

                    st.success("Login Successful")

                    st.rerun()

                else:
                    st.error("Invalid Credentials")

            
            

            # REGISTER

            st.markdown(
                """
                <div style="
                    text-align:center;
                    color:#94a3b8;
                    font-size:16px;
                    margin-top:10px;
                    margin-bottom:-10px;
                ">
                    Do not have an account?
                </div>
                """,
                unsafe_allow_html=True
            )

            col1, col2, col3 = st.columns([1.4, 1, 1.4])

            with col2:

                if st.button(
                    "Register here",
                    type="secondary",
                    use_container_width=True
                ):

                    st.session_state.auth_mode = "Register"

                    st.rerun()

    else:

        left, center, right = st.columns([1, 1.8, 1])

        with center:

            st.markdown(
                '<div class="glass-login"></div>',
                unsafe_allow_html=True
            )

            register_page()

else:
    dashboard()