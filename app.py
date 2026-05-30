import streamlit as st
from frontend.crop_ui import show_crop_ui

st.set_page_config(page_title="RythuMitra AI")

menu = st.sidebar.selectbox("Menu", ["Crop Recommendation"])

if menu == "Crop Recommendation":
    show_crop_ui()