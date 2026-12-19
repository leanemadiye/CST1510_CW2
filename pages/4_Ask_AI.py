
"""
pages/4_Ask_AI.py - Week 12: chat with an AI about your data.
"""

import os

import streamlit as st

from app_model.ai import AI_PROVIDER, ask_ai
from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Ask AI", layout="wide")
require_login()


def find_api_key():
    """Look in an environment variable first, then in .streamlit/secrets.toml."""
    key = os.environ.get("AI_API_KEY")
    if key:
        return key
    try:
        return st.secrets["AI_API_KEY"]
    except Exception:          # no secrets file, or no such key
        return None


st.title("Ask AI about your data")
st.caption(f"Provider: {AI_PROVIDER}")

api_key = find_api_key()
if not api_key:
    st.info(
        "This page needs an API key.\n\n"
        "1. Get a free key at console.groq.com (or use an OpenAI key).\n"
        "2. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`.\n"
        "3. Paste your key in it, then restart the app."
    )
    st.stop()

conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` first.")
    st.stop()

if "chat" not in st.session_state:
    st.session_state["chat"] = []

if not st.session_state["chat"]:#- checks whether the conversation is empty.
    with st.chat_message("assistant"): #displays a message from the assistant.
        st.write(
            "Hello! Welcome to your Data Assistant. 👋\n\n"
            "I'm here to help you explore and understand your dataset.\n\n"
            "You can ask me about programming languages, repository "
            "stars, forks, open issues and more. What would you like to know?"
        )
       
for message in st.session_state["chat"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])


question = st.chat_input("Ask a question about the data")

if question:
    with st.chat_message("user"):
        st.write(question)

    with st.spinner("Thinking..."):
        answer = ask_ai(question, df, api_key, st.session_state["chat"])

    with st.chat_message("assistant"):
        st.write(answer)

    st.session_state["chat"] += [
        {"role": "user", "content": question},
        {"role": "assistant", "content": answer},
    ]


if st.session_state["chat"] and st.button("Clear chat"):
    st.session_state["chat"] = []
    st.rerun()
# ```

# Restart Streamlit (`Ctrl + C`, then `streamlit run main.py`), log in, and open **Ask AI**. Ask three questions about your data,
# including one that follows on from the previous answer.

# <details><summary>Example questions</summary>

# The AI sees a summary: the number of rows, the column names, the count, mean, minimum and maximum of each number column,
# the rows per category, and the first five rows. So it can answer questions like:

# - How many rows are there for each category?
# - What is the highest and the lowest value of a number column?
# - What does one of the column names seem to mean?

# A follow-up such as "and the lowest?" works because the page sends the earlier messages too.
# It cannot see rows beyond the first five, so a question about one specific row gets an answer saying the summary does not contain it.
# That is the system prompt working: it should not invent facts.
# </details>