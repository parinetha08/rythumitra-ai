import streamlit as st
import pandas as pd

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="RythuMitra AI - Crop Planner",
    layout="wide",
    page_icon="🌱"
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
        margin-top: 10px;
    }

    .tag {
        background: #d1f7d6;
        padding: 4px 8px;
        border-radius: 8px;
        font-size: 12px;
        color: #2d6a4f;
        margin-right: 5px;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------
# HEADER
# ----------------------------
st.markdown("<div class='title'>🌱 Smart Crop Recommendation System</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>AI-powered crop suggestions based on soil, season & water availability</div>", unsafe_allow_html=True)

# ----------------------------
# MOCK AI MODEL (Rule-based replacement for modules.crop_recommendation)
# ----------------------------
def recommend_crop(district, season, soil, water):
    base_data = [
        {
            "crop": "Rice",
            "score": 92,
            "profit": "High 💰",
            "risk": "Medium ⚠️",
            "reason": "Best suited for high water availability & Kharif season"
        },
        {
            "crop": "Cotton",
            "score": 85,
            "profit": "High 💰",
            "risk": "High ⚠️",
            "reason": "Performs well in black soil regions"
        },
        {
            "crop": "Maize",
            "score": 80,
            "profit": "Medium 💰",
            "risk": "Low ✅",
            "reason": "Requires moderate water and adapts well to multiple soils"
        },
        {
            "crop": "Groundnut",
            "score": 78,
            "profit": "Medium 💰",
            "risk": "Low ✅",
            "reason": "Suitable for red and sandy soils"
        },
        {
            "crop": "Chickpea",
            "score": 75,
            "profit": "Medium 💰",
            "risk": "Low ✅",
            "reason": "Best for Rabi season with low water requirement"
        }
    ]

    # Simple filtering logic (mock AI behavior)
    if water == "Low":
        base_data = [c for c in base_data if c["crop"] != "Rice"]

    if soil == "Sandy":
        base_data = [c for c in base_data if c["crop"] in ["Groundnut", "Maize", "Chickpea"]]

    if season == "Rabi":
        base_data = [c for c in base_data if c["crop"] in ["Chickpea", "Wheat", "Maize", "Groundnut"]]

    return sorted(base_data, key=lambda x: x["score"], reverse=True)

# ----------------------------
# INPUT UI 🧑‍🌾
# ----------------------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    district = st.selectbox("📍 District", ["Warangal", "Karimnagar", "Nizamabad", "Medak", "Adilabad"])

with col2:
    season = st.selectbox("🌦️ Season", ["Kharif", "Rabi", "Summer"])

with col3:
    soil = st.selectbox("🌱 Soil Type", ["Black", "Red", "Sandy"])

with col4:
    water = st.selectbox("💧 Water Availability", ["High", "Medium", "Low"])

# ----------------------------
# ACTION BUTTON 🚀
# ----------------------------
if st.button("🌾 Recommend Crops"):
    results = recommend_crop(district, season, soil, water)

    st.write("---")
    st.subheader("🌾 Top Crop Recommendations")

    if not results:
        st.warning("No suitable crops found for selected conditions.")
    else:
        cols = st.columns(3)

        for i, r in enumerate(results):
            with cols[i % 3]:
                st.markdown(f"""
                <div class='card'>
                    <h4>🌱 {r['crop']}</h4>
                    <p><span class='tag'>📊 Score: {r['score']}</span></p>
                    <p>💰 {r['profit']}</p>
                    <p>⚠️ {r['risk']}</p>
                    <p>📌 {r['reason']}</p>
                </div>
                """, unsafe_allow_html=True)

    # ----------------------------
    # SUMMARY INSIGHTS 📌
    # ----------------------------
    st.write("---")
    st.subheader("📌 AI Farming Insights")

    st.markdown(f"""
    - 🌾 Selected Season: **{season}**
    - 🌱 Soil Type: **{soil}**
    - 💧 Water Level: **{water}**
    - 📍 District: **{district}**

    💡 AI suggests focusing on crops with **low water requirement** and **soil compatibility** for better yield.
    """)