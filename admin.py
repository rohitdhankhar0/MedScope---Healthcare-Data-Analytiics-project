import streamlit as st
import sqlite3
from database import promote_user, delete_user, create_hospital


def admin_panel():

    if st.session_state.role == "superadmin":

        st.title("Superadmin Portal")

        st.subheader("Create Hospital")

        hospital_name = st.text_input("Hospital Name")

        if st.button("Generate Hospital Code", key="create_hospital_btn"):

            if not hospital_name:
                st.error("Hospital name is required")
            else:
                hospital_code = create_hospital(hospital_name)
                st.success("Hospital created successfully!")
                st.info(f"Hospital Code: {hospital_code}")

        st.divider()

    st.subheader("User Management")

    conn = sqlite3.connect("healthcare.db")
    cursor = conn.cursor()

    if st.session_state.role == "superadmin":

      cursor.execute("""
        SELECT 
            users.username,
            users.email,
            users.role,
            users.verified,
            hospitals.name,
            hospitals.hospital_code
        FROM users
        LEFT JOIN hospitals
        ON users.hospital_id = hospitals.id
        """)

    else:

      cursor.execute("""
        SELECT 
            users.username,
            users.email,
            users.role,
            users.verified,
            hospitals.name,
            hospitals.hospital_code
        FROM users
        LEFT JOIN hospitals
        ON users.hospital_id = hospitals.id
        WHERE users.hospital_id = ?
        """, (st.session_state.hospital_id,))
    headers = [
        "Username",
        "Email",
        "Role",
        "Verified",
        "Hospital Name",
        "Hospital Code",
        "Promote",
        "Delete"
    ]

    cols = st.columns(len(headers))
    for col, header in zip(cols, headers):
        col.write(f"**{header}**")
        
    users=cursor.fetchall()
    for user in users:

        cols = st.columns(len(headers))

        cols[0].write(user[0])
        cols[1].write(user[1])
        cols[2].write(user[2])
        cols[3].write("Yes" if user[3] == 1 else "No")
        cols[4].write(user[4] if user[4] else "System")
        cols[5].write(user[5] if user[5] else "-")

        if st.session_state.role == "superadmin" and user[2] == "user":
            if cols[6].button("Promote", key=f"promote_{user[0]}"):
                promote_user(user[0])
                st.success(f"{user[0]} promoted to admin")
                st.rerun()
        else:
            cols[6].write("-")

        if user[2] != "superadmin":
            if cols[7].button("Delete", key=f"delete_{user[0]}"):
                delete_user(user[0])
                st.success(f"{user[0]} deleted")
                st.rerun()
        else:
            cols[7].write("Protected")