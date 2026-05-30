import streamlit as st
import pandas as pd

def show_market_prices():
    st.title("Market Prices")

    df = pd.read_csv("data/market/crop_prices.csv")

    st.dataframe(df)

    crop = st.selectbox("Select Crop", df["Crop"].unique())

    filtered = df[df["Crop"] == crop]

    st.write(filtered)