import streamlit as st

from app_model.db import connect_db
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Dashboard", layout="wide")
require_login()

st.title("Dashboard")
conn = connect_db()
df = get_all_records(conn)
conn.close()

if df.empty:
    st.info("The database is empty. Run `python load_data.py` in the terminal first.")
    st.stop()

# choose what to look at
text_columns = list(df.select_dtypes(exclude="number").columns)
number_columns = [c for c in df.select_dtypes("number").columns if c != "row_id"]

category = "continent"
value = st.sidebar.selectbox("Measure (number column)", number_columns)

# filter
choices = sorted(df[category].dropna().unique())
chosen = st.sidebar.multiselect(f"Show these {category} values", choices, default=choices)
df = df[df[category].isin(chosen)].dropna(subset=[value])

if df.empty:
    st.warning("No rows match these filters.")
    st.stop()

# headline numbers
c1, c2, c3 = st.columns(3)
c1.metric("Total cases", (df["cases"].sum()))
c2.metric(f"Active cases", (df["active"].sum()))
c3.metric(f"Total deaths", (df["deaths"].sum()))

# charts
left, right = st.columns(2)
left.subheader(f"Top 10 countries by {value}")
top_10 = df.sort_values(value, ascending=False).head(10)
left.bar_chart(top_10.set_index("country")[value])

right.subheader(f"Total {value} per continent")
right.bar_chart(df.groupby("continent")[value].sum())

st.subheader(f"All {value}")
st.line_chart(df[value].reset_index(drop=True))