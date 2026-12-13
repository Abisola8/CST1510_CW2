import streamlit as st
from app_model.db import connect_db
from app_model.records import load_csv, read_all_data

conn = connect_db()

st.title("Data Dashboard")

if not st.session_state.get("logged_in", False):
    st.warning("Please log in to view the data.")
    st.stop()

st.success("You are logged in!")

df = read_all_data(conn).dropna(subset=["continent"])

# side bar filters

st.sidebar.header("Filter by Continent")

continents = df["continent"].unique().tolist()
selected_continent = st.sidebar.multiselect("Select a continent", options=continents, default=continents)

filtered_df = df[df["continent"].isin(selected_continent)]

# Summary numbers

c1,c2,c3 = st.columns(3)
c1.metric("Total Records", len(filtered_df))
c2.metric("Total Cases", int(filtered_df["cases"].sum()))
c3.metric("Total Deaths", int(filtered_df["deaths"].sum()))

left, right = st.columns(2)

with left:
    st.subheader("Total Cases by Continent")
    continent_cases = filtered_df.groupby("continent")["cases"].sum().sort_values(ascending=False)
    st.bar_chart(continent_cases)

with right:
    st.subheader("Total Deaths by Continent")
    continent_deaths = filtered_df.groupby("continent")["deaths"].sum().sort_values(ascending=False)
    st.bar_chart(continent_deaths)

with st.expander("View Data"):
    st.dataframe(filtered_df)