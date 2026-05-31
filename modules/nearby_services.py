import streamlit as st
import pandas as pd

def show_nearby_services():

    st.header("Seed Stores")

    seed = pd.read_csv("data/vendors/seed_stores.csv")
    st.dataframe(seed)

    st.header("Fertilizer Shops")

    fert = pd.read_csv("data/vendors/fertilizer_shops.csv")
    st.dataframe(fert)

    st.header("Warehouses")

    ware = pd.read_csv("data/vendors/warehouses.csv")
    st.dataframe(ware)