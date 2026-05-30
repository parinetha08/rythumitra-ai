import streamlit as st
import pandas as pd
import plotly.express as px

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="RythuMitra AI - Weather",
    layout="wide",
    page_icon="🌦️"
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
        padding: 18px;
        border-radius: 15px;
        box-shadow: 0px 2px 10px rgba(0,0,0,0.08);
        text-align: center;
    }

    .big {
        font-size: 26px;
        font-weight: bold;
        color: #1b4332;
    }

    .label {
        color: #40916c;
        font-size: 14px;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------
# HEADER
# ----------------------------
st.markdown("<div class='title'>🌦️ Weather Intelligence</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Real-time farming weather insights (mock data)</div>", unsafe_allow_html=True)

# ----------------------------
# CURRENT WEATHER 🌡️
# ----------------------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown("<div class='card'><div class='big'>32°C ☀️</div><div class='label'>Temperature</div></div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='card'><div class='big'>68%</div><div class='label'>Humidity</div></div>", unsafe_allow_html=True)

with col3:
    st.markdown("<div class='card'><div class='big'>12 km/h</div><div class='label'>Wind Speed</div></div>", unsafe_allow_html=True)

with col4:
    st.markdown("<div class='card'><div class='big'>Clear</div><div class='label'>Condition</div></div>", unsafe_allow_html=True)

st.write("---")

# ----------------------------
# 5-DAY FORECAST 🌤️
# ----------------------------
forecast = pd.DataFrame({
    "Day": ["Mon", "Tue", "Wed", "Thu", "Fri"],
    "Temp": [31, 33, 34, 32, 30],
    "Rainfall": [10, 20, 40, 30, 15]
})

st.subheader("📅 5-Day Forecast")

col1, col2 = st.columns(2)

with col1:
    fig1 = px.line(forecast, x="Day", y="Temp",
                   markers=True,
                   title="🌡️ Temperature Trend")
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    fig2 = px.bar(forecast, x="Day", y="Rainfall",
                   title="🌧️ Rain Probability")
    st.plotly_chart(fig2, use_container_width=True)

# ----------------------------
# FARMING ADVICE 🌾
# ----------------------------
st.write("---")
st.subheader("🌱 Farming Advisory")

advice = [
    "💧 Irrigate crops lightly due to moderate humidity",
    "🌾 Good conditions for wheat sowing",
    "🚜 Avoid pesticide spraying during windy hours",
    "🌤️ Morning hours are best for field work"
]

for a in advice:
    st.markdown(f"- {a}")