# ## Step 6: Next stage: add, edit and delete

# This page calls `add_record`, `update_record` and `delete_record`. It builds one input box per column, and chooses a number box
# or a text box to match the column. The row number to edit or delete is the `row_id` shown on the Data page.

# **Build.** Create `pages/3_Manage.py`:

# ```python
"""
pages/3_Manage.py - Week 11: add, edit and delete rows.
"""

import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_all_records, get_columns, update_record
from app_model.session import require_login

st.set_page_config(page_title="Manage", layout="wide")
require_login()

st.title("Manage the data")
conn = connect_database()

df = get_all_records(conn) #retrieving the records from the database and stores them
if df.empty:  #checks whether the DataFrame has no rows.
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

columns = get_columns(conn) #gets the names of the columns in our database.
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}#This checks each column to see whether it contains numeric data.

#creating the three tabs
add_tab, edit_tab, delete_tab = st.tabs(["Add a row", "Edit a value", "Delete a row"])
#st.tabs() creates three separate sections on your Manage page

with add_tab:
    with st.form("add_form"):
        values = {} #creating an empty dictionary,we'll use it to collect the information entered by the user
        for column in columns:
            if is_number[column]:
                values[column] = st.number_input(column, value=0.0)
            else:
                values[column] = st.text_input(column)
        if st.form_submit_button("Add row"):
            add_record(conn, values)
            st.success("Row added.")

with edit_tab:
    row_id = st.number_input("row_id (shown on the Data page)", min_value=1, step=1, key="edit_id")
    column = st.selectbox("Column to change", columns, key="edit_col")
    if is_number[column]:
        new_value = st.number_input("New value", value=0.0, key="edit_number")
    else:
        new_value = st.text_input("New value", key="edit_text")
    if st.button("Save change"):
        if update_record(conn, int(row_id), column, new_value):
            st.success("Updated.")
        else:
            st.error("No row has that id.")

with delete_tab:
    delete_id = st.number_input("row_id of the row to delete", min_value=1, step=1, key="delete_id")
    sure = st.checkbox("Yes, delete it for good")
    if st.button("Delete row", disabled=not sure):
        if delete_record(conn, int(delete_id)):
            st.success("Deleted.")
        else:
            st.error("No row has that id.")

conn.close()
# ```

# Test it: add a row, find it on the Data page (sort so it is easy to see), edit one of its values, then delete it.

# ## Summary

# ```
# CST1510_CW2/
#   main.py
#   pages/            1_Data.py   2_Dashboard.py   3_Manage.py
#   app_model/        __init__.py  db.py  schema.py  users.py  records.py  session.py
#   fetch_data.py     load_data.py
#   DATA/             raw.csv   app.db (on your computer only)
# ```

# **Commit your work.** In the VS Code terminal, inside `CST1510_CW2`:

# ```
# git add .
# git commit -m "Week 11: Streamlit app with login and dashboard"
# git push
# ```

# The `practice` folder was only for practice. Git ignores it, so it does not go to GitHub.

# ## Common errors

# | You see | Why | Fix |
# |---|---|---|
# | `ModuleNotFoundError: No module named 'app_model'` | Streamlit was started from the wrong folder | `cd CST1510_CW2`, then `streamlit run main.py` |
# | "Please log in first" on a page | the login belongs to one browser tab | log in on the Home page, then use the menu |
# | `StreamlitDuplicateElementId` | two widgets with the same label | give one of them a unique `key="..."` |
# | the menu has no pages | the `pages` folder is in the wrong place | it must sit next to `main.py` and be called exactly `pages` |
# | "The database has no data yet" | `load_data.py` was not run | `python load_data.py` |
# | changes do not appear | Streamlit has not re-run | press `R` in the browser, or click *Rerun* |

# Still stuck? Read the **last line** of the error message, then compare with `DEMO/project/`.