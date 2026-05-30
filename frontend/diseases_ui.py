import streamlit as st
import numpy as np
from PIL import Image

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="RythuMitra AI - Crop Disease Detection",
    layout="wide",
    page_icon="🩺"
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
        margin-top: 10px;
    }

    .result {
        font-size: 20px;
        font-weight: bold;
        color: #1b4332;
    }

    .danger {
        color: #b00020;
        font-weight: bold;
    }

    .safe {
        color: #2d6a4f;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------
# HEADER
# ----------------------------
st.markdown("<div class='title'>🩺 Crop Disease Detection</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Upload crop images for instant AI-based diagnosis (mock model)</div>", unsafe_allow_html=True)

# ----------------------------
# MOCK MODEL FUNCTION 🤖
# ----------------------------
def predict_disease(image):
    # Dummy logic (replace with ML model later)
    diseases = [
        {
            "name": "Leaf Blight",
            "confidence": 87,
            "status": "⚠️ Diseased",
            "tips": "Use copper-based fungicide and remove infected leaves."
        },
        {
            "name": "Healthy Crop",
            "confidence": 93,
            "status": "✅ Healthy",
            "tips": "No action needed. Maintain regular irrigation."
        },
        {
            "name": "Rust Disease",
            "confidence": 81,
            "status": "⚠️ Diseased",
            "tips": "Apply neem oil spray and ensure proper spacing."
        }
    ]

    # pseudo-random selection
    idx = np.random.randint(0, len(diseases))
    return diseases[idx]

# ----------------------------
# UPLOAD IMAGE 📤
# ----------------------------
uploaded_file = st.file_uploader("🌿 Upload Crop Leaf Image", type=["jpg", "png", "jpeg"])

if uploaded_file:
    image = Image.open(uploaded_file)

    col1, col2 = st.columns(2)

    with col1:
        st.image(image, caption="Uploaded Crop Image", use_container_width=True)

    with col2:
        st.write("---")
        st.subheader("🔍 Analysis Result")

        result = predict_disease(image)

        st.markdown(f"""
        <div class='card'>
            <p class='result'>🧠 Disease: {result['name']}</p>
            <p>📊 Confidence: {result['confidence']}%</p>
            <p class='{"danger" if "Diseased" in result['status'] else "safe"}'>
                {result['status']}
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.write("### 🌱 Prevention Tips")
        st.info(result["tips"])

else:
    st.warning("📤 Please upload a crop image to analyze disease.")