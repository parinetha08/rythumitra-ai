import streamlit as st
import pandas as pd

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="RythuMitra AI - Schemes",
    layout="wide",
    page_icon="🏛️"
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
        padding: 18px;
        border-radius: 15px;
        box-shadow: 0px 2px 10px rgba(0,0,0,0.08);
        margin-bottom: 15px;
    }

    .scheme-title {
        font-size: 18px;
        font-weight: bold;
        color: #1b4332;
    }

    .tag {
        display: inline-block;
        background: #d1f7d6;
        padding: 3px 8px;
        border-radius: 8px;
        font-size: 12px;
        margin-right: 5px;
        color: #2d6a4f;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------
# HEADER
# ----------------------------
st.markdown("<div class='title'>🏛️ Government Schemes</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Find eligible farmer welfare schemes (mock data)</div>", unsafe_allow_html=True)

# ----------------------------
# SEARCH + FILTERS 🔍
# ----------------------------
search = st.text_input("🔍 Search Schemes (e.g., loan, subsidy, insurance)")

col1, col2 = st.columns(2)

with col1:
    category = st.selectbox("📂 Category", ["All", "Loan", "Subsidy", "Insurance", "Equipment"])

with col2:
    state = st.selectbox("📍 State", ["Andhra Pradesh", "Telangana", "Karnataka"])

# ----------------------------
# MOCK SCHEMES DATA 📦
# ----------------------------
schemes = [
    {
        "name": "PM-Kisan Samman Nidhi",
        "category": "Subsidy",
        "benefit": "₹6000/year income support",
        "eligibility": "Small & marginal farmers"
    },
    {
        "name": "Crop Insurance Scheme",
        "category": "Insurance",
        "benefit": "Crop loss coverage up to 90%",
        "eligibility": "All registered farmers"
    },
    {
        "name": "Kisan Credit Card (KCC)",
        "category": "Loan",
        "benefit": "Low-interest crop loans",
        "eligibility": "Land-owning farmers"
    },
    {
        "name": "Subsidy on Fertilizers",
        "category": "Subsidy",
        "benefit": "Up to 50% fertilizer subsidy",
        "eligibility": "All farmers"
    },
    {
        "name": "Farm Mechanization Scheme",
        "category": "Equipment",
        "benefit": "Subsidy on tractors & tools",
        "eligibility": "Farmer groups & individuals"
    }
]

df = pd.DataFrame(schemes)

# ----------------------------
# FILTER LOGIC ⚙️
# ----------------------------
filtered_df = df.copy()

if category != "All":
    filtered_df = filtered_df[filtered_df["category"] == category]

if search:
    filtered_df = filtered_df[filtered_df["name"].str.lower().str.contains(search.lower())]

# ----------------------------
# DISPLAY SCHEMES 🏛️
# ----------------------------
st.write("---")
st.subheader("📜 Available Schemes")

if len(filtered_df) == 0:
    st.warning("No schemes found matching your criteria.")
else:
    for _, row in filtered_df.iterrows():
        st.markdown(f"""
        <div class='card'>
            <div class='scheme-title'>🏛️ {row['name']}</div>
            <p><span class='tag'>📂 {row['category']}</span></p>
            <p>💰 <b>Benefit:</b> {row['benefit']}</p>
            <p>🎯 <b>Eligibility:</b> {row['eligibility']}</p>
        </div>
        """, unsafe_allow_html=True)

# ----------------------------
# ELIGIBILITY CHECKER 🧠
# ----------------------------
st.write("---")
st.subheader("🧠 Eligibility Checker")

land = st.number_input("🌾 Land Size (acres)", min_value=0.0, value=2.0)
income = st.number_input("💰 Annual Income (₹)", min_value=0, value=50000)
farmer_type = st.selectbox("👨‍🌾 Farmer Type", ["Small Farmer", "Large Farmer", "Tenant Farmer"])

if st.button("Check Eligibility 🚀"):
    eligible = []

    if land <= 2:
        eligible.append("PM-Kisan Samman Nidhi")
    if income < 100000:
        eligible.append("Crop Insurance Scheme")
    if farmer_type == "Small Farmer":
        eligible.append("Kisan Credit Card (KCC)")

    if eligible:
        st.success("🎉 You are eligible for:")
        for e in eligible:
            st.markdown(f"- {e}")
    else:
        st.info("No specific schemes matched your profile.")