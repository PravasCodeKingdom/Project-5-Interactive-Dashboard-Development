#!/usr/bin/env python
# coding: utf-8

# In[1]:


pip install streamlit


# In[2]:


pip install plotly 


# In[2]:


import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px

# ----------------------------------------------------
# 1. PAGE CONFIGURATION & SETUP
# ----------------------------------------------------
st.set_page_config(
    page_title="Interactive Executive Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Executive Performance Dashboard")
st.markdown("Gain actionable insights into sales performance, regional trends, and product categories.")

# ----------------------------------------------------
# 2. MOCK DATA GENERATION (Replace this with your database/CSV)
# ----------------------------------------------------
@st.cache_data
def load_data():
    np.random.seed(42)
    dates = pd.date_range(start="2025-01-01", end="2025-12-31", freq="D")
    regions = ['North America', 'Europe', 'Asia-Pacific', 'Latin America']
    categories = ['Electronics', 'Clothing', 'Home & Kitchen', 'Beauty']

    data = {
        'Date': np.random.choice(dates, size=1000),
        'Region': np.random.choice(regions, size=1000),
        'Category': np.random.choice(categories, size=1000),
        'Sales': np.random.uniform(100, 1500, size=1000),
        'Profit': np.random.uniform(10, 400, size=1000)
    }

    df = pd.DataFrame(data).sort_values('Date')
    df['Quantity'] = np.random.randint(1, 10, size=1000)
    return df

df = load_data()

# ----------------------------------------------------
# 3. SIDEBAR / GLOBAL FILTERS
# ----------------------------------------------------
st.sidebar.header("Filter Options")

# Date Filter
min_date = df['Date'].min().to_pydatetime()
max_date = df['Date'].max().to_pydatetime()
date_range = st.sidebar.date_input("Select Date Range", [min_date, max_date])

# Multiselect Filters
selected_regions = st.sidebar.multiselect("Select Region(s)", options=df['Region'].unique(), default=df['Region'].unique())
selected_categories = st.sidebar.multiselect("Select Category(ies)", options=df['Category'].unique(), default=df['Category'].unique())

# Filter the main dataframe based on user input
# Ensuring date range is valid before filtering
if len(date_range) == 2:
    start_date, end_date = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1])
    filtered_df = df[
        (df['Date'] >= start_date) & 
        (df['Date'] <= end_date) & 
        (df['Region'].isin(selected_regions)) & 
        (df['Category'].isin(selected_categories))
    ]
else:
    filtered_df = df[df['Region'].isin(selected_regions) & df['Category'].isin(selected_categories)]

# ----------------------------------------------------
# 4. KEY PERFORMANCE INDICATORS (KPIs) ROW
# ----------------------------------------------------
total_sales = filtered_df['Sales'].sum()
total_profit = filtered_df['Profit'].sum()
total_units = filtered_df['Quantity'].sum()
profit_margin = (total_profit / total_sales) * 100 if total_sales > 0 else 0

kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)

with kpi_col1:
    st.metric(label="Total Revenue", value=f"${total_sales:,.2f}")
with kpi_col2:
    st.metric(label="Total Profit", value=f"${total_profit:,.2f}")
with kpi_col3:
    st.metric(label="Units Sold", value=f"{total_units:,}")
with kpi_col4:
    st.metric(label="Profit Margin", value=f"{profit_margin:.1f}%")

st.markdown("---")

# ----------------------------------------------------
# 5. CHARTS & VISUAL ELEMENTS SECTION
# ----------------------------------------------------
chart_col1, chart_col2 = st.columns(2)

with chart_col1:
    st.subheader("📈 Revenue Trend Over Time")
    # Group data by date for time-series line chart
    time_df = filtered_df.groupby('Date')['Sales'].sum().reset_index()
    fig_line = px.line(
        time_df, 
        x='Date', 
        y='Sales', 
        template="plotly_white",
        labels={'Sales': 'Revenue ($)'}
    )
    fig_line.update_traces(line_color='#2E86C1')
    st.plotly_chart(fig_line, use_container_width=True)

with chart_col2:
    st.subheader("📦 Revenue by Product Category")
    # Group data by category for bar chart
    cat_df = filtered_df.groupby('Category')['Sales'].sum().reset_index().sort_values('Sales', ascending=False)
    fig_bar = px.bar(
        cat_df, 
        x='Category', 
        y='Sales', 
        color='Category',
        color_discrete_sequence=px.colors.qualitative.Pastel,
        template="plotly_white"
    )
    st.plotly_chart(fig_bar, use_container_width=True)

# Secondary row of charts
chart_col3, chart_col4 = st.columns([3, 2])

with chart_col3:
    st.subheader("🌍 Regional Profit Distribution")
    fig_scatter = px.scatter(
        filtered_df,
        x='Sales',
        y='Profit',
        color='Region',
        size='Quantity',
        hover_data=['Category'],
        template="plotly_white"
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

with chart_col4:
    st.subheader("📋 Raw Data Preview")
    st.dataframe(
        filtered_df[['Date', 'Region', 'Category', 'Sales', 'Profit']].head(100),
        use_container_width=True,
        hide_index=True
    )


# In[ ]:




