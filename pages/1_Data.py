import streamlit as st

from app_model.db import connect_db
from app_model.records import count_records, get_all_records, get_columns, search_records
from app_model.session import require_login

st.set_page_config(page_title="Data", layout="wide")
require_login()

st.title("Data")
conn = connect_db()

try:
    df = get_all_records(conn)
except Exception:          # the records table does not exist yet
    st.info("The database has no data yet. Run `python load_data.py` in the terminal first.")
    st.stop()

# search
left, right = st.columns([1, 2])
search_column = left.selectbox("Search in column", get_columns(conn))
search_text = right.text_input("Contains")
if search_text:
    df = search_records(conn, search_column, search_text)

# sort
sort_column = st.selectbox("Sort by", df.columns)
largest_first = st.checkbox("Largest first", value=True)
df = df.sort_values(sort_column, ascending=not largest_first)

st.caption(f"Showing {len(df)} of {count_records(conn)} rows")
st.dataframe(df, hide_index=True)
conn.close()
"""

Save, go to the browser, press `R` (or *Rerun*), log in, and open **Data** in the left menu. Try the search box and the sort options.

**Exercise.** Add one more widget: for example a `st.slider` that keeps only the rows where a number column is above a value you choose.
<details><summary>One possible answer</summary>

Add this after the search block and before the sort block, and change `"mag"` to one of your own number columns:

```python
low, high = float(df["mag"].min()), float(df["mag"].max())
chosen = st.slider("mag range", low, high, (low, high))
df = df[df["mag"].between(*chosen)]
"""