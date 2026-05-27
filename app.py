import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="RetailPulse", layout="wide")

# Title
st.title("RetailPulse – AI Retail Analytics")

# Sidebar
st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", ["Overview", "Forecast", "Customers"])

# Dummy data (replace later)
data = pd.DataFrame({
    "Day": list(range(1, 11)),
    "Sales": [100, 120, 90, 140, 160, 130, 170, 180, 150, 200]
})

# ---------------- OVERVIEW ----------------
if page == "Overview":
    st.header("Business Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Revenue", "₹12,000", "+12%")
    col2.metric("Orders", "320", "+8%")
    col3.metric("Customers", "280", "+5%")
    col4.metric("Churn Rate", "5%", "-1%")

    st.subheader("Sales Trend")

    fig, ax = plt.subplots()
    ax.plot(data["Day"], data["Sales"])
    ax.set_title("Daily Sales")
    st.pyplot(fig)

# ---------------- FORECAST ----------------
elif page == "Forecast":
    st.header("Demand Forecast")

    st.subheader("Next 10 Days Prediction")
    st.line_chart(data.set_index("Day"))

    st.info("Prophet / LSTM model output will be connected here")

# ---------------- CUSTOMERS ----------------
elif page == "Customers":
    st.header("Customer Insights")

    st.subheader("Customer Segments")
    st.write("Segmentation chart will be added")

    st.subheader("Churn Prediction")
    st.write("At-risk customers will be shown here")