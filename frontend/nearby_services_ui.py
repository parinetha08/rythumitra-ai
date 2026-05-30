import folium
import streamlit as st
from streamlit_folium import st_folium


SERVICES = [
    {
        "name": "Krishna Fertilizers",
        "type": "Fertilizer Shop",
        "lat": 17.6868,
        "lon": 83.2185,
        "info": "Urea, DAP and organic fertilizers available",
    },
    {
        "name": "Green Agri Market Yard",
        "type": "Market Yard",
        "lat": 17.6900,
        "lon": 83.2200,
        "info": "Daily crop trading center",
    },
    {
        "name": "Sai Cold Storage",
        "type": "Storage Facility",
        "lat": 17.6805,
        "lon": 83.2102,
        "info": "Cold storage for vegetables and fruits",
    },
    {
        "name": "Rythu Agro Center",
        "type": "Fertilizer Shop",
        "lat": 17.6950,
        "lon": 83.2150,
        "info": "Seeds, pesticides and tools available",
    },
    {
        "name": "District Market Yard",
        "type": "Market Yard",
        "lat": 17.6880,
        "lon": 83.2250,
        "info": "Wholesale crop selling hub",
    },
]


def show_nearby_services_ui():
    st.markdown(
        """
        <style>
            .title { text-align: center; font-size: 34px; font-weight: bold; color: #2d6a4f; }
            .subtitle { text-align: center; color: #40916c; margin-bottom: 20px; }
            .card {
                background-color: white; padding: 15px; border-radius: 12px;
                box-shadow: 0px 2px 10px rgba(0,0,0,0.08); margin-bottom: 10px;
            }
            .tag {
                background: #d1f7d6; padding: 4px 8px; border-radius: 8px;
                font-size: 12px; color: #2d6a4f; margin-right: 5px;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<div class='title'>Nearby Agricultural Services</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='subtitle'>Find fertilizer shops, markets and storage centers near you</div>",
        unsafe_allow_html=True,
    )

    service_type = st.selectbox(
        "Filter Service Type",
        ["All", "Fertilizer Shop", "Market Yard", "Storage Facility"],
    )

    filtered = (
        SERVICES
        if service_type == "All"
        else [service for service in SERVICES if service["type"] == service_type]
    )

    service_map = folium.Map(location=[17.6868, 83.2185], zoom_start=13)

    for service in filtered:
        color = "green" if service["type"] == "Fertilizer Shop" else "blue"
        folium.Marker(
            location=[service["lat"], service["lon"]],
            popup=f"{service['name']} - {service['info']}",
            tooltip=service["type"],
            icon=folium.Icon(color=color),
        ).add_to(service_map)

    st.write("---")
    st.subheader("Service Map")
    st_folium(service_map, width=1100, height=500)

    st.write("---")
    st.subheader("Nearby Services List")

    for service in filtered:
        st.markdown(
            f"""
            <div class='card'>
                <h4>{service['name']}</h4>
                <p><span class='tag'>{service['type']}</span></p>
                <p>{service['info']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


if __name__ == "__main__":
    st.set_page_config(page_title="RythuMitra AI - Nearby Services", layout="wide", page_icon="🗺️")
    show_nearby_services_ui()
