from io import BytesIO

from PIL import Image, ImageStat
import streamlit as st
import pandas as pd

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


def show_crop_ui():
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

    st.markdown("<div class='title'>🌱 Smart Crop Recommendation System</div>", unsafe_allow_html=True)
    st.markdown("<div class='subtitle'>AI-powered crop suggestions based on soil, season & water availability</div>", unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        district = st.selectbox("📍 District", ["Warangal", "Karimnagar", "Nizamabad", "Medak", "Adilabad"])

    with col2:
        season = st.selectbox("🌦️ Season", ["Kharif", "Rabi", "Summer"])

    with col3:
        soil = st.selectbox("🌱 Soil Type", ["Black", "Red", "Sandy"])

from modules.crop_recommendation import (
    FARM_SIZES,
    SEASONS,
    SOIL_TYPES,
    TELANGANA_DISTRICTS,
    WATER_OPTIONS,
    recommend_crops,
)


def analyze_farm_image(uploaded_file):
    if uploaded_file is None:
        from io import BytesIO

        from PIL import Image, ImageStat
        import streamlit as st

        from modules.crop_recommendation import (
            FARM_SIZES,
            SEASONS,
            SOIL_TYPES,
            TELANGANA_DISTRICTS,
            WATER_OPTIONS,
            recommend_crops,
        )


        def analyze_farm_image(uploaded_file):
            if uploaded_file is None:
                return None

            image = Image.open(BytesIO(uploaded_file.getvalue())).convert("RGB")
            resized = image.resize((180, 180))
            stat = ImageStat.Stat(resized)
            red, green, blue = stat.mean
            brightness = sum(stat.mean) / 3

            if brightness < 82:
                soil = "Black Soil"
            elif red > green and red > blue:
                soil = "Red Soil"
            elif brightness > 178:
                soil = "Sandy Soil"
            else:
                soil = "Loamy Soil"

            if blue > red * 1.08 and blue > green * 1.02:
                moisture = "Standing water or wet area observed"
            elif brightness < 105 or green > 95:
                moisture = "Adequate moisture observed"
            else:
                moisture = "Dry land observed"

            vegetation = "Green vegetation visible" if green > red * 1.08 and green > blue * 1.08 else "Limited green vegetation visible"
            indicators = [vegetation, moisture]

            if green < 75 and brightness > 120:
                indicators.append("Existing crop residue possible")
            if blue > 90:
                indicators.append("Irrigation facilities or water patches may be visible")

            return {
                "image": image,
                "soil_estimation": soil,
                "moisture": moisture,
                "indicators": indicators,
            }


        def _inject_css():
            st.markdown(
                """
                <style>
                    .crop-hero {
                        padding: 30px;
                        border-radius: 8px;
                        background: linear-gradient(135deg, #123526, #2f7d4d 62%, #d98b12);
                        color: #ffffff;
                        box-shadow: 0 18px 44px rgba(20, 62, 39, 0.20);
                        margin-bottom: 22px;
                    }

                    .crop-title {
                        font-size: clamp(36px, 5vw, 62px);
                        line-height: 1;
                        margin: 0 0 10px;
                        font-weight: 950;
                        letter-spacing: 0;
                    }

                    .crop-subtitle {
                        max-width: 900px;
                        color: #e8f7e5;
                        font-size: 18px;
                        line-height: 1.55;
                    }

                    .section-title {
                        margin: 24px 0 10px;
                        color: #123526;
                        font-size: 28px;
                        font-weight: 950;
                    }

                    .image-box, .rank-card {
                        background: rgba(255, 255, 255, 0.96);
                        border: 1px solid #dbe8d5;
                        border-radius: 8px;
                        padding: 18px;
                        box-shadow: 0 12px 28px rgba(31, 91, 62, 0.12);
                    }

                    .image-box {
                        min-height: 210px;
                    }

                    .rank-card {
                        min-height: 500px;
                    }

                    .rank-card.gold { border-top: 8px solid #d99a18; }
                    .rank-card.silver { border-top: 8px solid #7a8da0; }
                    .rank-card.bronze { border-top: 8px solid #b46a35; }

                    .rank-title {
                        font-size: 25px;
                        font-weight: 950;
                        color: #173d2b;
                        margin-bottom: 8px;
                    }

                    .score-pill {
                        display: inline-block;
                        padding: 8px 11px;
                        border-radius: 999px;
                        background: #eaf7e8;
                        color: #236b43;
                        font-weight: 900;
                        margin-bottom: 12px;
                    }

                    .detail-row {
                        margin: 8px 0;
                        color: #43584d;
                    }

                    .reason-list {
                        margin-top: 12px;
                        color: #2d5d3f;
                        line-height: 1.55;
                    }

                    .stButton > button {
                        min-height: 52px;
                        border-radius: 8px;
                        border: 1px solid #2f7d4d;
                        background: #2f7d4d;
                        color: #ffffff;
                        font-weight: 900;
                        font-size: 17px;
                    }

                    .stButton > button:hover {
                        border-color: #f9b233;
                        background: #f9b233;
                        color: #173d2b;
                    }
                </style>
                """,
                unsafe_allow_html=True,
            )


        def _render_image_analyzer(insights):
            if not insights:
                return

            st.markdown('<div class="section-title">Image Analyzer</div>', unsafe_allow_html=True)
            col1, col2 = st.columns([1, 2])
            with col1:
                st.image(insights["image"], caption="Uploaded farm image", use_container_width=True)
            with col2:
                st.success("Image analyzed successfully")
                metric_col1, metric_col2 = st.columns(2)
                metric_col1.metric("Possible soil condition", insights["soil_estimation"])
                metric_col2.metric("Moisture observation", insights["moisture"])
                st.markdown("**Visible indicators:**")
                for indicator in insights["indicators"]:
                    st.markdown(f"- {indicator}")


        def _render_crop_card(crop, index):
            ranks = ["Rank 1", "Rank 2", "Rank 3"]
            classes = ["gold", "silver", "bronze"]
            reasons = "".join(f"<div>- {reason}</div>" for reason in crop["reasons"][:2])
            seasons = ", ".join(crop["seasons"])
            soils = ", ".join(crop["soils"])

            st.markdown(
                f"""
                <div class="rank-card {classes[index]}">
                    <div class="rank-title">{ranks[index]}: {crop["crop"]}</div>
                    <div class="score-pill">Suitability Score: {crop["score"]}%</div>
                    <div class="detail-row"><b>Expected Profit:</b> {crop["profit"]}</div>
                    <div class="detail-row"><b>Estimated Cost:</b> {crop["cost"]}</div>
                    <div class="detail-row"><b>Profitability:</b> {crop["profitability"]}</div>
                    <div class="detail-row"><b>Water Requirement:</b> {crop["water"]}</div>
                    <div class="detail-row"><b>Market Demand:</b> {crop["market_demand"]}</div>
                    <div class="detail-row"><b>Risk Level:</b> {crop["risk"]}</div>
                    <div class="detail-row"><b>District Suitability:</b> {crop["district_suitability"]}</div>
                    <div class="detail-row"><b>Suitable Season:</b> {seasons}</div>
                    <div class="detail-row"><b>Suitable Soil:</b> {soils}</div>
                    <div class="reason-list"><b>Why this crop?</b>{reasons}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


        def show_crop_ui():
            _inject_css()

            st.markdown(
                """
                <section class="crop-hero">
                    <h1 class="crop-title">Smart Crop Recommendation</h1>
                    <div class="crop-subtitle">
                        Enter farm details, upload an optional image, and get the top 3 crop recommendations with full details.
                    </div>
                </section>
                """,
                unsafe_allow_html=True,
            )

            st.markdown('<div class="section-title">Farmer Inputs</div>', unsafe_allow_html=True)
            col1, col2, col3 = st.columns(3)
            with col1:
                district = st.selectbox("District", TELANGANA_DISTRICTS, index=TELANGANA_DISTRICTS.index("Warangal"))
            with col2:
                season = st.selectbox("Season", SEASONS)
            with col3:
                soil_type = st.selectbox("Soil Type", SOIL_TYPES)

            col4, col5, col6 = st.columns(3)
            with col4:
                water_availability = st.selectbox("Water Availability", WATER_OPTIONS)
            with col5:
                farm_size = st.selectbox("Farm Size", FARM_SIZES)
            with col6:
                uploaded_file = st.file_uploader("Upload Farm Image", type=["jpg", "jpeg", "png"])

            # Show quick summary
            st.markdown(f"- 🌾 Selected Season: **{season}**  - 🌱 Soil Type: **{soil_type}**  - 💧 Water Level: **{water_availability}**  - 📍 District: **{district}**")

            image_insights = analyze_farm_image(uploaded_file)
            _render_image_analyzer(image_insights)

            if st.button("Recommend Top 3 Crops", use_container_width=True):
                st.session_state.crop_results = recommend_crops(
                    district,
                    season,
                    soil_type,
                    water_availability,
                    farm_size,
                    image_insights,
                    limit=3,
                )

            results = st.session_state.get("crop_results")
            if not results:
                return

            st.markdown('<div class="section-title">Top 3 Recommendations</div>', unsafe_allow_html=True)
            card_cols = st.columns(3)
            for index, crop in enumerate(results):
                with card_cols[index]:
                    _render_crop_card(crop, index)


        if __name__ == "__main__":
            st.set_page_config(page_title="RythuMitra AI - Crop Planner", layout="wide", page_icon="🌱")
            show_crop_ui()

            .rank-card.gold { border-top: 8px solid #d99a18; }
            .rank-card.silver { border-top: 8px solid #7a8da0; }
            .rank-card.bronze { border-top: 8px solid #b46a35; }

            .rank-title {
                font-size: 25px;
                font-weight: 950;
                color: #173d2b;
                margin-bottom: 8px;
            }

            .score-pill {
                display: inline-block;
                padding: 8px 11px;
                border-radius: 999px;
                background: #eaf7e8;
                color: #236b43;
                font-weight: 900;
                margin-bottom: 12px;
            }

            .detail-row {
                margin: 8px 0;
                color: #43584d;
            }

            .reason-list {
                margin-top: 12px;
                color: #2d5d3f;
                line-height: 1.55;
            }

            .stButton > button {
                min-height: 52px;
                border-radius: 8px;
                border: 1px solid #2f7d4d;
                background: #2f7d4d;
                color: #ffffff;
                font-weight: 900;
                font-size: 17px;
            }

            .stButton > button:hover {
                border-color: #f9b233;
                background: #f9b233;
                color: #173d2b;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _render_image_analyzer(insights):
    if not insights:
        return

    st.markdown('<div class="section-title">Image Analyzer</div>', unsafe_allow_html=True)
    col1, col2 = st.columns([1, 2])
    with col1:
        st.image(insights["image"], caption="Uploaded farm image", use_container_width=True)
    with col2:
        st.success("Image analyzed successfully")
        metric_col1, metric_col2 = st.columns(2)
        metric_col1.metric("Possible soil condition", insights["soil_estimation"])
        metric_col2.metric("Moisture observation", insights["moisture"])
        st.markdown("**Visible indicators:**")
        for indicator in insights["indicators"]:
            st.markdown(f"- {indicator}")


def _render_crop_card(crop, index):
    ranks = ["Rank 1", "Rank 2", "Rank 3"]
    classes = ["gold", "silver", "bronze"]
    reasons = "".join(f"<div>- {reason}</div>" for reason in crop["reasons"][:2])
    seasons = ", ".join(crop["seasons"])
    soils = ", ".join(crop["soils"])

    st.markdown(
        f"""
        <div class="rank-card {classes[index]}">
            <div class="rank-title">{ranks[index]}: {crop["crop"]}</div>
            <div class="score-pill">Suitability Score: {crop["score"]}%</div>
            <div class="detail-row"><b>Expected Profit:</b> {crop["profit"]}</div>
            <div class="detail-row"><b>Estimated Cost:</b> {crop["cost"]}</div>
            <div class="detail-row"><b>Profitability:</b> {crop["profitability"]}</div>
            <div class="detail-row"><b>Water Requirement:</b> {crop["water"]}</div>
            <div class="detail-row"><b>Market Demand:</b> {crop["market_demand"]}</div>
            <div class="detail-row"><b>Risk Level:</b> {crop["risk"]}</div>
            <div class="detail-row"><b>District Suitability:</b> {crop["district_suitability"]}</div>
            <div class="detail-row"><b>Suitable Season:</b> {seasons}</div>
            <div class="detail-row"><b>Suitable Soil:</b> {soils}</div>
            <div class="reason-list"><b>Why this crop?</b>{reasons}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_crop_ui():
    _inject_css()

    st.markdown(
        """
        <section class="crop-hero">
            <h1 class="crop-title">Smart Crop Recommendation</h1>
            <div class="crop-subtitle">
                Enter farm details, upload an optional image, and get only the top 3 crop recommendations with full details.
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-title">Farmer Inputs</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        district = st.selectbox("District", TELANGANA_DISTRICTS, index=TELANGANA_DISTRICTS.index("Warangal"))
    with col2:
        season = st.selectbox("Season", SEASONS)
    with col3:
        soil_type = st.selectbox("Soil Type", SOIL_TYPES)

    with col4:
        water_availability = st.selectbox("Water Availability", WATER_OPTIONS)
    with col5:
        farm_size = st.selectbox("Farm Size", FARM_SIZES)
    with col6:
        uploaded_file = st.file_uploader("Upload Farm Image", type=["jpg", "jpeg", "png"])

    image_insights = analyze_farm_image(uploaded_file)
    _render_image_analyzer(image_insights)

    if st.button("Recommend Top 3 Crops", use_container_width=True):
        st.session_state.crop_results = recommend_crops(
            district,
            season,
            soil_type,
            water_availability,
            farm_size,
            image_insights,
            limit=3,
        )

    results = st.session_state.get("crop_results")
    if not results:
        return

    st.markdown('<div class="section-title">Top 3 Recommendations</div>', unsafe_allow_html=True)
    card_cols = st.columns(3)
    for index, crop in enumerate(results):
        with card_cols[index]:
            _render_crop_card(crop, index)


        st.markdown(f"""
        - 🌾 Selected Season: **{season}**
        - 🌱 Soil Type: **{soil}**
        - 💧 Water Level: **{water}**
        - 📍 District: **{district}**

        💡 AI suggests focusing on crops with **low water requirement** and **soil compatibility** for better yield.
        """)

    col4, col5, col6 = st.columns(3)
    with col4:
        water_availability = st.selectbox("Water Availability", WATER_OPTIONS)
    with col5:
        farm_size = st.selectbox("Farm Size", FARM_SIZES)
    with col6:
        uploaded_file = st.file_uploader("Upload Farm Image", type=["jpg", "jpeg", "png"])

    image_insights = analyze_farm_image(uploaded_file)
    _render_image_analyzer(image_insights)

    if st.button("Recommend Top 3 Crops", use_container_width=True):
        st.session_state.crop_results = recommend_crops(
            district,
            season,
            soil_type,
            water_availability,
            farm_size,
            image_insights,
            limit=3,
        )

    results = st.session_state.get("crop_results")
    if not results:
        return

    st.markdown('<div class="section-title">Top 3 Recommendations</div>', unsafe_allow_html=True)
    card_cols = st.columns(3)
    for index, crop in enumerate(results):
        with card_cols[index]:
            _render_crop_card(crop, index)


if __name__ == "__main__":
    st.set_page_config(page_title="RythuMitra AI - Crop Planner", layout="wide", page_icon="🌱")
    show_crop_ui()
