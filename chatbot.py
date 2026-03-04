"""
chatbot.py — Core Chatbot Engine for the TalentScout Hiring Assistant.

Manages the entire conversation lifecycle including greeting, message
processing, sentiment analysis, language detection, and exit handling.
"""

import json
import re

import google.genai as genai
from google.genai import types

from config import Config
from prompts import (
    SYSTEM_PROMPT,
    GREETING_PROMPT,
    SENTIMENT_ANALYSIS_PROMPT,
    INFO_EXTRACTION_PROMPT,
    LANGUAGE_DETECTION_PROMPT,
    MULTILINGUAL_INSTRUCTION,
    AUTO_LANGUAGE_INSTRUCTION,
)
from utils import check_exit_keywords, get_experience_level


class HiringAssistant:
    """
    Manages a single screening conversation.

    Attributes:
        client:               Google GenAI client.
        model_name:           Gemini model ID.
        conversation_history: List of {"role", "content"} dicts.
        candidate_info:       Extracted candidate data.
        phase:                Current screening phase.
        current_sentiment:    Latest sentiment label.
        sentiment_history:    List of sentiment readings.
        language:             Active language code.
        detected_language:    Detected candidate language.
    """

    def __init__(self, api_key: str | None = None, language: str = "auto"):
        self.api_key = api_key or Config.GOOGLE_API_KEY
        self.client = genai.Client(api_key=self.api_key)
        self.model_name = Config.MODEL_NAME

        self.conversation_history: list[dict[str, str]] = []
        self.candidate_info: dict[str, str] = {}
        self.phase: str = "greeting"

        self.current_sentiment: str = "neutral"
        self.sentiment_confidence: int = 50
        self.sentiment_history: list[dict] = []

        self.language = language
        self.detected_language: str = "en"

        self.system_instruction = self._build_system_instruction()

    def _build_system_instruction(self) -> str:
        """Compose the full system prompt with language instructions."""
        base = SYSTEM_PROMPT

        if self.language == "auto":
            return base + AUTO_LANGUAGE_INSTRUCTION

        lang_name = Config.LANGUAGE_NAMES.get(self.language, "English")
        return base + MULTILINGUAL_INSTRUCTION.format(language=lang_name)

    def _generate_response(self, message: str) -> str:
        """Send conversation history and message to the LLM."""
        history = [
            {
                "role": "model" if m["role"] == "assistant" else "user",
                "parts": [{"text": m["content"]}],
            }
            for m in self.conversation_history
        ]
        history.append({"role": "user", "parts": [{"text": message}]})

        response = self.client.models.generate_content(
            model=self.model_name,
            contents=history,
            config=types.GenerateContentConfig(
                system_instruction=self.system_instruction,
            ),
        )
        return response.text

    def get_greeting(self) -> str:
        """Generate the initial greeting message."""
        response = self.client.models.generate_content(
            model=self.model_name,
            contents=[GREETING_PROMPT],
            config=types.GenerateContentConfig(
                system_instruction=self.system_instruction,
            ),
        )
        greeting = response.text
        self.conversation_history.append(
            {"role": "assistant", "content": greeting}
        )
        self.phase = "info_gathering"
        return greeting

    def process_message(self, user_message: str) -> dict:
        """
        Process user input and return the assistant's response along
        with current conversation metadata.
        """
        if check_exit_keywords(user_message, Config.EXIT_KEYWORDS):
            farewell = self._generate_farewell(user_message)
            return {
                "response": farewell,
                "phase": "ended",
                "is_exit": True,
                "sentiment": self.current_sentiment,
                "confidence": self.sentiment_confidence,
                "language": self.detected_language,
            }

        self.conversation_history.append(
            {"role": "user", "content": user_message}
        )

        if self.language == "auto":
            self._detect_language(user_message)

        self._analyze_sentiment(user_message)

        assistant_message = self._generate_response(user_message)
        self.conversation_history.append(
            {"role": "assistant", "content": assistant_message}
        )

        self._extract_candidate_info()
        self._update_phase()

        return {
            "response": assistant_message,
            "phase": self.phase,
            "is_exit": False,
            "sentiment": self.current_sentiment,
            "confidence": self.sentiment_confidence,
            "language": self.detected_language,
        }

    def _update_phase(self) -> None:
        """Advance screening phase based on collected data."""
        if self.phase == "info_gathering" and self.candidate_info.get("tech_stack"):
            self.phase = "tech_questions"

    def _generate_farewell(self, user_message: str) -> str:
        """Generate a contextual farewell message."""
        farewell_prompt = (
            f'The candidate said: "{user_message}". '
            "They want to end the conversation. Thank them warmly, "
            "confirm their information has been recorded, and wish "
            "them well. Keep it to 2-3 sentences."
        )
        try:
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=[farewell_prompt],
                config=types.GenerateContentConfig(
                    system_instruction=self.system_instruction,
                ),
            )
            farewell = response.text
        except Exception:
            farewell = Config.FAREWELL_FALLBACK.format(
                company=Config.COMPANY_NAME,
                days=Config.FOLLOW_UP_DAYS,
            )

        self.conversation_history.append({"role": "user", "content": user_message})
        self.conversation_history.append({"role": "assistant", "content": farewell})
        self.phase = "ended"
        return farewell

    def _analyze_sentiment(self, message: str) -> None:
        """Analyze message sentiment and confidence score."""
        try:
            prompt = SENTIMENT_ANALYSIS_PROMPT.format(message=message)
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=[prompt],
                config=types.GenerateContentConfig(
                    system_instruction=(
                        "Return only valid JSON with keys 'label' and 'confidence'."
                    ),
                ),
            )
            raw = response.text.strip()

            json_match = re.search(r"\{[\s\S]*\}", raw)
            if json_match:
                data = json.loads(json_match.group())
                label = data.get("label", "neutral").lower()
                confidence = int(data.get("confidence", 50))

                if label in Config.SENTIMENT_LABELS:
                    self.current_sentiment = label
                    self.sentiment_confidence = max(0, min(100, confidence))
                else:
                    self.current_sentiment = "neutral"
                    self.sentiment_confidence = 50
            else:
                word = raw.lower().strip().strip('"')
                if word in Config.SENTIMENT_LABELS:
                    self.current_sentiment = word
                    self.sentiment_confidence = 70
                else:
                    self.current_sentiment = "neutral"
                    self.sentiment_confidence = 50

        except Exception:
            self.current_sentiment = "neutral"
            self.sentiment_confidence = 50

        self.sentiment_history.append({
            "label": self.current_sentiment,
            "confidence": self.sentiment_confidence,
            "message_index": len(self.conversation_history),
        })

    def _detect_language(self, message: str) -> None:
        """Detect ISO 639-1 language code from message."""
        try:
            prompt = LANGUAGE_DETECTION_PROMPT.format(message=message)
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=[prompt],
                config=types.GenerateContentConfig(
                    system_instruction="Return only the two-letter language code.",
                ),
            )
            code = response.text.strip().lower()[:2]
            if re.match(r'^[a-z]{2}$', code):
                if code != self.detected_language:
                    self.detected_language = code
        except Exception:
            pass

    def _extract_candidate_info(self) -> dict:
        """Extract structured candidate data from conversation history."""
        if len(self.conversation_history) < 2:
            return {}

        conversation_text = "\n".join(
            f"{m.get('role', 'unknown')}: {m.get('content', '')}"
            for m in self.conversation_history
        )

        try:
            prompt = INFO_EXTRACTION_PROMPT.format(
                conversation=conversation_text
            )
            response = self.client.models.generate_content(
                model=self.model_name,
                contents=[prompt],
                config=types.GenerateContentConfig(
                    system_instruction="Return only valid JSON, no other text.",
                ),
            )
            json_match = re.search(r"\{[\s\S]*\}", response.text.strip())
            if json_match:
                info = json.loads(json_match.group())
                for key, value in info.items():
                    if value is not None and value != "":
                        self.candidate_info[key] = value
        except Exception:
            pass

        return self.candidate_info

    def get_conversation_for_export(self) -> list[dict[str, str]]:
        """Return a copy of the conversation history."""
        return self.conversation_history.copy()

    def get_experience_level(self) -> str:
        """Return the candidate's experience level category."""
        years = self.candidate_info.get("years_of_experience")
        return get_experience_level(years)

    def reset(self) -> None:
        """Reset state for a new conversation."""
        self.conversation_history = []
        self.candidate_info = {}
        self.phase = "greeting"
        self.current_sentiment = "neutral"
        self.sentiment_confidence = 50
        self.sentiment_history = []
        self.detected_language = "en"
        self.system_instruction = self._build_system_instruction()
