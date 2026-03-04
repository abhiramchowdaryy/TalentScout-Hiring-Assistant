"""
utils.py — Utility functions for the TalentScout Hiring Assistant.

Small, focused helpers for validation, data export, privacy,
and display formatting. Each function does one thing with no side-effects.
"""

import re
import json
import hashlib
from datetime import datetime, timezone


# ── Validation ────────────────────────────────────────────────────────

def validate_email(email: str) -> bool:
    """Check whether an email address has a valid format."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email.strip()))


def validate_phone(phone: str) -> bool:
    """Check whether a phone number is plausible (7-15 digits)."""
    cleaned = re.sub(r'[\s\-\(\)\.]', '', phone)
    return bool(re.match(r'^\+?\d{7,15}$', cleaned))


def validate_years_experience(years_str: str) -> tuple[bool, int]:
    """
    Parse years-of-experience input.

    Returns:
        (True, parsed_years) if valid, (False, 0) otherwise.
    """
    try:
        years = int(years_str.strip())
        return (True, years) if 0 <= years <= 50 else (False, 0)
    except ValueError:
        return False, 0


# ── Privacy / GDPR ────────────────────────────────────────────────────

def anonymize_data(data: dict) -> dict:
    """Hash PII fields (name, email, phone) with SHA-256 for GDPR compliance."""
    anonymized = data.copy()
    for field in ("full_name", "email", "phone"):
        if anonymized.get(field):
            raw = str(anonymized[field]).encode()
            anonymized[field] = hashlib.sha256(raw).hexdigest()[:12] + "..."
    return anonymized


# ── Data Export ───────────────────────────────────────────────────────

def export_candidate_data(
    candidate_info: dict,
    conversation_history: list,
    sentiment_history: list | None = None,
    language: str = "en",
) -> str:
    """Serialize candidate data and conversation into a JSON string."""
    export_data = {
        "export_timestamp": datetime.now(timezone.utc).isoformat(),
        "language": language,
        "candidate_info": candidate_info,
        "conversation_history": [
            {"role": msg.get("role", "unknown"), "content": msg.get("content", "")}
            for msg in conversation_history
        ],
        "sentiment_history": sentiment_history or [],
        "metadata": {
            "total_messages": len(conversation_history),
            "screening_completed": True,
        },
    }
    return json.dumps(export_data, indent=2, ensure_ascii=False)


# ── Exit Detection ────────────────────────────────────────────────────

def check_exit_keywords(message: str, exit_keywords: list[str]) -> bool:
    """
    Check if the candidate wants to end the conversation.

    Conservative matching: message must BE or END WITH the keyword
    to avoid false positives like "thanks for explaining".
    """
    message_lower = message.lower().strip()
    return any(
        message_lower == kw or message_lower.endswith(kw)
        for kw in exit_keywords
    )


# ── Display Formatting ───────────────────────────────────────────────

def format_candidate_summary(candidate_info: dict) -> str:
    """Turn the candidate_info dict into a readable sidebar summary."""
    field_labels = {
        "full_name": "👤 Full Name",
        "email": "📧 Email",
        "phone": "📱 Phone",
        "years_of_experience": "📅 Experience",
        "desired_positions": "💼 Desired Position(s)",
        "current_location": "📍 Location",
        "tech_stack": "🛠️ Tech Stack",
    }
    lines = []
    for field, label in field_labels.items():
        value = candidate_info.get(field)
        if value:
            if field == "years_of_experience":
                value = f"{value} years"
            lines.append(f"**{label}:** {value}")
    return "\n\n".join(lines) if lines else "No information collected yet."


def get_sentiment_emoji(sentiment: str) -> str:
    """Map a sentiment label to an emoji."""
    return {
        "positive": "😊",
        "neutral": "😐",
        "negative": "😟",
        "anxious": "😰",
    }.get(sentiment.lower().strip(), "😐")


def get_experience_level(years: str | int | None) -> str:
    """Classify experience as junior (0-2), mid-level (3-5), or senior (5+)."""
    try:
        y = int(years)
    except (TypeError, ValueError):
        return "mid-level"

    if y <= 2:
        return "junior"
    if y <= 5:
        return "mid-level"
    return "senior"


def calculate_screening_progress(phase: str, phases: list[str]) -> float:
    """Calculate screening completion as a float between 0.0 and 1.0."""
    if phase == "ended":
        return 1.0
    if phase in phases:
        return (phases.index(phase) + 1) / len(phases)
    return 0.0
