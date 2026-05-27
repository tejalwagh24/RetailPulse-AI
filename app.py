import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="RetailPulse", layout="wide")

st.title("RetailPulse – AI Retail Analytics")

# Sidebar navigation
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Overview", "Forecast", "Customers"])

# Load data
forecast = pd.read_csv("data/forecast.csv")
segments = pd.read_csv("data/segments.csv")
churn = pd.read_csv("data/churn.csv")

# ---------------- OVERVIEW ----------------
if page == "Overview":
    st.header("Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Revenue", "₹12,000", "+12%")
    col2.metric("Orders", "320", "+8%")
    col3.metric("Customers", "280", "+5%")
    col4.metric("Churn Rate", "5%", "-1%")

    st.subheader("Sales Trend")

    # Simple trend chart using forecast data
    forecast["date"] = pd.to_datetime(forecast["date"])

    fig, ax = plt.subplots()
    ax.plot(forecast["date"], forecast["predicted_sales"])
    ax.set_title("Sales Trend")
    st.pyplot(fig)

# ---------------- FORECAST ----------------
elif page == "Forecast":
    st.header("Demand Forecast")

    forecast["date"] = pd.to_datetime(forecast["date"])
    st.line_chart(forecast.set_index("date"))

# ---------------- CUSTOMERS ----------------
elif page == "Customers":
    st.header("Customer Insights")

    st.subheader("Customer Segments")
    st.bar_chart(segments["segment"].value_counts())

    st.subheader("Churn Risk Data")
    st.dataframe(churn)