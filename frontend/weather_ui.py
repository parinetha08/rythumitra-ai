import pandas as pd
import plotly.express as px
import streamlit as st

from modules.weather_service import (
    WeatherServiceError,
    get_supported_districts,
    get_weather_forecast,
)


def _inject_css():
    st.markdown(
        """
        <style>
            .title { text-align: center; font-size: 34px; font-weight: bold; color: #2d6a4f; }
            .subtitle { text-align: center; color: #40916c; margin-bottom: 20px; }
            .card {
                background-color: white; padding: 18px; border-radius: 8px;
                box-shadow: 0px 2px 10px rgba(0,0,0,0.08); text-align: center;
                min-height: 118px;
            }
            .big {
                font-size: 25px; font-weight: bold; color: #1b4332;
                overflow-wrap: anywhere; line-height: 1.2;
            }
            .label { color: #40916c; font-size: 14px; margin-top: 8px; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _weather_card(value, label):
    st.markdown(
        f"<div class='card'><div class='big'>{value}</div><div class='label'>{label}</div></div>",
        unsafe_allow_html=True,
    )


def _load_weather(district, refresh):
    cache_key = f"weather_{district}"
    if refresh or cache_key not in st.session_state:
        st.session_state[cache_key] = get_weather_forecast(district=district, forecast_days=5)
    return st.session_state[cache_key]


def show_weather_ui():
    _inject_css()

    st.markdown("<div class='title'>Weather Intelligence</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='subtitle'>Real-time farming weather insights from WeatherAPI.com</div>",
        unsafe_allow_html=True,
    )

    districts = get_supported_districts()
    control_col1, control_col2 = st.columns([3, 1])
    with control_col1:
        district = st.selectbox("Select district", districts, index=districts.index("Warangal"))
    with control_col2:
        refresh = st.button("Refresh Weather", use_container_width=True)

    try:
        weather = _load_weather(district, refresh)
    except WeatherServiceError as exc:
        st.error(str(exc))
        st.info("Create a WeatherAPI.com key and add WEATHERAPI_KEY=your_real_key in the .env file.")
        return

    current = weather["current"]
    forecast = pd.DataFrame(weather["forecast"])

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        _weather_card(f"{current['temperature']} C", "Temperature")
    with col2:
        _weather_card(f"{current['humidity']}%", "Humidity")
    with col3:
        _weather_card(f"{current['wind_speed']} km/h", "Wind Speed")
    with col4:
        _weather_card(current["condition"], "Condition")

    meta_col1, meta_col2, meta_col3 = st.columns(3)
    meta_col1.metric("Feels Like", f"{current['feels_like']} C")
    meta_col2.metric("Current Rainfall", f"{current['precipitation']} mm")
    meta_col3.metric("Wind Gusts", f"{current['wind_gusts']} km/h")

    st.caption(
        f"Source: {weather['source']} | Location: {weather['district']} "
        f"({weather['api_location']}, {weather['region']}) | Updated: {current['observed_at']}"
    )

    st.write("---")
    st.subheader("5-Day Forecast")
    st.dataframe(
        forecast[
            [
                "date",
                "condition",
                "temp_max",
                "temp_min",
                "rain_probability",
                "rainfall_mm",
                "wind_speed",
            ]
        ],
        use_container_width=True,
        hide_index=True,
    )

    col1, col2 = st.columns(2)
    with col1:
        fig1 = px.line(
            forecast,
            x="day",
            y=["temp_max", "temp_min"],
            markers=True,
            title="Temperature Trend",
            labels={"value": "Temperature (C)", "day": "Day", "variable": "Metric"},
        )
        st.plotly_chart(fig1, use_container_width=True)
    with col2:
        fig2 = px.bar(
            forecast,
            x="day",
            y="rain_probability",
            title="Rain Probability",
            labels={"rain_probability": "Rain Probability (%)", "day": "Day"},
        )
        st.plotly_chart(fig2, use_container_width=True)

    st.write("---")
    st.subheader("Farming Advisory")
    for advice in weather["advisory"]:
        st.markdown(f"- {advice}")


if __name__ == "__main__":
    st.set_page_config(page_title="RythuMitra AI - Weather", layout="wide", page_icon="Weather")
    show_weather_ui()
