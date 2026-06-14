import streamlit as st
import pandas as pd
import plotly.express as px

# Page config
st.set_page_config(page_title="Blinkit Dashboard", layout="wide")

st.title("🛒 Blinkit Sales Dashboard")

# Load data
df = pd.read_csv("blinkit_data.csv")

# Sidebar filter
st.sidebar.header("Filters")

outlet_type = st.sidebar.multiselect(
    "Outlet Type",
    options=df["Outlet_Type"].unique(),
    default=df["Outlet_Type"].unique()
)

filtered_df = df[df["Outlet_Type"].isin(outlet_type)]

# KPIs
total_sales = filtered_df["Sales"].sum()
avg_sales = filtered_df["Sales"].mean()
num_items = filtered_df["Item_Identifier"].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"₹{total_sales:,.0f}")
col2.metric("Average Sales", f"₹{avg_sales:,.0f}")
col3.metric("Number of Items", num_items)

st.divider()

# Charts
col1, col2 = st.columns(2)

with col1:
    sales_by_type = (
        filtered_df.groupby("Outlet_Type")["Sales"]
        .sum()
        .reset_index()
    )

    fig = px.bar(
        sales_by_type,
        x="Outlet_Type",
        y="Sales",
        title="Sales by Outlet Type",
        color="Sales"
    )
    st.plotly_chart(fig, use_container_width=True)

with col2:
    fat_sales = (
        filtered_df.groupby("Item_Fat_Content")["Sales"]
        .sum()
        .reset_index()
    )

    fig2 = px.pie(
        fat_sales,
        names="Item_Fat_Content",
        values="Sales",
        title="Sales by Fat Content"
    )
    st.plotly_chart(fig2, use_container_width=True)

# Top products
st.subheader("Top 10 Products by Sales")

top_products = (
    filtered_df.groupby("Item_Identifier")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig3 = px.bar(
    top_products,
    x="Item_Identifier",
    y="Sales",
    title="Top 10 Products"
)

st.plotly_chart(fig3, use_container_width=True)