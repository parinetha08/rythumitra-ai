import pandas as pd
import plotly.express as px
import streamlit as st


def show_market_ui():
    st.markdown(
        """
        <style>
            .title { text-align: center; font-size: 34px; font-weight: bold; color: #2d6a4f; }
            .subtitle { text-align: center; color: #40916c; margin-bottom: 20px; }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<div class='title'>Crop Market Prices</div>", unsafe_allow_html=True)
    st.markdown("<div class='subtitle'>Compare crop prices across districts</div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        crop = st.selectbox("Select Crop", ["Rice", "Wheat", "Maize", "Cotton", "Tomato"])
    with col2:
        st.selectbox("Select District", ["Guntur", "Krishna", "Nellore", "Chittoor", "Visakhapatnam"])

    st.write("---")

    df = pd.DataFrame(
        {
            "District": ["Guntur", "Krishna", "Nellore", "Chittoor", "Visakhapatnam"],
            "Rice": [2200, 2100, 2000, 2300, 2150],
            "Wheat": [1800, 1750, 1700, 1850, 1780],
            "Maize": [1500, 1450, 1400, 1550, 1480],
            "Cotton": [6500, 6400, 6300, 6600, 6450],
            "Tomato": [1200, 1100, 1300, 1250, 1150],
        }
    )

    st.subheader("Market Price Table")
    st.dataframe(df, use_container_width=True)

    fig = px.bar(
        df[["District", crop]],
        x="District",
        y=crop,
        title=f"{crop} Price Comparison Across Districts",
        text_auto=True,
    )
    st.plotly_chart(fig, use_container_width=True)

    st.write("---")
    st.subheader("Market Insights")

    for insight in [
        f"{crop} has high demand in the Guntur region.",
        "Prices fluctuate based on rainfall and supply.",
        "Farmers should track weekly price trends before selling.",
        "Middlemen impact varies across districts.",
    ]:
        st.markdown(f"- {insight}")


if __name__ == "__main__":
    st.set_page_config(page_title="RythuMitra AI - Market Prices", layout="wide", page_icon="📊")
    show_market_ui()
