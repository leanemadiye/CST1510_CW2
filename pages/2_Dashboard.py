"""
pages/2_Dashboard.py - Week 11: numbers and charts about the data.
"""
# Question: Which category has the highest average value?

import streamlit as st

from app_model.db import connect_database
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("Dashboard")
st.write("Explore your data using the filters, metrics and charts below.")#to make anyone that opens the dashboard understand what is going on
conn = connect_database()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# choose what to look at
text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

category = st.sidebar.selectbox("Group by (text column)", text_columns)
value = st.sidebar.selectbox("Measure (number column)", number_columns)

# filter
choices = sorted(df[category].dropna().unique())
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
df = df[df[category].isin(chosen)].dropna(subset=[value])

# checking whether any records remain
if df.empty:    #checks whether the filtered DataFrame is empty.
    st.warning("No rows match these filters.")
    st.stop()

# Find the category with the highest average
category_averages = df.groupby(category)[value].mean()
highest_average_category = category_averages.idxmax()

st.subheader("Key Statistics")#createing a smaller heading underneath the main Dashboard title to make the page easier 
# displaying the headline numbers
c1, c2, c3 = st.columns(3)  #st.columns(3) creates three spaces side by side on the Dashboard.
c1.metric("Rows", len(df))
c2.metric(f"Average {value}", round(df[value].mean(), 2))
c3.metric(f"Highest {value}", df[value].max())#idxmax() finds the category name associated with the highest average.
st.metric("Category with highest average", highest_average_category)

st.subheader("Data Visualisations")#creating a clear separation between the statistics and charts.
# creating the charts
left, right = st.columns(2)
left.subheader(f"Rows per {category}")
left.bar_chart(df[category].value_counts())#value_counts()counts how many records belong to each category.
right.subheader(f"Average {value} per {category}")
right.bar_chart(df.groupby(category)[value].mean())

#displaying the selected numeric values in a line chart, one value for each row
st.subheader(f"Every row: {value}")
st.line_chart(df[value].reset_index(drop=True))


# **Exercise.** Pick a question about your own data (for example *"which category has the highest average?"*) and change the page so it
# answers it: a different chart, a different metric, or one more filter. Write the question as a comment at the top of the file.

