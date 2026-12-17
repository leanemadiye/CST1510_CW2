## Register and log in

"""
session.py - Week 11: remember who is logged in. (st.session_state survives page reruns.)
"""

import streamlit as st

"""It allows Streamlit to remember information while the user interacts with the app."""
def init_session():
    """Make sure the three login values exist."""
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
        st.session_state["username"] = ""
        st.session_state["role"] = ""


def log_in(username, role):
    st.session_state["logged_in"] = True
    st.session_state["username"] = username
    st.session_state["role"] = role


def log_out():
    st.session_state["logged_in"] = False
    st.session_state["username"] = ""
    st.session_state["role"] = ""


def require_login():
    """Put this at the top of every page that needs a login. Logged out? The page stops here."""
    init_session()
    if not st.session_state["logged_in"]:
        st.warning("Please log in first: go to the Home page.")
        st.stop()
    # Get the username of the person who is logged in.
    username = st.session_state["username"]

    # Create initials from the username.
    parts = username.replace("_", " ").split()

    if len(parts) >= 2:
        initials = parts[0][0] + parts[1][0]
    else:
        initials = username[:2]

    initials = initials.upper()

    # Display the initials inside a circular avatar.
    st.sidebar.markdown(
        f"""
        <div style="
            background-color: #E78BB8;;
            color: white;
            width: 55px;
            height: 55px;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 20px;
            font-weight: bold;
        ">
            {initials}
        </div>
        """,
        unsafe_allow_html=True
    )

    # Display the logged-in user's username.
    st.sidebar.write(f"Logged in as **{username}**")
