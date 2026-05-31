import base64
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st
import streamlit.components.v1 as components


ASSET_DIR = Path(__file__).resolve().parents[1] / "assets"


def _image_uri(relative_path):
    path = ASSET_DIR / relative_path
    if not path.exists():
        return ""

    mime = "image/png" if path.suffix.lower() == ".png" else "image/jpeg"
    encoded = base64.b64encode(path.read_bytes()).decode("utf-8")
    return f"data:{mime};base64,{encoded}"


def _inject_css(images):
    st.markdown(
        f"""
        <style>
            .stApp {{
                background:
                    linear-gradient(180deg, rgba(255, 252, 240, 0.95), rgba(235, 249, 238, 0.98)),
                    url("{images["farmland"]}");
                background-size: cover;
                background-attachment: fixed;
                background-position: center;
            }}

            .home-wrap {{
                overflow: hidden;
            }}

            .image-stage {{
                min-height: 48vh;
                border-radius: 8px;
                overflow: hidden;
                position: relative;
                background: #173d2b;
                box-shadow: 0 18px 44px rgba(20, 62, 39, 0.24);
            }}

            .image-stage::after {{
                content: "";
                position: absolute;
                inset: 0;
                background:
                    linear-gradient(90deg, rgba(12, 42, 28, 0.72), rgba(12, 42, 28, 0.06) 38%, rgba(12, 42, 28, 0.68)),
                    linear-gradient(180deg, transparent 58%, rgba(10, 34, 23, 0.68));
                pointer-events: none;
            }}

            .scroll-track {{
                display: flex;
                width: max-content;
                height: 48vh;
                animation: farmerScroll 34s linear infinite;
            }}

            .image-stage:hover .scroll-track {{
                animation-play-state: paused;
            }}

            .scroll-photo {{
                width: min(56vw, 760px);
                min-width: min(56vw, 760px);
                height: 48vh;
                background-size: cover;
                background-position: center;
                filter: saturate(1.08) contrast(1.03);
            }}

            .photo-a {{ background-image: url("{images["farmer"]}"); }}
            .photo-b {{ background-image: url("{images["farmland"]}"); }}
            .photo-c {{ background-image: url("{images["banner"]}"); }}
            .photo-d {{ background-image: url("{images["dashboard"]}"); }}
            .photo-e {{ background-image: url("{images["logo"]}"); }}

            @keyframes farmerScroll {{
                from {{ transform: translateX(0); }}
                to {{ transform: translateX(-50%); }}
            }}

            .app-heading {{
                margin: 28px 0 18px;
                padding: 30px;
                border-radius: 8px;
                background:
                    linear-gradient(135deg, rgba(255, 255, 255, 0.96), rgba(255, 249, 229, 0.94)),
                    linear-gradient(135deg, #2f7d4d, #f9b233);
                border: 1px solid rgba(47, 125, 77, 0.16);
                box-shadow: 0 14px 30px rgba(31, 91, 62, 0.13);
            }}

            .app-title {{
                margin: 0;
                color: #123526;
                font-size: clamp(44px, 6vw, 82px);
                line-height: 0.95;
                font-weight: 950;
                letter-spacing: 0;
            }}

            .app-copy {{
                max-width: 900px;
                margin-top: 14px;
                color: #44594d;
                font-size: 19px;
                line-height: 1.55;
            }}

            .chip-row {{
                display: flex;
                flex-wrap: wrap;
                gap: 10px;
                margin-top: 20px;
            }}

            .chip {{
                border-radius: 999px;
                padding: 10px 14px;
                color: #ffffff;
                font-weight: 850;
                box-shadow: 0 8px 18px rgba(37, 68, 44, 0.14);
            }}

            .chip.green {{ background: #2f7d4d; }}
            .chip.gold {{ background: #d98b12; }}
            .chip.blue {{ background: #1d70a2; }}
            .chip.red {{ background: #b94b3a; }}
            .chip.purple {{ background: #7252a3; }}
            .chip.teal {{ background: #148a83; }}

            .section-title {{
                margin: 28px 0 6px;
                color: #123526;
                font-size: 30px;
                font-weight: 950;
            }}

            .section-copy {{
                color: #53675b;
                margin-bottom: 18px;
            }}

            .glance-card, .news-card {{
                min-height: 132px;
                padding: 18px;
                border-radius: 8px;
                color: #ffffff;
                box-shadow: 0 14px 28px rgba(31, 91, 62, 0.14);
            }}

            .glance-card.one {{ background: linear-gradient(135deg, #2f7d4d, #58a65c); }}
            .glance-card.two {{ background: linear-gradient(135deg, #1d70a2, #3aa4c8); }}
            .glance-card.three {{ background: linear-gradient(135deg, #d98b12, #f0b43c); color: #173d2b; }}
            .glance-card.four {{ background: linear-gradient(135deg, #b94b3a, #e0744f); }}
            .glance-card.five {{ background: linear-gradient(135deg, #7252a3, #9974c7); }}

            .glance-value {{
                font-size: 30px;
                font-weight: 950;
                margin-bottom: 4px;
            }}

            .glance-label {{
                font-size: 14px;
                font-weight: 850;
                opacity: 0.9;
            }}

            .glance-note {{
                margin-top: 10px;
                font-size: 14px;
                line-height: 1.35;
                opacity: 0.92;
            }}

            .news-card {{
                background: rgba(255, 255, 255, 0.94);
                color: #42554a;
                border: 1px solid #dce8d7;
            }}

            .news-tag {{
                display: inline-block;
                margin-bottom: 10px;
                padding: 5px 9px;
                border-radius: 999px;
                background: #fff0bd;
                color: #80550a;
                font-size: 12px;
                font-weight: 900;
            }}

            .news-title {{
                color: #173d2b;
                font-size: 18px;
                font-weight: 950;
                margin-bottom: 8px;
            }}

            div[data-testid="stSelectbox"],
            div[data-testid="stMultiSelect"],
            div[data-testid="stSegmentedControl"] {{
                background: rgba(255, 255, 255, 0.78);
                border-radius: 8px;
                padding: 8px;
                border: 1px solid rgba(47, 125, 77, 0.13);
            }}

            @media (max-width: 900px) {{
                .scroll-photo {{
                    width: 86vw;
                    min-width: 86vw;
                }}

                .app-heading {{
                    padding: 22px;
                }}
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def _glance_card(css_class, value, label, note):
    st.markdown(
        f"""
        <div class="glance-card {css_class}">
            <div class="glance-value">{value}</div>
            <div class="glance-label">{label}</div>
            <div class="glance-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def show_dashboard_ui():
    images = {
        "farmer": _image_uri("images/farmer_bg.png"),
        "farmland": _image_uri("images/farmland.jpg"),
        "dashboard": _image_uri("images/dashboard_bg.png"),
        "banner": _image_uri("banner.jpg"),
        "logo": _image_uri("logo.jpg"),
    }
    _inject_css(images)

    components.html(
        """
        <div class="home-wrap">
            <section class="image-stage">
                <div class="scroll-track">
                    <div class="scroll-photo photo-a"></div>
                    <div class="scroll-photo photo-b"></div>
                    <div class="scroll-photo photo-c"></div>
                    <div class="scroll-photo photo-d"></div>
                    <div class="scroll-photo photo-e"></div>
                    <div class="scroll-photo photo-a"></div>
                    <div class="scroll-photo photo-b"></div>
                    <div class="scroll-photo photo-c"></div>
                    <div class="scroll-photo photo-d"></div>
                    <div class="scroll-photo photo-e"></div>
                </div>
            </section>

            <section class="app-heading">
                <h1 class="app-title">RythuMitra AI</h1>
                <div class="app-copy">
                    RythuMitra AI brings weather, crop planning, mandi prices, government schemes,
                    nearby services, and farmer guidance into one simple dashboard.
                    It helps farmers make faster decisions for irrigation, sowing, selling, and daily field work.
                </div>
                <div class="chip-row">
                    <span class="chip green">AI Chatbot</span>
                    <span class="chip gold">Crop Recommendation</span>
                    <span class="chip blue">Weather Alerts</span>
                    <span class="chip red">Market Prices</span>
                    <span class="chip purple">Government Schemes</span>
                    <span class="chip teal">Nearby Services</span>
                </div>
            </section>
        </div>
        """,
        height=520,
        scrolling=False,
    )

    st.markdown('<div class="section-title">Today\'s Glance</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-copy">Select district, season, and crop to update humidity, irrigation demand, suitable crops, and price outlook.</div>',
        unsafe_allow_html=True,
    )

    district_col, season_col, crop_col = st.columns(3)
    with district_col:
        district = st.selectbox("District", ["Warangal", "Karimnagar", "Nizamabad", "Medak", "Adilabad"])
    with season_col:
        season = st.segmented_control("Season", ["Kharif", "Rabi", "Summer"], default="Kharif")
    with crop_col:
        crop_focus = st.selectbox("Crop", ["Rice", "Wheat", "Maize", "Cotton", "Tomato"])

    district_data = {
        "Warangal": {"temp": 32, "humidity": 68, "irrigation": "Medium", "soil": "Red soil"},
        "Karimnagar": {"temp": 34, "humidity": 61, "irrigation": "High", "soil": "Black soil"},
        "Nizamabad": {"temp": 31, "humidity": 72, "irrigation": "Low", "soil": "Alluvial soil"},
        "Medak": {"temp": 30, "humidity": 65, "irrigation": "Medium", "soil": "Sandy loam"},
        "Adilabad": {"temp": 29, "humidity": 76, "irrigation": "Low", "soil": "Black cotton soil"},
    }
    crop_by_season = {
        "Kharif": "Rice, Cotton, Maize",
        "Rabi": "Wheat, Chickpea, Mustard",
        "Summer": "Tomato, Green gram, Vegetables",
    }
    crop_prices = {"Rice": 2300, "Wheat": 1750, "Maize": 1500, "Cotton": 6900, "Tomato": 1520}
    crop_tips = {
        "Rice": "Maintain standing water only when the field needs it.",
        "Wheat": "Plan irrigation around crown root and flowering stages.",
        "Maize": "Watch soil moisture during tasseling.",
        "Cotton": "Monitor sucking pests after humid days.",
        "Tomato": "Use staking and avoid excess water near roots.",
    }

    selected = district_data[district]
    glance_cols = st.columns(5)
    with glance_cols[0]:
        _glance_card("one", f"{selected['temp']} C", "Temperature", f"{district} field condition")
    with glance_cols[1]:
        _glance_card("two", f"{selected['humidity']}%", "Humidity", "Useful for spray and disease planning")
    with glance_cols[2]:
        _glance_card("three", selected["irrigation"], "Irrigation Demand", f"{selected['soil']} moisture watch")
    with glance_cols[3]:
        _glance_card("four", crop_by_season[season], "Suitable Crops", f"Best list for {season}")
    with glance_cols[4]:
        _glance_card("five", f"Rs {crop_prices[crop_focus]:,}", "Market Price", f"{crop_focus} planning price")

    st.markdown('<div class="section-title">Interactive Farm Intelligence</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-copy">Compare rainfall pattern and selected crop price movement for better sowing and selling decisions.</div>',
        unsafe_allow_html=True,
    )

    selected_crops = st.multiselect(
        "Type of crops to compare",
        ["Rice", "Wheat", "Maize", "Cotton", "Tomato"],
        default=[crop_focus, "Maize"] if crop_focus != "Maize" else ["Maize", "Rice"],
    )

    price_data = pd.DataFrame(
        {
            "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
            "Rice": [1800, 1900, 2000, 2100, 2200, 2300],
            "Wheat": [1500, 1550, 1600, 1650, 1700, 1750],
            "Maize": [1200, 1250, 1300, 1400, 1450, 1500],
            "Cotton": [5900, 6100, 6400, 6350, 6600, 6900],
            "Tomato": [900, 1200, 980, 1450, 1600, 1520],
        }
    )
    rainfall = pd.DataFrame(
        {
            "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
            "Rainfall": [20, 35, 50, 40, 60, 80],
            "Irrigation Need": [78, 66, 55, 58, 44, 31],
        }
    )

    chart_col, rain_col = st.columns(2)
    with chart_col:
        crops_to_show = selected_crops or [crop_focus]
        fig1 = px.line(
            price_data,
            x="Month",
            y=crops_to_show,
            markers=True,
            title=f"Crop Price Trend in {district}",
            template="plotly_white",
        )
        fig1.update_layout(title_font_color="#173d2b", hovermode="x unified", legend_title_text="Crop")
        st.plotly_chart(fig1, use_container_width=True)

    with rain_col:
        rainfall_view = rainfall.melt("Month", var_name="Measure", value_name="Value")
        fig2 = px.bar(
            rainfall_view,
            x="Month",
            y="Value",
            color="Measure",
            barmode="group",
            title=f"Rainfall Pattern and Irrigation Need for {season}",
            template="plotly_white",
            color_discrete_map={"Rainfall": "#1d70a2", "Irrigation Need": "#d98b12"},
        )
        fig2.update_layout(title_font_color="#173d2b", legend_title_text="")
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown('<div class="section-title">Field Insights and Farming News</div>', unsafe_allow_html=True)
    news_cols = st.columns(3)
    news_items = [
        (
            "Weather advisory",
            f"{district} has {selected['humidity']}% humidity. Complete spraying during cooler hours and avoid windy periods.",
        ),
        (
            "Crop action",
            f"{crop_focus}: {crop_tips[crop_focus]} Irrigation demand is {selected['irrigation'].lower()} today.",
        ),
        (
            "Market watch",
            f"{crop_focus} is tracking near Rs {crop_prices[crop_focus]:,}. Compare mandi prices before deciding where to sell.",
        ),
    ]

    for col, (tag, text) in zip(news_cols, news_items):
        with col:
            st.markdown(
                f"""
                <div class="news-card">
                    <div class="news-tag">{tag}</div>
                    <div class="news-title">{season} update for farmers</div>
                    <div>{text}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


if __name__ == "__main__":
    st.set_page_config(page_title="RythuMitra AI - Dashboard", layout="wide", page_icon="🌾")
    show_dashboard_ui()
