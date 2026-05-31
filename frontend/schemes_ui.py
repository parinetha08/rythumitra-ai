import pandas as pd
import streamlit as st

from modules.schemes_engine import (
    ACTIVITIES,
    CROP_TYPES,
    FARMER_CATEGORIES,
    INCOME_OPTIONS,
    LAND_OPTIONS,
    TELANGANA_DISTRICTS,
    WATER_SOURCES,
    recommend_schemes,
)


def _inject_css():
    st.markdown(
        """
        <style>
            .title { text-align: center; font-size: 34px; font-weight: bold; color: #2d6a4f; }
            .subtitle { text-align: center; color: #40916c; margin-bottom: 20px; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def show_schemes_ui():
    _inject_css()

    st.markdown("<div class='title'>ప్రభుత్వ పథకాల సలహాదారు</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='subtitle'>తెలంగాణ రైతుల కోసం Central మరియు State పథకాల ర్యాంకింగ్</div>",
        unsafe_allow_html=True,
    )

    st.subheader("రైతు వివరాలు")
    col1, col2, col3 = st.columns(3)
    with col1:
        state = st.selectbox("State", ["Telangana", "Andhra Pradesh", "Karnataka"], index=0)
        land = st.selectbox("Land Holding", LAND_OPTIONS, index=2)
        crop = st.selectbox("Crop Type", CROP_TYPES, index=0)
    with col2:
        district = st.selectbox("District", TELANGANA_DISTRICTS, index=TELANGANA_DISTRICTS.index("Warangal"))
        category = st.selectbox("Farmer Category", FARMER_CATEGORIES, index=0)
        water = st.selectbox("Water Source", WATER_SOURCES, index=0)
    with col3:
        income = st.selectbox("Annual Income", INCOME_OPTIONS, index=1)
        activity = st.selectbox("Farming Activity", ACTIVITIES, index=0)

    profile = {
        "state": state,
        "district": district,
        "land": land,
        "category": category,
        "crop": crop,
        "water": water,
        "income": income,
        "activity": activity,
    }

    if st.button("పథకాలు సిఫార్సు చేయండి", use_container_width=True):
        st.session_state.scheme_recommendations = recommend_schemes(profile)
        st.session_state.scheme_profile = profile

    recommendations = st.session_state.get("scheme_recommendations")
    saved_profile = st.session_state.get("scheme_profile", profile)
    if not recommendations:
        st.info("రైతు వివరాలు ఎంచుకుని పథకాలు సిఫార్సు చేయండి.")
        return

    st.write("---")
    st.subheader("Schemes Table")
    table = pd.DataFrame(recommendations)
    st.dataframe(table, use_container_width=True, hide_index=True)


if __name__ == "__main__":
    st.set_page_config(page_title="RythuMitra AI - Schemes", layout="wide", page_icon="Schemes")
    show_schemes_ui()
