"""
main.py - Week 11: the home page. Register and log in here.

Run it:  streamlit run main.py
"""

import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user

def check_password_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isupper() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(not char.isalnum() for char in password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"

st.set_page_config(page_title="CST1510 Data App", layout="wide")
init_session()

conn = connect_database()
create_user_table(conn)

st.title("CST1510 Data App")

if st.session_state["logged_in"]:
    st.success(f"You are logged in as {st.session_state['username']}.")
    st.write("Use the menu on the left: **Data**, **Dashboard** and **Manage**.")
    if st.button("Log out"):
        log_out()
        st.rerun()
else:
    login_tab, register_tab = st.tabs(["Log in", "Register"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username or email")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Log in")
        if submitted:
            ok, message = login_user(conn, username, password)
            if ok:
                user = get_user(conn, username.strip())
                log_in(user[1], user[3])          # the username and role stored in the database
                st.rerun()
            else:
                st.error(message)

    with register_tab:
        new_name = st.text_input("Choose a username")

        email = st.text_input("Email address")

        new_password = st.text_input(
            "Choose a password (8+ characters)",
            type="password"
        )

        if new_password:
            strength = check_password_strength(new_password)
            st.write(f"Password strength: {strength}")

        confirm = st.text_input("Confirm password", type="password")

        registered = st.button("Register")

        if registered:
            if new_password != confirm:
                st.error("The two passwords do not match.")
            else:
                ok, message = register_user(
                    conn, new_name, new_password, email
                )

                if ok:
                    st.success(message)
                else:
                    st.error(message)

conn.close
