import streamlit as st

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="RythuMitra AI - Chatbot",
    layout="wide",
    page_icon="🌾"
)

# ----------------------------
# CUSTOM CSS (Green Theme)
# ----------------------------
st.markdown("""
<style>
    .main {
        background-color: #f4fbf6;
    }

    .chat-container {
        max-width: 800px;
        margin: auto;
        padding-bottom: 100px;
    }

    .user-bubble {
        background-color: #d1f7d6;
        padding: 10px 15px;
        border-radius: 15px;
        margin: 10px 0;
        text-align: right;
        color: #1b4332;
    }

    .bot-bubble {
        background-color: #ffffff;
        padding: 10px 15px;
        border-radius: 15px;
        margin: 10px 0;
        border: 1px solid #dce5dc;
        color: #2d6a4f;
    }

    .title {
        text-align: center;
        font-size: 32px;
        font-weight: bold;
        color: #2d6a4f;
    }

    .subtitle {
        text-align: center;
        color: #40916c;
        margin-bottom: 20px;
    }

    .stTextInput > div > div > input {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

# ----------------------------
# HEADER
# ----------------------------
st.markdown("<div class='title'>🌾 RythuMitra AI Chatbot</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Ask anything about crops, weather, and farming assistance</div>", unsafe_allow_html=True)

# ----------------------------
# SESSION STATE INIT
# ----------------------------
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "bot", "text": "Hello किसान 👋! How can I help you with your crops today?"}
    ]

# ----------------------------
# MOCK RESPONSE ENGINE
# ----------------------------
def get_bot_response(user_input):
    user_input = user_input.lower()

    if "weather" in user_input:
        return "🌦️ Today looks favorable for farming. Light irrigation recommended."
    elif "crop" in user_input:
        return "🌱 Based on your region, rice, maize, and cotton are good options."
    elif "price" in user_input:
        return "📊 Tomato prices are currently rising in your district market."
    elif "pest" in user_input or "disease" in user_input:
        return "🛑 Spray neem oil solution. Monitor leaf spots carefully."
    else:
        return "🤖 I can help with crops, weather, prices, and farming advice."

# ----------------------------
# CHAT DISPLAY
# ----------------------------
st.markdown("<div class='chat-container'>", unsafe_allow_html=True)

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"<div class='user-bubble'>🧑‍🌾 {msg['text']}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='bot-bubble'>🤖 {msg['text']}</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# ----------------------------
# INPUT BOX
# ----------------------------
user_input = st.text_input("Type your message here...")

if st.button("Send 🚀"):
    if user_input:
        st.session_state.messages.append({"role": "user", "text": user_input})
        response = get_bot_response(user_input)
        st.session_state.messages.append({"role": "bot", "text": response})
        st.rerun()