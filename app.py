"""
app.py — Main Streamlit Application for the TalentScout Hiring Assistant.

Entry point for the UI. Handles session state, sidebar rendering,
and the main chat interface. 
Run with: streamlit run app.py
"""

import streamlit as st

from config import Config
from chatbot import HiringAssistant
from utils import (
    export_candidate_data,
    format_candidate_summary,
    get_sentiment_emoji,
    calculate_screening_progress,
)
from styles import (
    get_custom_css,
    get_hero_header,
    get_status_badge,
    get_sentiment_badge,
    get_info_card,
    get_privacy_notice,
    get_progress_tracker,
    get_language_badge,
)


def init_session_state() -> None:
    """Initialise default session state variables."""
    defaults = {
        "messages": [],
        "chatbot": None,
        "conversation_active": False,
        "conversation_started": False,
        "current_sentiment": "neutral",
        "sentiment_confidence": 50,
        "message_count": 0,
        "api_key_set": False,
        "selected_language": Config.DEFAULT_LANGUAGE,
        "detected_language": "en",
        "error_message": "",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def render_sidebar() -> None:
    """Render the application sidebar."""
    with st.sidebar:
        st.markdown("## ⚙️ Settings")

        api_key = st.text_input(
            "Google API Key",
            type="password",
            placeholder="Enter your Gemini API key…",
            help="Get a free key at https://aistudio.google.com/apikey",
            value=Config.GOOGLE_API_KEY,
        )

        if api_key:
            st.session_state.api_key_set = True
            Config.GOOGLE_API_KEY = api_key
        else:
            st.session_state.api_key_set = False

        language_options = list(Config.SUPPORTED_LANGUAGES.keys())
        current_idx = language_options.index(st.session_state.selected_language) \
            if st.session_state.selected_language in language_options else 0

        selected = st.selectbox(
            "🌐 Language",
            options=language_options,
            format_func=lambda x: Config.SUPPORTED_LANGUAGES[x],
            index=current_idx,
            disabled=st.session_state.conversation_started,
        )
        st.session_state.selected_language = selected

        st.markdown("---")
        st.markdown("### 📊 Status")

        is_active = st.session_state.conversation_active
        st.markdown(get_status_badge(is_active), unsafe_allow_html=True)

        if st.session_state.conversation_started:
            sentiment = st.session_state.current_sentiment
            confidence = st.session_state.sentiment_confidence
            emoji = get_sentiment_emoji(sentiment)
            st.markdown(
                get_sentiment_badge(sentiment, emoji, confidence),
                unsafe_allow_html=True,
            )

        if st.session_state.conversation_started:
            det_lang = st.session_state.detected_language
            lang_display = Config.SUPPORTED_LANGUAGES.get(
                det_lang, det_lang.upper()
            )
            st.markdown(
                get_language_badge(det_lang, lang_display),
                unsafe_allow_html=True,
            )

        st.markdown(
            get_info_card("Messages", str(st.session_state.message_count)),
            unsafe_allow_html=True,
        )

        if st.session_state.conversation_started and st.session_state.chatbot:
            phase = st.session_state.chatbot.phase
            progress = calculate_screening_progress(
                phase, Config.SCREENING_PHASES
            )
            st.markdown(
                get_progress_tracker(phase, progress, Config.PHASE_LABELS),
                unsafe_allow_html=True,
            )

        st.markdown("---")

        if st.session_state.conversation_started:
            st.markdown("### 📋 Candidate Info")
            if st.session_state.chatbot:
                candidate = st.session_state.chatbot.candidate_info
                if candidate:
                    exp_level = st.session_state.chatbot.get_experience_level()
                    st.markdown(
                        get_info_card("Experience Level", exp_level.title()),
                        unsafe_allow_html=True,
                    )
                    st.markdown(format_candidate_summary(candidate))
                else:
                    st.caption("Information will appear here as provided.")

        st.markdown("---")

        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔄 New Chat", use_container_width=True):
                _reset_conversation()
                st.rerun()

        with col2:
            if st.session_state.messages:
                chatbot = st.session_state.chatbot
                export_json = export_candidate_data(
                    candidate_info=chatbot.candidate_info if chatbot else {},
                    conversation_history=st.session_state.messages,
                    sentiment_history=chatbot.sentiment_history if chatbot else [],
                    language=st.session_state.detected_language,
                )
                st.download_button(
                    label="📥 Export",
                    data=export_json,
                    file_name="candidate_screening.json",
                    mime="application/json",
                    use_container_width=True,
                )

        st.markdown("---")
        st.markdown(get_privacy_notice(), unsafe_allow_html=True)


def _reset_conversation() -> None:
    """Clear session state to start a fresh conversation."""
    st.session_state.messages = []
    st.session_state.chatbot = None
    st.session_state.conversation_active = False
    st.session_state.conversation_started = False
    st.session_state.current_sentiment = "neutral"
    st.session_state.sentiment_confidence = 50
    st.session_state.message_count = 0
    st.session_state.detected_language = "en"
    st.session_state.error_message = ""


def render_chat() -> None:
    """Render the main chat interface."""
    st.markdown(get_hero_header(), unsafe_allow_html=True)

    if not st.session_state.api_key_set:
        st.info(
            "👋 Welcome! Please enter your **Google Gemini API key** "
            "in the sidebar to begin.", icon="🔑"
        )
        return

    if not st.session_state.conversation_started:
        st.markdown(
            f"<div style='text-align:center; padding:2rem 0;'>"
            f"<p style='color:{Config.COLOR_TEXT_SECONDARY}; font-size:1.1rem;'>"
            f"Ready to begin your screening? Choose your language in "
            f"the sidebar, then click Start!</p></div>",
            unsafe_allow_html=True,
        )

        if st.session_state.error_message:
            st.error(st.session_state.error_message)

        if st.button("🚀 Start Screening", use_container_width=True):
            st.session_state.error_message = ""
            if _start_conversation():
                st.rerun()
        return

    for msg in st.session_state.messages:
        role = msg["role"]
        avatar = "🤖" if role == "assistant" else "👤"
        with st.chat_message(role, avatar=avatar):
            st.markdown(msg["content"])

    if st.session_state.conversation_active:
        if prompt := st.chat_input("Type your response here…"):
            _handle_user_input(prompt)
    else:
        st.chat_input(
            "Conversation ended. Click 'New Chat' to restart.",
            disabled=True,
        )


def _start_conversation() -> bool:
    """Initialise chatbot and generate opening greeting."""
    try:
        chatbot = HiringAssistant(
            api_key=Config.GOOGLE_API_KEY,
            language=st.session_state.selected_language,
        )
        greeting = chatbot.get_greeting()

        st.session_state.chatbot = chatbot
        st.session_state.messages = [{"role": "assistant", "content": greeting}]
        st.session_state.conversation_active = True
        st.session_state.conversation_started = True
        st.session_state.message_count = 1
        return True

    except Exception as e:
        st.session_state.error_message = f"API Error: {e}"
        return False


def _handle_user_input(user_message: str) -> None:
    """Process user message and generate assistant reply."""
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_message)
    st.session_state.messages.append({"role": "user", "content": user_message})
    st.session_state.message_count += 1

    chatbot = st.session_state.chatbot
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Thinking…"):
            result = chatbot.process_message(user_message)
        st.markdown(result["response"])

    st.session_state.messages.append({"role": "assistant", "content": result["response"]})
    st.session_state.message_count += 1
    st.session_state.current_sentiment = result["sentiment"]
    st.session_state.sentiment_confidence = result["confidence"]
    st.session_state.detected_language = result["language"]

    if result["is_exit"]:
        st.session_state.conversation_active = False

    st.rerun()


if __name__ == "__main__":
    st.set_page_config(
        page_title=Config.APP_TITLE,
        page_icon=Config.APP_ICON,
        layout="centered",
        initial_sidebar_state="expanded",
    )
    st.markdown(get_custom_css(), unsafe_allow_html=True)
    init_session_state()
    render_sidebar()
    render_chat()
