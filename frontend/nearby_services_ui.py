import streamlit as st
import folium
from streamlit_folium import st_folium

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="RythuMitra AI - Nearby Services",
    layout="wide",
    page_icon="🗺️"
)

# ----------------------------
# THEME CSS 🌿
# ----------------------------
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
        padding: 15px;
        border-radius: 12px;
        box-shadow: 0px 2px 10px rgba(0,0,0,0.08);
        margin-bottom: 10px;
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

# ----------------------------
# HEADER
# ----------------------------
st.markdown("<div class='title'>🗺️ Nearby Agricultural Services</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Find fertilizer shops, markets & storage centers near you</div>", unsafe_allow_html=True)

# ----------------------------
# MOCK FARM SERVICES DATA 📍
# ----------------------------
services = [
    {"name": "Krishna Fertilizers", "type": "Fertilizer Shop", "lat": 17.6868, "lon": 83.2185, "info": "Urea, DAP, organic fertilizers available"},
    {"name": "Green Agri Market Yard", "type": "Market Yard", "lat": 17.6900, "lon": 83.2200, "info": "Daily crop trading center"},
    {"name": "Sai Cold Storage", "type": "Storage Facility", "lat": 17.6805, "lon": 83.2102, "info": "Cold storage for vegetables & fruits"},
    {"name": "Rythu Agro Center", "type": "Fertilizer Shop", "lat": 17.6950, "lon": 83.2150, "info": "Seeds, pesticides, tools available"},
    {"name": "District Market Yard", "type": "Market Yard", "lat": 17.6880, "lon": 83.2250, "info": "Wholesale crop selling hub"}
]

# ----------------------------
# FILTER UI 🎛️
# ----------------------------
service_type = st.selectbox(
    "📂 Filter Service Type",
    ["All", "Fertilizer Shop", "Market Yard", "Storage Facility"]
)

filtered = services if service_type == "All" else [
    s for s in services if s["type"] == service_type
]

# ----------------------------
# MAP CREATION 🗺️
# ----------------------------
m = folium.Map(location=[17.6868, 83.2185], zoom_start=13)

for s in filtered:
    folium.Marker(
        location=[s["lat"], s["lon"]],
        popup=f"{s['name']} - {s['info']}",
        tooltip=s["type"],
        icon=folium.Icon(color="green" if s["type"] == "Fertilizer Shop" else "blue")
    ).add_to(m)

# ----------------------------
# DISPLAY MAP
# ----------------------------
st.write("---")
st.subheader("📍 Service Map")
st_folium(m, width=1100, height=500)

# ----------------------------
# LIST VIEW 🧾
# ----------------------------
st.write("---")
st.subheader("📋 Nearby Services List")

for s in filtered:
    st.markdown(f"""
    <div class='card'>
        <h4>📍 {s['name']}</h4>
        <p><span class='tag'>{s['type']}</span></p>
        <p>ℹ️ {s['info']}</p>
    </div>
    """, unsafe_allow_html=True)