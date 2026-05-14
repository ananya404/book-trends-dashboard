import streamlit as st
import pandas as pd

# PAGE CONFIG
st.set_page_config(
    page_title="Book Trends Dashboard",
    page_icon="",
    layout="wide"
)

# LOAD DATA
df = pd.read_csv("cleaned_books.csv")

# CLEAN PRICE
df["Price"] = (
    df["Price"]
    .str.replace("£", "", regex=False)
    .astype(float)
)

# TITLE
st.title(" Interactive Book Trends Dashboard")

st.markdown("Analyze book prices and availability dynamically.")

# SIDEBAR
st.sidebar.header("Filters")

# SEARCH
search = st.sidebar.text_input("🔍 Search Book")

# PRICE FILTER
min_price = float(df["Price"].min())
max_price = float(df["Price"].max())

price_range = st.sidebar.slider(
    " Select Price Range",
    min_price,
    max_price,
    (min_price, max_price)
)

# AVAILABILITY FILTER
availability_options = df["Availability"].unique()

selected_availability = st.sidebar.multiselect(
    " Availability",
    availability_options,
    default=availability_options
)

# APPLY FILTERS
filtered_df = df[
    (df["Price"] >= price_range[0]) &
    (df["Price"] <= price_range[1]) &
    (df["Availability"].isin(selected_availability))
]

# SEARCH FILTER
if search:
    filtered_df = filtered_df[
        filtered_df["Title"].str.contains(search, case=False)
    ]

# METRICS
col1, col2, col3 = st.columns(3)

col1.metric(" Total Books", len(filtered_df))

col2.metric(
    " Average Price",
    f"£{filtered_df['Price'].mean():.2f}"
)

col3.metric(
    " Highest Price",
    f"£{filtered_df['Price'].max():.2f}"
)

st.divider()

# DATA TABLE
st.subheader(" Books Dataset")

st.dataframe(
    filtered_df,
    use_container_width=True
)

# DOWNLOAD BUTTON
csv = filtered_df.to_csv(index=False).encode('utf-8')

st.download_button(
    "⬇ Download Filtered Data",
    csv,
    "filtered_books.csv",
    "text/csv"
)

st.divider()

# TOP EXPENSIVE BOOKS
st.subheader(" Top 10 Expensive Books")

top_books = filtered_df.sort_values(
    by="Price",
    ascending=False
).head(10)

st.bar_chart(
    top_books.set_index("Title")["Price"]
)

st.divider()

# PRICE DISTRIBUTION
st.subheader(" Price Distribution")

st.line_chart(filtered_df["Price"])

st.divider()

# AVAILABILITY
st.subheader(" Availability Analysis")

availability_count = (
    filtered_df["Availability"]
    .value_counts()
)

st.bar_chart(availability_count)

# FOOTER
st.markdown("---")
st.caption("Built with Streamlit ")
