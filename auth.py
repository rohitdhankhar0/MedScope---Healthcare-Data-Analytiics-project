import streamlit as st
import sqlite3
import bcrypt
import time
import pandas as pd
import plotly.express as px

conn = sqlite3.connect("healthcare.db", check_same_thread=False)
cursor = conn.cursor()


def login_page():
    st.subheader("🔐 Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):

        with st.spinner("Authenticating..."):
            time.sleep(1)

        cursor.execute(
            "SELECT password, hospital_id FROM users WHERE username=?",
            (username,)
        )
        result = cursor.fetchone()

        if result and bcrypt.checkpw(password.encode(), result[0]):

            # 🎉 GRAPH ANIMATION INSTEAD OF BALLOONS
            st.success("Login Successful!")

            # fake dynamic data for animation
            df = pd.DataFrame({
                "Step": [1, 2, 3, 4, 5],
                "Growth": [10, 30, 50, 80, 120]
            })

            chart = st.empty()

            for i in range(1, len(df)+1):
                fig = px.line(df.iloc[:i], x="Step", y="Growth", markers=True)
                chart.plotly_chart(fig, use_container_width=True)
                time.sleep(0.3)

            # 🔁 redirect
            st.session_state.logged_in = True
            st.session_state.hospital_id = result[1]

            time.sleep(0.5)
            st.rerun()

        else:
            st.error("Invalid credentials")


def register_page():

    import streamlit as st
    import bcrypt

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
            Register
        </h1>
        """,
        unsafe_allow_html=True
    )

    # USERNAME
    username = st.text_input(
        "Username",
        placeholder="Enter Username",
        label_visibility="collapsed",
        key="register_username"
    )

    # PASSWORD
    password = st.text_input(
        "Password",
        placeholder="Enter Password",
        type="password",
        label_visibility="collapsed",
        key="register_password"
    )

    # HOSPITAL ID
    hospital_id = st.number_input(
        "Hospital ID",
        min_value=1,
        step=1
    )

    st.markdown("<br>", unsafe_allow_html=True)

    # REGISTER BUTTON
    if st.button(
        "Create Account",
        type="primary",
        use_container_width=True
    ):

        hashed = bcrypt.hashpw(
            password.encode(),
            bcrypt.gensalt()
        )

        try:

            cursor.execute(
                "INSERT INTO users VALUES (?,?,?,?)",
                (
                    username,
                    hashed,
                    "user",
                    hospital_id
                )
            )

            conn.commit()

            st.session_state.registration_success = True

            st.session_state.auth_mode = "Login"

            st.rerun()

        except sqlite3.IntegrityError:

            st.error("User already exists")

    # BACK TO LOGIN
    st.markdown(
        """
        <div style="
            text-align:center;
            color:#94a3b8;
            font-size:16px;
            margin-top:15px;
            margin-bottom:-10px;
        ">
            Already have an account?
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns([1.4, 1, 1.4])

    with col2:

        if st.button(
            "Login here",
            type="secondary",
            use_container_width=True,
            key="back_login"
        ):

            st.session_state.auth_mode = "Login"

            st.rerun()
            

def reset_password_page():

    st.markdown(
        """
        <h1 style="
            text-align:center;
            color:white;
            margin-top:-35px;
            margin-bottom:20px;
            font-size:52px;
            font-weight:bold;
        ">
            Reset Password
        </h1>
        """,
        unsafe_allow_html=True
    )

    username = st.text_input(
        "Username",
        placeholder="Enter Username",
        label_visibility="collapsed",
        key="reset_username"
    )

    new_password = st.text_input(
        "New Password",
        placeholder="Enter New Password",
        type="password",
        label_visibility="collapsed",
        key="reset_password"
    )

    st.markdown("<br>", unsafe_allow_html=True)

    if st.button(
        "Update Password",
        type="primary",
        use_container_width=True
    ):

        hashed = bcrypt.hashpw(
            new_password.encode(),
            bcrypt.gensalt()
        )

        cursor.execute(
            "SELECT * FROM users WHERE username=?",
            (username,)
        )

        user = cursor.fetchone()

        if user:

            cursor.execute(
                "UPDATE users SET password=? WHERE username=?",
                (
                    hashed,
                    username
                )
            )

            conn.commit()

            st.success("Password Updated Successfully")

            st.session_state.reset_mode = False

            st.session_state.auth_mode = "Login"

            st.rerun()

        else:

            st.error("Username not found")

    # BACK BUTTON

    col1, col2, col3 = st.columns([1.4, 1, 1.4])

    with col2:

        if st.button(
            "Back to Login",
            type="secondary",
            use_container_width=True,
            key="back_login_reset"
        ):

            st.session_state.reset_mode = False

            st.session_state.auth_mode = "Login"

            st.rerun()

# =========================
# BACKEND AUTH FUNCTION
# =========================
def authenticate_user(username, password):

    cursor.execute(
        "SELECT password, hospital_id FROM users WHERE username=?",
        (username,)
    )

    result = cursor.fetchone()

    if result and bcrypt.checkpw(password.encode(), result[0]):

        return result[1]

    return None