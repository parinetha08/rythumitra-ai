import streamlit as st

from frontend.crop_ui import show_crop_ui
from modules.market_price import show_market_prices

# If you later move to full modules, keep these ready:
# from chatbot_ui import *
# from dashboard import *
# from weather_ui import *
# from market_ui import *
# from schemes_ui import *
# from nearby_services_ui import *
# from disease_ui import *

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="RythuMitra AI 🌾",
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
</style>
""", unsafe_allow_html=True)

# ----------------------------
# HEADER 🌾
# ----------------------------
st.markdown("<div class='title'>🌾 RythuMitra AI</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Smart Farmer Ecosystem Platform</div>", unsafe_allow_html=True)

st.write("---")

# ----------------------------
# SIDEBAR MENU 🚜
# ----------------------------
menu = st.sidebar.selectbox(
    "🚜 Menu",
    [
        "Home",
        "Crop Recommendation",
        "Market Prices"
    ]
)

# ----------------------------
# HOME PAGE 🏡
# ----------------------------
if menu == "Home":
    st.subheader("👋 Welcome Farmer!")

    st.markdown("""
    ### 🌾 Features Available:
    - 🌱 Crop Recommendation System
    - 🌦️ Weather Insights
    - 📊 Market Price Tracking
    - 🏛️ Government Schemes
    - 🗺️ Nearby Services
    - 🩺 Disease Detection AI
    - 🤖 Farming Chatbot

    👉 Select a feature from the sidebar to begin.
    """)

# ----------------------------
# CROP RECOMMENDATION MODULE 🌱
# ----------------------------
elif menu == "Crop Recommendation":
    show_crop_ui()

elif menu == "Market Prices":
    show_market_prices()
