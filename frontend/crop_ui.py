import streamlit as st
from modules.crop_recommendation import recommend_crop

def show_crop_ui():

    st.title("🌾 Smart Crop Recommendation System")

    district = st.selectbox("District", ["Warangal", "Karimnagar", "Nizamabad", "Medak", "Adilabad"])
    season = st.selectbox("Season", ["Kharif", "Rabi", "Summer"])
    soil = st.selectbox("Soil Type", ["Black", "Red", "Sandy"])
    water = st.selectbox("Water Availability", ["High", "Medium", "Low"])

    if st.button("Recommend Crops"):

        results = recommend_crop(district, season, soil, water)

        st.subheader("🌾 Top Recommendations")

        for r in results:
            st.markdown("---")
            st.write(f"🌾 **Crop:** {r['crop']}")
            st.write(f"📊 Score: {r['score']}")
            st.write(f"💰 Profitability: {r['profit']}")
            st.write(f"⚠ Risk: {r['risk']}")
            st.write(f"📌 Reason: {r['reason']}")