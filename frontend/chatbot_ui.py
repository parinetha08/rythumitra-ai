import html

import streamlit as st

from ai.chatbot import FarmerChatbot


WELCOME_MESSAGE = (
    "Hello farmer! Share your crop, district, crop stage, and the problem you are seeing. "
    "I will give practical guidance in English."
)
OLD_FALLBACK_MARKERS = (
    "advanced AI service is not reachable",
    "serviciul AI avansat nu este accesibil",
    "avoid spraying blindly",
)
QUICK_PROMPTS = [
    "I grow cotton in Warangal and see white insects on leaves. What should I do?",
    "Suggest crops for black soil in Karimnagar for Kharif season.",
    "Give rice fertilizer guidance for Telangana farmers.",
    "Show today's market prices.",
]


def _reset_chat():
    st.session_state.messages = [{"role": "bot", "text": WELCOME_MESSAGE}]
    st.session_state.farmer_bot = FarmerChatbot()


def _get_bot():
    if st.session_state.get("farmer_bot") is None:
        st.session_state.farmer_bot = FarmerChatbot()
    return st.session_state.farmer_bot


def _submit_message(message):
    clean_message = message.strip()
    if not clean_message:
        return

    st.session_state.messages.append({"role": "user", "text": clean_message})
    try:
        answer = _get_bot().ask(clean_message)
    except Exception as e:
        answer = f"AI chatbot could not answer right now. Please check Groq settings. Details: {e}"
    st.session_state.messages.append({"role": "bot", "text": answer})


def _inject_css():
    st.markdown(
        """
        <style>
            .stApp {
                background:
                    linear-gradient(180deg, rgba(255, 252, 240, 0.96), rgba(233, 248, 236, 0.98));
            }

            .chat-shell {
                max-width: 1120px;
                margin: 0 auto;
            }

            .farmer-hero {
                display: grid;
                grid-template-columns: minmax(0, 1.4fr) minmax(260px, 0.6fr);
                gap: 18px;
                align-items: stretch;
                margin-bottom: 18px;
            }

            .hero-main, .field-card, .message-card {
                border-radius: 8px;
                border: 1px solid rgba(47, 125, 77, 0.18);
                box-shadow: 0 14px 30px rgba(31, 91, 62, 0.12);
            }

            .hero-main {
                padding: 26px;
                background:
                    linear-gradient(135deg, rgba(18, 53, 38, 0.92), rgba(47, 125, 77, 0.86)),
                    linear-gradient(135deg, #123526, #2f7d4d);
                color: #f8fff6;
            }

            .eyebrow {
                font-size: 13px;
                font-weight: 900;
                letter-spacing: 0;
                color: #f9d36b;
                margin-bottom: 8px;
            }

            .hero-title {
                margin: 0;
                font-size: 38px;
                line-height: 1.08;
                font-weight: 950;
                letter-spacing: 0;
            }

            .hero-copy {
                margin-top: 12px;
                max-width: 720px;
                color: #e7f6e7;
                font-size: 16px;
                line-height: 1.55;
            }

            .field-card {
                padding: 20px;
                background: #fffdf4;
            }

            .field-label {
                color: #6d7f72;
                font-size: 13px;
                font-weight: 850;
            }

            .field-value {
                color: #173d2b;
                font-size: 22px;
                font-weight: 950;
                margin: 2px 0 14px;
            }

            .quick-row {
                margin: 8px 0 18px;
            }

            div[data-testid="stButton"] > button {
                border-radius: 8px;
                border: 1px solid rgba(47, 125, 77, 0.24);
                background: #ffffff;
                color: #173d2b;
                font-weight: 800;
                min-height: 46px;
                white-space: normal;
            }

            div[data-testid="stButton"] > button:hover {
                border-color: #d98b12;
                color: #173d2b;
                background: #fff6dc;
            }

            .message-card {
                min-height: 390px;
                max-height: 560px;
                overflow-y: auto;
                padding: 18px;
                background: rgba(255, 255, 255, 0.9);
            }

            .msg-row {
                display: flex;
                margin: 10px 0;
            }

            .msg-row.user {
                justify-content: flex-end;
            }

            .msg-bubble {
                max-width: min(760px, 92%);
                padding: 13px 15px;
                border-radius: 8px;
                line-height: 1.55;
                white-space: pre-wrap;
                color: #203a2d;
                border: 1px solid #dce8d7;
            }

            .msg-row.bot .msg-bubble {
                background: #ffffff;
            }

            .msg-row.user .msg-bubble {
                background: #dff3df;
                border-color: #badfbd;
            }

            .msg-name {
                font-size: 12px;
                font-weight: 950;
                color: #2f7d4d;
                margin-bottom: 5px;
            }

            .input-panel {
                margin-top: 14px;
                padding: 14px;
                border-radius: 8px;
                border: 1px solid rgba(47, 125, 77, 0.16);
                background: rgba(255, 255, 255, 0.9);
            }

            @media (max-width: 900px) {
                .farmer-hero {
                    grid-template-columns: 1fr;
                }

                .hero-title {
                    font-size: 30px;
                }
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def _render_messages():
    st.markdown('<div class="message-card">', unsafe_allow_html=True)
    for message in st.session_state.messages:
        role = message.get("role", "bot")
        name = "You" if role == "user" else "RythuMitra AI"
        text = html.escape(message.get("text", ""))
        st.markdown(
            f"""
            <div class="msg-row {role}">
                <div class="msg-bubble">
                    <div class="msg-name">{name}</div>
                    {text}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)


