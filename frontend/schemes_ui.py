import pandas as pd
import streamlit as st

<<<<<<< HEAD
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
=======

def show_schemes_ui():
>>>>>>> 8a4437c (Merge origin/main into local main)
    st.markdown(
        """
        <style>
            .title { text-align: center; font-size: 34px; font-weight: bold; color: #2d6a4f; }
            .subtitle { text-align: center; color: #40916c; margin-bottom: 20px; }
<<<<<<< HEAD
=======
            .card {
                background-color: white; padding: 18px; border-radius: 12px;
                box-shadow: 0px 2px 10px rgba(0,0,0,0.08); margin-bottom: 15px;
            }
            .scheme-title { font-size: 18px; font-weight: bold; color: #1b4332; }
            .tag {
                display: inline-block; background: #d1f7d6; padding: 3px 8px;
                border-radius: 8px; font-size: 12px; margin-right: 5px; color: #2d6a4f;
            }
>>>>>>> 8a4437c (Merge origin/main into local main)
        </style>
        """,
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
                    .card {
                        background-color: white; padding: 18px; border-radius: 12px;
                        box-shadow: 0px 2px 10px rgba(0,0,0,0.08); margin-bottom: 15px;
                    }
                    .scheme-title { font-size: 18px; font-weight: bold; color: #1b4332; }
                    .tag {
                        display: inline-block; background: #d1f7d6; padding: 3px 8px;
                        border-radius: 8px; font-size: 12px; margin-right: 5px; color: #2d6a4f;
                    }
                </style>
                """,
                unsafe_allow_html=True,
            )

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
=======
    st.markdown("<div class='title'>Government Schemes</div>", unsafe_allow_html=True)
    st.markdown("<div class='subtitle'>Find eligible farmer welfare schemes</div>", unsafe_allow_html=True)

    search = st.text_input("Search Schemes")

    col1, col2 = st.columns(2)
    with col1:
        category = st.selectbox("Category", ["All", "Loan", "Subsidy", "Insurance", "Equipment"])
    with col2:
        st.selectbox("State", ["Andhra Pradesh", "Telangana", "Karnataka"])

    schemes = [
        {
            "name": "PM-Kisan Samman Nidhi",
            "category": "Subsidy",
            "benefit": "Rs 6000/year income support",
            "eligibility": "Small and marginal farmers",
        },
        {
            "name": "Crop Insurance Scheme",
            "category": "Insurance",
            "benefit": "Crop loss coverage up to 90%",
            "eligibility": "All registered farmers",
        },
        {
            "name": "Kisan Credit Card (KCC)",
            "category": "Loan",
            "benefit": "Low-interest crop loans",
            "eligibility": "Land-owning farmers",
        },
        {
            "name": "Subsidy on Fertilizers",
            "category": "Subsidy",
            "benefit": "Up to 50% fertilizer subsidy",
            "eligibility": "All farmers",
        },
        {
            "name": "Farm Mechanization Scheme",
            "category": "Equipment",
            "benefit": "Subsidy on tractors and tools",
            "eligibility": "Farmer groups and individuals",
        },
    ]

    filtered_df = pd.DataFrame(schemes)
    if category != "All":
        filtered_df = filtered_df[filtered_df["category"] == category]
    if search:
        filtered_df = filtered_df[
            filtered_df["name"].str.lower().str.contains(search.lower(), regex=False)
        ]

    st.write("---")
    st.subheader("Available Schemes")

    if filtered_df.empty:
        st.warning("No schemes found matching your criteria.")
    else:
        for _, row in filtered_df.iterrows():
            st.markdown(
                f"""
                <div class='card'>
                    <div class='scheme-title'>{row['name']}</div>
                    <p><span class='tag'>{row['category']}</span></p>
                    <p><b>Benefit:</b> {row['benefit']}</p>
                    <p><b>Eligibility:</b> {row['eligibility']}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.write("---")
    st.subheader("Eligibility Checker")

    land = st.number_input("Land Size (acres)", min_value=0.0, value=2.0)
    income = st.number_input("Annual Income (Rs)", min_value=0, value=50000)
    farmer_type = st.selectbox("Farmer Type", ["Small Farmer", "Large Farmer", "Tenant Farmer"])

    if st.button("Check Eligibility"):
        eligible = []

        if land <= 2:
            eligible.append("PM-Kisan Samman Nidhi")
        if income < 100000:
            eligible.append("Crop Insurance Scheme")
        if farmer_type == "Small Farmer":
            eligible.append("Kisan Credit Card (KCC)")

        if eligible:
            st.success("You are eligible for:")
            for scheme in eligible:
                st.markdown(f"- {scheme}")
        else:
            st.info("No specific schemes matched your profile.")


if __name__ == "__main__":
    st.set_page_config(page_title="RythuMitra AI - Schemes", layout="wide", page_icon="🏛️")
>>>>>>> 8a4437c (Merge origin/main into local main)
    show_schemes_ui()
