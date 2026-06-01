import streamlit as st
import folium
from streamlit_folium import st_folium
from geopy.geocoders import Nominatim

st.set_page_config(page_title="NammaSafety - RoadSoS", page_icon="🚨")
st.title("🚨 NammaSafety - RoadSoS")
st.subheader("Road Accident Emergency Assistant")

# Multi-city Emergency Data
city_data = {
    "chennai": {
        "🏥 Hospitals": [
            {"name": "Rajiv Gandhi Government Hospital", "phone": "044-25305000", "lat": 13.0827, "lon": 80.2707},
            {"name": "Stanley Medical College Hospital", "phone": "044-25281349", "lat": 13.1067, "lon": 80.2906},
            {"name": "Kilpauk Medical College Hospital", "phone": "044-26421222", "lat": 13.0878, "lon": 80.2401},
            {"name": "Apollo Hospital Chennai", "phone": "044-28290200", "lat": 13.0569, "lon": 80.2425},
            {"name": "MIOT International Hospital", "phone": "044-22490900", "lat": 13.0067, "lon": 80.1777},
        ],
        "👮 Police Stations": [
            {"name": "Anna Nagar Police Station", "phone": "044-26281100", "lat": 13.0850, "lon": 80.2101},
            {"name": "Kilpauk Police Station", "phone": "044-26421200", "lat": 13.0878, "lon": 80.2350},
            {"name": "Egmore Police Station", "phone": "044-28190100", "lat": 13.0732, "lon": 80.2609},
            {"name": "T.Nagar Police Station", "phone": "044-24342200", "lat": 13.0418, "lon": 80.2341},
        ],
        "🚑 Ambulance Services": [
            {"name": "108 Emergency Ambulance", "phone": "108", "lat": 13.0827, "lon": 80.2707},
            {"name": "GVK EMRI Ambulance", "phone": "1800-108-1008", "lat": 13.0569, "lon": 80.2425},
        ],
        "🔧 Vehicle Rescue": [
            {"name": "Chennai Highway Patrol", "phone": "044-28447750", "lat": 13.0827, "lon": 80.2707},
            {"name": "NHAI Road Assistance", "phone": "1033", "lat": 13.0827, "lon": 80.2707},
        ]
    },
    "villupuram": {
        "🏥 Hospitals": [
            {"name": "Villupuram Government Hospital", "phone": "04146-220222", "lat": 11.9401, "lon": 79.4861},
            {"name": "Villupuram District Hospital", "phone": "04146-222333", "lat": 11.9380, "lon": 79.4920},
            {"name": "Sri Venkateshwara Hospital", "phone": "04146-225000", "lat": 11.9350, "lon": 79.4880},
        ],
        "👮 Police Stations": [
            {"name": "Villupuram Town Police Station", "phone": "04146-222100", "lat": 11.9401, "lon": 79.4861},
            {"name": "Villupuram District Police", "phone": "04146-222200", "lat": 11.9420, "lon": 79.4900},
        ],
        "🚑 Ambulance Services": [
            {"name": "108 Emergency Ambulance", "phone": "108", "lat": 11.9401, "lon": 79.4861},
            {"name": "104 Health Helpline", "phone": "104", "lat": 11.9401, "lon": 79.4861},
        ],
        "🔧 Vehicle Rescue": [
            {"name": "Villupuram Highway Patrol", "phone": "04146-220300", "lat": 11.9401, "lon": 79.4861},
            {"name": "NHAI Road Assistance", "phone": "1033", "lat": 11.9350, "lon": 79.4800},
        ]
    },
    "coimbatore": {
        "🏥 Hospitals": [
            {"name": "Coimbatore Medical College Hospital", "phone": "0422-2301945", "lat": 11.0168, "lon": 76.9558},
            {"name": "PSG Hospitals", "phone": "0422-4345678", "lat": 11.0230, "lon": 76.9340},
            {"name": "KG Hospital", "phone": "0422-2212222", "lat": 11.0050, "lon": 76.9612},
        ],
        "👮 Police Stations": [
            {"name": "Coimbatore Central Police", "phone": "0422-2301100", "lat": 11.0168, "lon": 76.9558},
            {"name": "RS Puram Police Station", "phone": "0422-2541100", "lat": 11.0050, "lon": 76.9500},
        ],
        "🚑 Ambulance Services": [
            {"name": "108 Emergency Ambulance", "phone": "108", "lat": 11.0168, "lon": 76.9558},
            {"name": "104 Health Helpline", "phone": "104", "lat": 11.0168, "lon": 76.9558},
        ],
        "🔧 Vehicle Rescue": [
            {"name": "Coimbatore Highway Patrol", "phone": "0422-2301200", "lat": 11.0168, "lon": 76.9558},
            {"name": "NHAI Road Assistance", "phone": "1033", "lat": 11.0100, "lon": 76.9600},
        ]
    },
    "madurai": {
        "🏥 Hospitals": [
            {"name": "Madurai Government Rajaji Hospital", "phone": "0452-2532535", "lat": 9.9252, "lon": 78.1198},
            {"name": "Meenakshi Mission Hospital", "phone": "0452-2588741", "lat": 9.9312, "lon": 78.1120},
            {"name": "Apollo Specialty Hospital", "phone": "0452-2540770", "lat": 9.9180, "lon": 78.1250},
        ],
        "👮 Police Stations": [
            {"name": "Madurai Central Police Station", "phone": "0452-2531100", "lat": 9.9252, "lon": 78.1198},
            {"name": "Tallakulam Police Station", "phone": "0452-2531200", "lat": 9.9300, "lon": 78.1150},
        ],
        "🚑 Ambulance Services": [
            {"name": "108 Emergency Ambulance", "phone": "108", "lat": 9.9252, "lon": 78.1198},
            {"name": "104 Health Helpline", "phone": "104", "lat": 9.9252, "lon": 78.1198},
        ],
        "🔧 Vehicle Rescue": [
            {"name": "Madurai Highway Patrol", "phone": "0452-2531300", "lat": 9.9252, "lon": 78.1198},
            {"name": "NHAI Road Assistance", "phone": "1033", "lat": 9.9200, "lon": 78.1100},
        ]
    },
    "salem": {
        "🏥 Hospitals": [
            {"name": "Salem Government Hospital", "phone": "0427-2411520", "lat": 11.6643, "lon": 78.1460},
            {"name": "SKS Hospital Salem", "phone": "0427-2444555", "lat": 11.6700, "lon": 78.1500},
        ],
        "👮 Police Stations": [
            {"name": "Salem Town Police Station", "phone": "0427-2411100", "lat": 11.6643, "lon": 78.1460},
        ],
        "🚑 Ambulance Services": [
            {"name": "108 Emergency Ambulance", "phone": "108", "lat": 11.6643, "lon": 78.1460},
            {"name": "104 Health Helpline", "phone": "104", "lat": 11.6643, "lon": 78.1460},
        ],
        "🔧 Vehicle Rescue": [
            {"name": "Salem Highway Patrol", "phone": "0427-2411200", "lat": 11.6643, "lon": 78.1460},
            {"name": "NHAI Road Assistance", "phone": "1033", "lat": 11.6600, "lon": 78.1400},
        ]
    }
}

