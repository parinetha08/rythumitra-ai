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
    summarize_recommendations,
)


def _inject_css():
    st.markdown(
        """
        <style>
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
            .scheme-card {
                background-color: white;
                padding: 18px;
                border-radius: 8px;
                box-shadow: 0px 2px 10px rgba(0,0,0,0.08);
                margin-bottom: 15px;
            }
            .scheme-title {
                font-size: 18px;
                font-weight: bold;
                color: #1b4332;
            }
            .tag {
                display: inline-block;
                background: #d1f7d6;
                padding: 3px 8px;
                border-radius: 8px;
                font-size: 12px;
                margin-right: 5px;
                color: #2d6a4f;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def show_schemes_ui():
    _inject_css()

    st.markdown("<div class='title'>Government Schemes Advisor</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='subtitle'>Rank central and Telangana support schemes for your farm profile</div>",
        unsafe_allow_html=True,
    )

    st.subheader("Farmer Details")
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

    if st.button("Recommend Schemes", use_container_width=True):
        st.session_state.scheme_recommendations = recommend_schemes(profile)
        st.session_state.scheme_profile = profile

    recommendations = st.session_state.get("scheme_recommendations")
    saved_profile = st.session_state.get("scheme_profile", profile)
    if not recommendations:
        st.info("Select farmer details and click Recommend Schemes.")
        return

    top_three, expected_benefits, deadlines, telugu_summary = summarize_recommendations(
        recommendations,
        saved_profile,
    )

    st.write("---")
    st.subheader("Top Recommended Schemes")
    for scheme in top_three:
        st.markdown(
            f"""
            <div class="scheme-card">
                <div class="scheme-title">{scheme["Scheme Name"]}</div>
                <span class="tag">{scheme["Government Type"]}</span>
                <span class="tag">{scheme["Priority Level"]} Priority</span>
                <p><b>Eligibility Score:</b> {scheme["Eligibility Score (%)"]}%</p>
                <p><b>Why it matches:</b> {scheme["Why it matches the farmer"]}</p>
                <p><b>Benefits:</b> {scheme["Key Benefits"]}</p>
                <p><b>How to Apply:</b> {scheme["How to Apply"]}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.subheader("Expected Benefits")
    for item in expected_benefits:
        st.success(item)

    st.subheader("Deadline Notes")
    for item in deadlines:
        st.info(item)

    st.subheader("Simple Telugu Summary")
    st.write(telugu_summary)

    st.subheader("All Schemes Table")
    table = pd.DataFrame(recommendations)
    st.dataframe(table, use_container_width=True, hide_index=True)


if __name__ == "__main__":
    st.set_page_config(page_title="RythuMitra AI - Schemes", layout="wide", page_icon="S")
    show_schemes_ui()
