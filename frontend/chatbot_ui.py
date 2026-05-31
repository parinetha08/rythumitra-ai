import streamlit as st


def get_bot_response(user_input):
    user_input = user_input.lower()

    if "weather" in user_input:
        return "Today looks favorable for farming. Light irrigation is recommended."
    if "crop" in user_input:
        return "Based on your region, rice, maize and cotton are good options."
    if "price" in user_input:
        return "Tomato prices are currently rising in your district market."
    if "pest" in user_input or "disease" in user_input:
        return "Spray neem oil solution and monitor leaf spots carefully."

    return "I can help with crops, weather, prices and farming advice."


def show_chatbot_ui():
    st.markdown(
        """
        <style>
            .chat-container { max-width: 800px; margin: auto; padding-bottom: 100px; }
            .user-bubble {
                background-color: #d1f7d6; padding: 10px 15px; border-radius: 12px;
                margin: 10px 0; text-align: right; color: #1b4332;
            }
            .bot-bubble {
                background-color: #ffffff; padding: 10px 15px; border-radius: 12px;
                margin: 10px 0; border: 1px solid #dce5dc; color: #2d6a4f;
            }
            .title { text-align: center; font-size: 32px; font-weight: bold; color: #2d6a4f; }
            .subtitle { text-align: center; color: #40916c; margin-bottom: 20px; }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<div class='title'>RythuMitra AI Chatbot</div>", unsafe_allow_html=True)
    st.markdown(
        "<div class='subtitle'>Ask anything about crops, weather and farming assistance</div>",
        unsafe_allow_html=True,
    )

    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "bot", "text": "Hello farmer! How can I help you with your crops today?"}
        ]

    st.markdown("<div class='chat-container'>", unsafe_allow_html=True)
    for message in st.session_state.messages:
        if message["role"] == "user":
            st.markdown(f"<div class='user-bubble'>{message['text']}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='bot-bubble'>{message['text']}</div>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    user_input = st.text_input("Type your message here...")

    if st.button("Send") and user_input:
        st.session_state.messages.append({"role": "user", "text": user_input})
        st.session_state.messages.append({"role": "bot", "text": get_bot_response(user_input)})
        st.rerun()


if __name__ == "__main__":
    st.set_page_config(page_title="RythuMitra AI - Chatbot", layout="wide", page_icon="🌾")
    show_chatbot_ui()
