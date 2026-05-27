import streamlit as st
import pandas as pd

st.set_page_config(page_title="RetailPulse", layout="wide")

# ---------- STYLE ----------
st.markdown("""
<style>
.metric-card {
    background: linear-gradient(135deg, #1f1f2e, #111);
    padding: 20px;
    border-radius: 14px;
    text-align: center;
    color: white;
    box-shadow: 0 4px 20px rgba(0,0,0,0.4);
}
.metric-value {
    font-size: 30px;
    font-weight: bold;
}
.metric-label {
    font-size: 14px;
    color: #bbb;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown("<h1 style='text-align:center;'>RetailPulse AI</h1>", unsafe_allow_html=True)
st.caption("AI-Powered Retail Analytics Dashboard")

# ---------- SIDEBAR ----------
st.sidebar.title("Control Panel")
page = st.sidebar.radio("Navigate", ["Overview", "Forecast", "Customers"])

# ---------- LOAD DATA ----------
forecast = pd.read_csv("data/forecast.csv")
segments = pd.read_csv("data/segments.csv")
churn = pd.read_csv("data/churn.csv")

forecast["date"] = pd.to_datetime(forecast["date"])

# ---------- OVERVIEW ----------
if page == "Overview":
    st.markdown("### Business KPIs")

    col1, col2, col3, col4 = st.columns(4)

    col1.markdown("""
    <div class='metric-card'>
        <div class='metric-value'>₹12,000</div>
        <div class='metric-label'>Revenue</div>
    </div>
    """, unsafe_allow_html=True)

    col2.markdown("""
    <div class='metric-card'>
        <div class='metric-value'>320</div>
        <div class='metric-label'>Orders</div>
    </div>
    """, unsafe_allow_html=True)

    col3.markdown("""
    <div class='metric-card'>
        <div class='metric-value'>280</div>
        <div class='metric-label'>Customers</div>
    </div>
    """, unsafe_allow_html=True)

    col4.markdown("""
    <div class='metric-card'>
        <div class='metric-value'>5%</div>
        <div class='metric-label'>Churn Rate</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    col1, col2 = st.columns([2,1])

    with col1:
        st.markdown("### Sales Trend")
        st.line_chart(forecast.set_index("date"))

    with col2:
        st.markdown("### Segment Split")
        st.bar_chart(segments["segment"].value_counts())

# ---------- FORECAST ----------
elif page == "Forecast":
    st.markdown("### Demand Forecast")

    col1, col2 = st.columns([3,1])

    with col2:
        days = st.slider("Select Range", 1, len(forecast), len(forecast))

    filtered = forecast.head(days)

    with col1:
        st.line_chart(filtered.set_index("date"))

    st.markdown("### Download Data")
    st.download_button(
        label="Download Forecast CSV",
        data=forecast.to_csv(index=False),
        file_name="forecast.csv"
    )

# ---------- CUSTOMERS ----------
elif page == "Customers":
    st.markdown("### Customer Intelligence")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Segmentation")
        st.bar_chart(segments["segment"].value_counts())

    with col2:
        st.markdown("### Churn Risk Data")
        st.dataframe(churn)

    st.markdown("---")

    # ---------- SMART INSIGHT ----------
    st.markdown("### Retention Insight")

    avg_risk = churn["churn_risk"].mean()
    st.write(f"Average churn risk: {round(avg_risk,2)}")

    if avg_risk > 0.5:
        st.warning("High churn risk detected. Immediate retention strategy required.")
    else:
        st.success("Churn risk is under control.")

    # ---------- HIGH RISK ----------
    st.markdown("### High Risk Customers")
    high_risk = churn[churn["churn_risk"] > 0.5]
    st.dataframe(high_risk)

    st.progress(float(len(high_risk)) / len(churn))