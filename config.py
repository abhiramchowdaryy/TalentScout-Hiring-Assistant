"""
config.py — Central configuration for the TalentScout Hiring Assistant.

Single source of truth for every setting. Other modules import ``Config``
and reference its attributes — they never hard-code values themselves.
"""

import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    """Application-wide settings grouped by purpose."""

    # ── API ───────────────────────────────────────────────────────────
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")
    MODEL_NAME: str = os.getenv("MODEL_NAME", "gemini-2.5-flash")

    # ── Branding ──────────────────────────────────────────────────────
    APP_TITLE: str = "TalentScout Hiring Assistant"
    APP_ICON: str = "🤖"
    COMPANY_NAME: str = "TalentScout"
    BOT_NAME: str = "TalentBot"
    COMPANY_TAGLINE: str = "Intelligent Recruitment, Powered by AI"
    FOLLOW_UP_DAYS: str = "3-5 business days"

    FAREWELL_FALLBACK: str = (
        "Thank you so much for your time today! Your responses "
        "have been recorded and our {company} team will review "
        "them carefully. We'll be in touch within {days}. "
        "Wishing you all the best!"
    )

    # ── Typography ────────────────────────────────────────────────────
    FONT_FAMILY: str = "Inter"
    FONT_URL: str = (
        "https://fonts.googleapis.com/css2?"
        "family=Inter:wght@300;400;500;600;700&display=swap"
    )

    # ── Colour Palette ────────────────────────────────────────────────
    COLOR_PRIMARY: str = "#6C63FF"
    COLOR_PRIMARY_HOVER: str = "#5A52E0"
    COLOR_SECONDARY: str = "#00D4AA"
    COLOR_ACCENT: str = "#FF6B9D"
    COLOR_WARNING: str = "#FFC107"
    COLOR_BG_DARK: str = "#0F0F1A"
    COLOR_BG_CARD: str = "#1A1A2E"
    COLOR_BG_CARD_HOVER: str = "#1E1E35"
    COLOR_TEXT_PRIMARY: str = "#EAEAEA"
    COLOR_TEXT_SECONDARY: str = "#9B9BB4"
    COLOR_TEXT_MUTED: str = "#6B6B80"
    COLOR_HERO_MID: str = "#16213E"
    COLOR_HERO_END: str = "#0F3460"
    COLOR_SIDEBAR_END: str = "#12122A"
    COLOR_DOWNLOAD_BTN: str = "#00D4AA"
    COLOR_DOWNLOAD_BTN_END: str = "#00B894"

    SENTIMENT_COLORS: dict[str, str] = {
        "positive": "#00D4AA",
        "neutral": "#9B9BB4",
        "negative": "#FF6B9D",
        "anxious": "#FFC107",
    }

    # ── Privacy ───────────────────────────────────────────────────────
    PRIVACY_NOTICE: str = (
        "Your data is handled securely in compliance with GDPR standards. "
        "All information collected during this screening is encrypted and "
        "will only be used for recruitment purposes by the {company} team."
    )

    # ── Language ──────────────────────────────────────────────────────
    LANGUAGE_NAMES: dict[str, str] = {
        "en": "English", "es": "Spanish", "fr": "French",
        "de": "German", "hi": "Hindi", "zh": "Chinese",
        "ja": "Japanese", "ar": "Arabic", "pt": "Portuguese",
        "ko": "Korean",
    }

    SUPPORTED_LANGUAGES: dict[str, str] = {
        "auto": "🌐 Auto-detect",
        "en": "🇬🇧 English",
        "es": "🇪🇸 Español",
        "fr": "🇫🇷 Français",
        "de": "🇩🇪 Deutsch",
        "hi": "🇮🇳 हिन्दी",
        "zh": "🇨🇳 中文",
        "ja": "🇯🇵 日本語",
        "ar": "🇸🇦 العربية",
        "pt": "🇧🇷 Português",
        "ko": "🇰🇷 한국어",
    }

    DEFAULT_LANGUAGE: str = "auto"

    # ── Conversation ──────────────────────────────────────────────────
    MAX_CONVERSATION_TURNS: int = 50
    QUESTIONS_PER_TECH: int = 3

    EXIT_KEYWORDS: list[str] = [
        "bye", "goodbye", "exit", "quit", "end", "stop",
        "thank you", "thanks", "that's all", "done",
        "no more", "finish", "terminate", "end conversation",
    ]

    ANONYMIZE_ON_EXPORT: bool = True

    REQUIRED_FIELDS: list[str] = [
        "full_name", "email", "phone", "years_of_experience",
        "desired_positions", "current_location", "tech_stack",
    ]

    SENTIMENT_LABELS: list[str] = [
        "positive", "neutral", "negative", "anxious",
    ]

    # ── Screening Phases ──────────────────────────────────────────────
    SCREENING_PHASES: list[str] = [
        "greeting", "info_gathering", "tech_questions", "conclusion",
    ]

    PHASE_LABELS: dict[str, str] = {
        "greeting": "👋 Greeting",
        "info_gathering": "📝 Info Gathering",
        "tech_questions": "🧠 Tech Questions",
        "conclusion": "✅ Conclusion",
    }

    # ── Helpers ───────────────────────────────────────────────────────
    @classmethod
    def validate(cls) -> tuple[bool, str]:
        """Check that the minimum configuration is present."""
        if not cls.GOOGLE_API_KEY:
            return False, "GOOGLE_API_KEY is not set."
        return True, "Configuration is valid."
