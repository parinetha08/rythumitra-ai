<<<<<<< HEAD
<<<<<<< HEAD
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
=======
import streamlit as st

=======
import streamlit as st

# Import UI functions from the frontend package
from frontend.crop_ui import show_crop_ui
from frontend.chatbot_ui import show_chatbot_ui
from frontend.dashboard import show_dashboard_ui
from frontend.weather_ui import show_weather_ui
from frontend.market_ui import show_market_ui
from frontend.schemes_ui import show_schemes_ui
from frontend.nearby_services_ui import show_nearby_services_ui
# from disease_ui import *
>>>>>>> 53f9e2ed16bcaf33947060b5b622b065b92ce391
from frontend.chatbot_ui import show_chatbot_ui
from frontend.crop_ui import show_crop_ui
from frontend.dashboard import show_dashboard_ui
from frontend.market_ui import show_market_ui
from frontend.nearby_services_ui import show_nearby_services_ui
from frontend.schemes_ui import show_schemes_ui
from frontend.weather_ui import show_weather_ui

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="RythuMitra AI",
    layout="wide",
    page_icon="🌾",
)


PAGES = [
    ("Home", "Dashboard", show_dashboard_ui),
    ("AI Chatbot", "Chatbot", show_chatbot_ui),
    ("Crop Planner", "Crop Recommendation", show_crop_ui),
    ("Weather", "Weather", show_weather_ui),
    ("Market", "Market Prices", show_market_ui),
    ("Schemes", "Government Schemes", show_schemes_ui),
    ("Nearby", "Nearby Services", show_nearby_services_ui),
]


st.markdown(
    """
    <style>
        .block-container {
            padding-top: 1.4rem;
            padding-bottom: 2.5rem;
        }

        [data-testid="stSidebar"] {
            background:
                radial-gradient(circle at 20% 0%, rgba(249, 178, 51, 0.42), transparent 30%),
                linear-gradient(180deg, #123526 0%, #1f5b3e 50%, #e9f6e6 50%, #fff8e8 100%);
        }

        [data-testid="stSidebar"] h2,
        [data-testid="stSidebar"] p {
            color: #f8fff6;
        }

        [data-testid="stSidebar"] .stButton > button {
            width: 100%;
            min-height: 58px;
            border: 1px solid rgba(255, 255, 255, 0.24);
            border-radius: 8px;
            background: linear-gradient(135deg, rgba(255, 255, 255, 0.18), rgba(249, 178, 51, 0.18));
            color: #f8fff6;
            font-size: 16px;
            font-weight: 850;
            text-align: left;
            padding: 0.8rem 0.95rem;
            box-shadow: 0 10px 24px rgba(13, 47, 31, 0.13);
            transition: all 160ms ease;
        }

        [data-testid="stSidebar"] .stButton > button:hover {
            background: #f9b233;
            border-color: #f9b233;
            color: #173d2b;
            transform: translateX(3px);
        }

        [data-testid="stSidebar"] hr {
            border-color: rgba(255, 255, 255, 0.26);
        }
    </style>
    """,
    unsafe_allow_html=True,
)


if "selected_page" not in st.session_state:
    st.session_state.selected_page = "Dashboard"


st.sidebar.markdown("## RythuMitra AI")
st.sidebar.caption("Farmer service center")
st.sidebar.divider()

for label, page_name, _ in PAGES:
    selected = st.session_state.selected_page == page_name
    button_label = f"{'[active] ' if selected else ''}{label}"
    if st.sidebar.button(button_label, key=f"nav_{page_name}", use_container_width=True):
        st.session_state.selected_page = page_name


for _, page_name, render_page in PAGES:
    if page_name == st.session_state.selected_page:
        render_page()
        break
<<<<<<< HEAD
>>>>>>> a4ef66c4491c70ab28a8fb162bad437f4727cd48
=======
>>>>>>> 53f9e2ed16bcaf33947060b5b622b065b92ce391
