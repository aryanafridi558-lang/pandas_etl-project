# Bonus: simple Streamlit dashboard for the cleaned e-commerce data
# Run with:  streamlit run dashboard.py
import os

import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Pakistan E-commerce Dashboard", layout="wide")


@st.cache_data
def load_data():
    """Load the cleaned data made by the notebook (full file if it exists, else the small sample)."""
    path = "output/clean_data.csv"
    if not os.path.exists(path):
        path = "output/clean_data_sample.csv"
    columns = [
        "order_id", "order_date", "category", "payment_method", "payment_type",
        "status_group", "item_revenue", "quantity", "year", "order_month",
        "is_cancelled", "customer_id",
    ]
    data = pd.read_csv(path, usecols=columns, parse_dates=["order_date"], dtype={"order_id": str})
    return data, path


df, source_file = load_data()

st.title("Pakistan E-commerce Dashboard")
st.caption(f"Data source: {source_file} | Revenue = price x quantity, completed orders only (PKR)")

# ----- Sidebar filters -----
st.sidebar.header("Filters")
years = sorted(df["year"].unique())
categories = sorted(df["category"].unique())
payment_types = sorted(df["payment_type"].unique())

picked_years = st.sidebar.multiselect("Year", years, default=years)
picked_categories = st.sidebar.multiselect("Category", categories, default=categories)
picked_payment = st.sidebar.multiselect("Payment type", payment_types, default=payment_types)

filtered = df[
    df["year"].isin(picked_years)
    & df["category"].isin(picked_categories)
    & df["payment_type"].isin(picked_payment)
]

if filtered.empty:
    st.warning("No data for these filters. Please select at least one value in each filter.")
    st.stop()

sold = filtered[filtered["status_group"] == "Completed"]

# ----- Key numbers -----
col1, col2, col3, col4 = st.columns(4)
col1.metric("Revenue (million PKR)", f"{sold['item_revenue'].sum() / 1e6:,.1f}")
col2.metric("Completed orders", f"{sold['order_id'].nunique():,}")
col3.metric("Cancelled items", f"{filtered['is_cancelled'].mean() * 100:.1f}%")
col4.metric("Customers who bought", f"{sold['customer_id'].nunique():,}")

# ----- Charts -----
left, right = st.columns(2)

monthly = sold.groupby("order_month", as_index=False)["item_revenue"].sum().sort_values("order_month")
fig1 = px.line(monthly, x="order_month", y="item_revenue", markers=True, title="Monthly revenue")
left.plotly_chart(fig1, use_container_width=True)

top_cat = (
    sold.groupby("category", as_index=False)["item_revenue"].sum()
    .sort_values("item_revenue", ascending=False).head(10)
)
fig2 = px.bar(top_cat, x="item_revenue", y="category", orientation="h", title="Top categories by revenue")
fig2.update_layout(yaxis={"categoryorder": "total ascending"})
right.plotly_chart(fig2, use_container_width=True)

left2, right2 = st.columns(2)

pay = filtered["payment_method"].value_counts().head(8).rename_axis("payment_method").reset_index(name="items")
fig3 = px.bar(pay, x="payment_method", y="items", title="Most used payment methods")
left2.plotly_chart(fig3, use_container_width=True)

cancel = filtered.groupby("payment_type", as_index=False)["is_cancelled"].mean()
cancel["cancel_rate_pct"] = cancel["is_cancelled"] * 100
fig4 = px.bar(cancel, x="payment_type", y="cancel_rate_pct", title="Cancellation rate: COD vs online (%)")
right2.plotly_chart(fig4, use_container_width=True)