location_input = st.text_input("📍 Enter your location (City, Area):",
                                placeholder="Ex: Chennai, Villupuram, Coimbatore, Madurai, Salem")

if location_input:
    geolocator = Nominatim(user_agent="nammasafety_app")
    location = geolocator.geocode(location_input)

    if location:
        lat = location.latitude
        lon = location.longitude
        st.success(f"📍 Location found: {location.address}")

        # City detect pannuvoam
        input_lower = location_input.lower()
        matched_city = None
        for city in city_data.keys():
            if city in input_lower or city in location.address.lower():
                matched_city = city
                break

        m = folium.Map(location=[lat, lon], zoom_start=13)
        folium.Marker(
            [lat, lon],
            popup="📍 Your Location",
            icon=folium.Icon(color="red", icon="info-sign")
        ).add_to(m)

        if matched_city:
            st.info(f"📌 Showing emergency services for: {matched_city.title()}")
            colors = {"🏥 Hospitals": "blue", "👮 Police Stations": "darkblue",
                      "🚑 Ambulance Services": "green", "🔧 Vehicle Rescue": "orange"}

            for category, places in city_data[matched_city].items():
                st.subheader(category)
                for place in places:
                    col1, col2 = st.columns([3, 1])
                    with col1:
                        st.write(f"• **{place['name']}**")
                    with col2:
                        st.write(f"📞 {place['phone']}")
                    folium.Marker(
                        [place["lat"], place["lon"]],
                        popup=f"{place['name']}\n📞 {place['phone']}",
                        icon=folium.Icon(color=colors[category])
                    ).add_to(m)
        else:
            st.warning("⚠️ City data not available yet — showing map location only!")
            st.info("✅ Available cities: Chennai, Villupuram, Coimbatore, Madurai, Salem")

        st.subheader("🗺️ Emergency Services Map:")
        st_folium(m, width=700, height=450)

    else:
        st.error("❌ Location not found! Try: Chennai, Villupuram, Coimbatore")

st.markdown("---")
st.markdown("### 🆘 Emergency Numbers")
col1, col2, col3 = st.columns(3)
with col1:
    st.error("🚨 Police: 100")
with col2:
    st.error("🚑 Ambulance: 108")
with col3:
    st.error("🔥 Fire: 101")
st.caption("NammaSafety | IIT Madras Road Safety Hackathon 2026")