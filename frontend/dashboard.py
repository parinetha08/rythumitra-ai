import streamlit as st
import pandas as pd
import plotly.express as px

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="RythuMitra AI - Dashboard",
    layout="wide",
    page_icon="🌾"
)

# ----------------------------
# THEME CSS 🌿
# ----------------------------
st.markdown("""
<style>
    .main {
        background-color: #f4fbf6;
    }

    .title {
        text-align: center;
        font-size: 34px;
        font-weight: bold;
        color: #2d6a4f;
    }

    .subtitle {
        text-align: center;
        color: #40916c;
        margin-bottom: 20px;
    }

    .card {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0px 2px 10px rgba(0,0,0,0.08);
        text-align: center;
    }

    .kpi {
        font-size: 22px;
        font-weight: bold;
        color: #1b4332;
    }

    .kpi-label {
        color: #40916c;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------
# HEADER
# ----------------------------
st.markdown("<div class='title'>🌾 RythuMitra AI Dashboard</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Smart insights for farmers - weather, prices, crops & schemes</div>", unsafe_allow_html=True)

# ----------------------------
# KPI CARDS
# ----------------------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("<div class='card'><div class='kpi'>🌦️ 32°C</div><div class='kpi-label'>Weather</div></div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='card'><div class='kpi'>₹2,450</div><div class='kpi-label'>Avg Crop Price</div></div>", unsafe_allow_html=True)

with col3:
    st.markdown("<div class='card'><div class='kpi'>🌱 8</div><div class='kpi-label'>Crop Suggestions</div></div>", unsafe_allow_html=True)

with col4:
    st.markdown("<div class='card'><div class='kpi'>🏛️ 12</div><div class='kpi-label'>Govt Schemes</div></div>", unsafe_allow_html=True)

st.write("---")

# ----------------------------
# MOCK DATA 📊
# ----------------------------
data = {
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Rice": [1800, 1900, 2000, 2100, 2200, 2300],
    "Wheat": [1500, 1550, 1600, 1650, 1700, 1750],
    "Maize": [1200, 1250, 1300, 1400, 1450, 1500]
}

df = pd.DataFrame(data)

# ----------------------------
# CHARTS 📈
# ----------------------------
col1, col2 = st.columns(2)

with col1:
    fig1 = px.line(df, x="Month", y=["Rice", "Wheat", "Maize"],
                   title="🌾 Crop Price Trends",
                   markers=True)
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    rainfall = pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
        "Rainfall": [20, 35, 50, 40, 60, 80]
    })

    fig2 = px.bar(rainfall, x="Month", y="Rainfall",
                  title="🌧️ Rainfall Pattern")
    st.plotly_chart(fig2, use_container_width=True)

# ----------------------------
# QUICK INSIGHTS
# ----------------------------
st.write("---")
st.subheader("📌 Quick Insights")

insights = [
    "🌾 Rice prices are steadily increasing",
    "🌧️ Upcoming month shows higher rainfall",
    "🚜 Good time for sowing maize",
    "🏛️ 3 new government schemes available this week"
]

for i in insights:
    st.markdown(f"- {i}")