def show_chatbot_ui():
    _inject_css()

    if "messages" not in st.session_state:
        st.session_state.messages = [{"role": "bot", "text": WELCOME_MESSAGE}]

    if any(
        marker in message.get("text", "")
        for message in st.session_state.messages
        for marker in OLD_FALLBACK_MARKERS
    ):
        st.session_state.messages = [{"role": "bot", "text": WELCOME_MESSAGE}]

    st.markdown('<div class="chat-shell">', unsafe_allow_html=True)
    st.markdown(
        """
        <section class="farmer-hero">
            <div class="hero-main">
                <div class="eyebrow">Farmer Assistance Desk</div>
                <h1 class="hero-title">RythuMitra AI Chatbot</h1>
                <div class="hero-copy">
                    Ask about crop diseases, soil and fertilizer, irrigation, weather precautions,
                    crop selection, schemes, and market prices. Answers stay simple, local, and in English.
                </div>
            </div>
            <div class="field-card">
                <div class="field-label">Active region</div>
                <div class="field-value">Telangana</div>
                <div class="field-label">Best question format</div>
                <div class="field-value">Crop + District + Issue</div>
                <div class="field-label">AI mode</div>
                <div class="field-value">Groq enabled</div>
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )

    quick_cols = st.columns(4)
    for index, prompt in enumerate(QUICK_PROMPTS):
        with quick_cols[index]:
            if st.button(prompt, key=f"quick_prompt_{index}", use_container_width=True):
                _submit_message(prompt)
                st.rerun()

    top_left, top_right = st.columns([1, 1])
    with top_left:
        if st.button("Clear chat", use_container_width=True):
            _reset_chat()
            st.rerun()
    with top_right:
        if st.button("Reconnect AI", use_container_width=True):
            st.session_state.farmer_bot = FarmerChatbot()
            st.rerun()

    _render_messages()

    st.markdown('<div class="input-panel">', unsafe_allow_html=True)
    with st.form("chat_form", clear_on_submit=True):
        user_input = st.text_area(
            "Type your message here...",
            placeholder="Example: I grow tomato in Nizamabad and leaves are curling. What should I do?",
            height=92,
        )
        submitted = st.form_submit_button("Send", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    if submitted:
        _submit_message(user_input)
        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)


if __name__ == "__main__":
    st.set_page_config(page_title="RythuMitra AI - Chatbot", layout="wide", page_icon="R")
    show_chatbot_ui()
