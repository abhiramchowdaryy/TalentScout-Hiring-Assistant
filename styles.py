"""
styles.py — Custom CSS & HTML Components for the Streamlit UI.

Provides the main CSS block and HTML snippets for UI components.
All styling values are dynamically injected from the Config class.
"""

from config import Config

_C = Config


def get_custom_css() -> str:
    """Return the complete <style> block for the application theme."""
    return f"""
    <style>
    /* ── IMPORTS ──────────────────────────────────────────────────── */
    @import url('{_C.FONT_URL}');

    /* ── COLOUR PALETTE ───────────────────────────────────────────── */
    :root {{
        --primary: {_C.COLOR_PRIMARY};
        --primary-hover: {_C.COLOR_PRIMARY_HOVER};
        --primary-light: rgba(108, 99, 255, 0.15);
        --secondary: {_C.COLOR_SECONDARY};
        --accent: {_C.COLOR_ACCENT};
        --warning: {_C.COLOR_WARNING};
        --bg-dark: {_C.COLOR_BG_DARK};
        --bg-card: {_C.COLOR_BG_CARD};
        --bg-card-hover: {_C.COLOR_BG_CARD_HOVER};
        --bg-glass: rgba(26, 26, 46, 0.7);
        --text-primary: {_C.COLOR_TEXT_PRIMARY};
        --text-secondary: {_C.COLOR_TEXT_SECONDARY};
        --text-muted: {_C.COLOR_TEXT_MUTED};
        --border: rgba(108, 99, 255, 0.2);
        --border-light: rgba(255, 255, 255, 0.08);
        --shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        --shadow-glow: 0 0 20px rgba(108, 99, 255, 0.15);
        --radius: 12px;
        --radius-lg: 16px;
        --transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }}

    /* ── GLOBAL ───────────────────────────────────────────────────── */
    .stApp {{
        font-family: '{_C.FONT_FAMILY}', -apple-system, BlinkMacSystemFont, sans-serif;
        background: var(--bg-dark);
        color: var(--text-primary);
    }}
    .stApp > header {{ background: transparent !important; }}
    #MainMenu, footer, .stDeployButton {{ display: none !important; }}

    /* ── HERO HEADER ──────────────────────────────────────────────── */
    .hero-header {{
        background: linear-gradient(135deg, var(--bg-card) 0%, {_C.COLOR_HERO_MID} 50%, {_C.COLOR_HERO_END} 100%);
        border-radius: var(--radius-lg);
        padding: 2.5rem 2rem;
        margin-bottom: 1.5rem;
        border: 1px solid var(--border);
        box-shadow: var(--shadow-glow);
        position: relative;
        overflow: hidden;
    }}
    .hero-header::before {{
        content: '';
        position: absolute; top: -50%; left: -50%;
        width: 200%; height: 200%;
        background:
            radial-gradient(circle at 30% 50%, rgba(108,99,255,0.08) 0%, transparent 50%),
            radial-gradient(circle at 70% 80%, rgba(0,212,170,0.06) 0%, transparent 50%);
        animation: pulse-bg 8s ease-in-out infinite;
    }}
    @keyframes pulse-bg {{
        0%, 100% {{ opacity: 0.5; transform: scale(1); }}
        50%      {{ opacity: 1;   transform: scale(1.05); }}
    }}
    .hero-title {{
        font-size: 2rem; font-weight: 700;
        background: linear-gradient(135deg, var(--primary) 0%, var(--secondary) 100%);
        -webkit-background-clip: text; -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0 0 0.5rem 0;
        position: relative; z-index: 1;
    }}
    .hero-subtitle {{
        font-size: 1rem; color: var(--text-secondary);
        font-weight: 300; position: relative; z-index: 1;
    }}
    .hero-features {{
        display: flex; gap: 1rem; flex-wrap: wrap;
        margin-top: 1rem; position: relative; z-index: 1;
    }}
    .hero-feature-tag {{
        background: var(--primary-light);
        color: var(--primary);
        border: 1px solid var(--border);
        border-radius: 999px;
        padding: 0.3rem 0.75rem;
        font-size: 0.72rem; font-weight: 500;
        letter-spacing: 0.03em;
    }}

    /* ── SIDEBAR ──────────────────────────────────────────────────── */
    section[data-testid="stSidebar"] {{
        background: linear-gradient(180deg, var(--bg-card) 0%, {_C.COLOR_SIDEBAR_END} 100%) !important;
        border-right: 1px solid var(--border-light) !important;
    }}
    section[data-testid="stSidebar"] .stMarkdown h1,
    section[data-testid="stSidebar"] .stMarkdown h2,
    section[data-testid="stSidebar"] .stMarkdown h3 {{
        color: var(--text-primary) !important;
    }}
    section[data-testid="stSidebar"] .stMarkdown p {{
        color: var(--text-secondary) !important;
    }}

    /* ── CHAT MESSAGES ────────────────────────────────────────────── */
    .stChatMessage {{
        background: var(--bg-glass) !important;
        backdrop-filter: blur(10px) !important;
        border: 1px solid var(--border-light) !important;
        border-radius: var(--radius) !important;
        margin-bottom: 0.75rem !important;
        padding: 1rem 1.25rem !important;
        transition: var(--transition);
        animation: fadeIn 0.4s ease-out;
    }}
    .stChatMessage:hover {{
        border-color: var(--border) !important;
        box-shadow: var(--shadow-glow);
    }}
    @keyframes fadeIn {{
        from {{ opacity: 0; transform: translateY(10px); }}
        to   {{ opacity: 1; transform: translateY(0); }}
    }}
    .stChatMessage[data-testid="stChatMessage-user"] {{
        background: linear-gradient(135deg, rgba(108,99,255,0.12), rgba(108,99,255,0.05)) !important;
        border-color: rgba(108,99,255,0.25) !important;
    }}
    .stChatMessage[data-testid="stChatMessage-assistant"] {{
        background: linear-gradient(135deg, rgba(0,212,170,0.08), rgba(0,212,170,0.03)) !important;
        border-color: rgba(0,212,170,0.2) !important;
    }}

    /* ── CHAT INPUT ───────────────────────────────────────────────── */
    .stChatInput {{ border-color: var(--border) !important; }}
    .stChatInput > div {{
        background: var(--bg-card) !important;
        border: 1px solid var(--border) !important;
        border-radius: var(--radius) !important;
        transition: var(--transition);
    }}
    .stChatInput > div:focus-within {{
        border-color: var(--primary) !important;
        box-shadow: 0 0 0 3px var(--primary-light) !important;
    }}
    .stChatInput textarea {{
        color: var(--text-primary) !important;
        font-family: '{_C.FONT_FAMILY}', sans-serif !important;
    }}

    /* ── BUTTONS ──────────────────────────────────────────────────── */
    .stButton > button {{
        background: linear-gradient(135deg, var(--primary) 0%, var(--primary-hover) 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: var(--radius) !important;
        padding: 0.65rem 1.5rem !important;
        font-weight: 600 !important;
        font-family: '{_C.FONT_FAMILY}', sans-serif !important;
        transition: var(--transition) !important;
        box-shadow: 0 4px 12px rgba(108,99,255,0.3) !important;
    }}
    .stButton > button:hover {{
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(108,99,255,0.4) !important;
    }}
    .stButton > button:active {{ transform: translateY(0) !important; }}

    /* ── DOWNLOAD BUTTON ──────────────────────────────────────────── */
    .stDownloadButton > button {{
        background: linear-gradient(135deg, {_C.COLOR_DOWNLOAD_BTN} 0%, {_C.COLOR_DOWNLOAD_BTN_END} 100%) !important;
        color: {_C.COLOR_BG_DARK} !important;
        font-weight: 600 !important;
        border: none !important;
        border-radius: var(--radius) !important;
        box-shadow: 0 4px 12px rgba(0,212,170,0.3) !important;
    }}
    .stDownloadButton > button:hover {{
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(0,212,170,0.4) !important;
    }}

    /* ── INFO CARDS ───────────────────────────────────────────────── */
    .info-card {{
        background: linear-gradient(135deg, var(--bg-card-hover) 0%, var(--bg-card) 100%);
        border: 1px solid var(--border-light);
        border-radius: var(--radius);
        padding: 1rem 1.25rem;
        margin-bottom: 0.75rem;
        transition: var(--transition);
    }}
    .info-card:hover {{
        border-color: var(--border);
        box-shadow: var(--shadow-glow);
    }}
    .info-card-label {{
        font-size: 0.7rem; font-weight: 600; color: var(--primary);
        text-transform: uppercase; letter-spacing: 0.08em;
        margin-bottom: 0.25rem;
    }}
    .info-card-value {{
        font-size: 0.95rem; color: var(--text-primary); font-weight: 500;
    }}

    /* ── SENTIMENT BADGE ──────────────────────────────────────────── */
    .sentiment-badge {{
        display: inline-flex; align-items: center; gap: 0.4rem;
        padding: 0.35rem 0.85rem; border-radius: 999px;
        font-size: 0.8rem; font-weight: 500; letter-spacing: 0.02em;
    }}
    .sentiment-positive {{
        background: rgba(0,212,170,0.15); color: {_C.SENTIMENT_COLORS["positive"]};
        border: 1px solid rgba(0,212,170,0.3);
    }}
    .sentiment-neutral {{
        background: rgba(155,155,180,0.15); color: {_C.SENTIMENT_COLORS["neutral"]};
        border: 1px solid rgba(155,155,180,0.3);
    }}
    .sentiment-negative {{
        background: rgba(255,107,157,0.15); color: {_C.SENTIMENT_COLORS["negative"]};
        border: 1px solid rgba(255,107,157,0.3);
    }}
    .sentiment-anxious {{
        background: rgba(255,193,7,0.15); color: {_C.SENTIMENT_COLORS["anxious"]};
        border: 1px solid rgba(255,193,7,0.3);
    }}

    /* ── CONFIDENCE BAR ───────────────────────────────────────────── */
    .confidence-bar {{
        width: 100%; height: 6px;
        background: var(--border-light);
        border-radius: 3px; margin-top: 0.4rem;
        overflow: hidden;
    }}
    .confidence-fill {{
        height: 100%; border-radius: 3px;
        transition: width 0.5s ease-out;
    }}

    /* ── STATUS INDICATOR ─────────────────────────────────────────── */
    .status-indicator {{
        display: inline-flex; align-items: center; gap: 0.5rem;
        padding: 0.4rem 0.9rem; border-radius: 999px;
        font-size: 0.8rem; font-weight: 500;
    }}
    .status-active {{
        background: rgba(0,212,170,0.12); color: {_C.COLOR_SECONDARY};
        border: 1px solid rgba(0,212,170,0.25);
    }}
    .status-ended {{
        background: rgba(155,155,180,0.12); color: {_C.COLOR_TEXT_SECONDARY};
        border: 1px solid rgba(155,155,180,0.25);
    }}
    .status-dot {{
        width: 8px; height: 8px; border-radius: 50%;
        animation: blink 1.5s ease-in-out infinite;
    }}
    .status-dot-active {{ background: {_C.COLOR_SECONDARY}; }}
    .status-dot-ended  {{ background: {_C.COLOR_TEXT_SECONDARY}; animation: none; }}
    @keyframes blink {{
        0%, 100% {{ opacity: 1; }}
        50%      {{ opacity: 0.3; }}
    }}

    /* ── PROGRESS TRACKER ─────────────────────────────────────────── */
    .progress-container {{
        background: var(--bg-card);
        border: 1px solid var(--border-light);
        border-radius: var(--radius);
        padding: 1rem 1.25rem;
        margin-bottom: 0.75rem;
    }}
    .progress-header {{
        font-size: 0.7rem; font-weight: 600; color: var(--primary);
        text-transform: uppercase; letter-spacing: 0.08em;
        margin-bottom: 0.75rem;
    }}
    .progress-bar-bg {{
        width: 100%; height: 8px;
        background: var(--border-light);
        border-radius: 4px; overflow: hidden;
        margin-bottom: 0.75rem;
    }}
    .progress-bar-fill {{
        height: 100%; border-radius: 4px;
        background: linear-gradient(90deg, var(--primary) 0%, var(--secondary) 100%);
        transition: width 0.6s cubic-bezier(0.4, 0, 0.2, 1);
    }}
    .progress-phases {{
        display: flex; justify-content: space-between; gap: 0.25rem;
    }}
    .progress-phase {{
        font-size: 0.65rem; color: var(--text-muted);
        text-align: center; flex: 1;
        transition: color 0.3s ease;
    }}
    .progress-phase.active {{ color: var(--primary); font-weight: 600; }}
    .progress-phase.completed {{ color: var(--secondary); }}

    /* ── LANGUAGE BADGE ────────────────────────────────────────────── */
    .lang-badge {{
        display: inline-flex; align-items: center; gap: 0.3rem;
        background: rgba(108,99,255,0.10);
        border: 1px solid var(--border);
        border-radius: 999px; padding: 0.3rem 0.75rem;
        font-size: 0.75rem; color: var(--text-secondary);
        margin-bottom: 0.5rem;
    }}

    /* ── TYPING INDICATOR ─────────────────────────────────────────── */
    .typing-indicator {{
        display: inline-flex; align-items: center; gap: 4px;
        padding: 0.5rem 1rem;
    }}
    .typing-dot {{
        width: 8px; height: 8px; border-radius: 50%;
        background: var(--text-muted);
        animation: typingBounce 1.4s ease-in-out infinite;
    }}
    .typing-dot:nth-child(2) {{ animation-delay: 0.2s; }}
    .typing-dot:nth-child(3) {{ animation-delay: 0.4s; }}
    @keyframes typingBounce {{
        0%, 60%, 100% {{ transform: translateY(0); opacity: 0.4; }}
        30%           {{ transform: translateY(-6px); opacity: 1; }}
    }}

    /* ── MISC ─────────────────────────────────────────────────────── */
    .streamlit-expanderHeader {{
        font-family: '{_C.FONT_FAMILY}', sans-serif !important;
        font-weight: 600 !important;
        color: var(--text-primary) !important;
    }}
    hr {{ border-color: var(--border-light) !important; }}
    .privacy-notice {{
        background: rgba(108,99,255,0.08);
        border: 1px solid rgba(108,99,255,0.2);
        border-radius: var(--radius);
        padding: 0.85rem 1rem;
        font-size: 0.78rem; color: var(--text-secondary);
        line-height: 1.5;
    }}
    .privacy-notice strong {{ color: var(--primary); }}

    /* ── SCROLLBAR ────────────────────────────────────────────────── */
    ::-webkit-scrollbar {{ width: 6px; }}
    ::-webkit-scrollbar-track {{ background: var(--bg-dark); }}
    ::-webkit-scrollbar-thumb {{ background: var(--border); border-radius: 3px; }}
    ::-webkit-scrollbar-thumb:hover {{ background: var(--primary); }}

    /* ── SELECT BOX STYLING ───────────────────────────────────────── */
    .stSelectbox > div > div {{
        background: var(--bg-card) !important;
        border-color: var(--border) !important;
        color: var(--text-primary) !important;
    }}
    </style>
    """


# ─────────────────────────────────────────────────────────────────────
# HTML COMPONENT HELPERS
# ─────────────────────────────────────────────────────────────────────

def get_hero_header() -> str:
    """Return HTML for the main hero header."""
    return f"""
    <div class="hero-header">
        <div class="hero-title">{_C.APP_ICON} {_C.APP_TITLE}</div>
        <div class="hero-subtitle">
            {_C.COMPANY_TAGLINE} — Your initial screening starts here
        </div>
        <div class="hero-features">
            <span class="hero-feature-tag">🌐 Multilingual</span>
            <span class="hero-feature-tag">😊 Sentiment Analysis</span>
            <span class="hero-feature-tag">🎯 Personalized Questions</span>
            <span class="hero-feature-tag">🔒 GDPR Compliant</span>
        </div>
    </div>
    """


def get_status_badge(is_active: bool) -> str:
    """Return HTML for the active/inactive status badge."""
    if is_active:
        return """
        <div class="status-indicator status-active">
            <span class="status-dot status-dot-active"></span>
            Screening Active
        </div>
        """
    return """
    <div class="status-indicator status-ended">
        <span class="status-dot status-dot-ended"></span>
        Screening Complete
    </div>
    """


def get_sentiment_badge(sentiment: str, emoji: str, confidence: int = 50) -> str:
    """Return HTML for the sentiment indicator and confidence bar."""
    fill_color = _C.SENTIMENT_COLORS.get(sentiment, _C.COLOR_TEXT_SECONDARY)
    return f"""
    <div style="margin-bottom: 0.5rem;">
        <div class="sentiment-badge sentiment-{sentiment}">
            {emoji} {sentiment.capitalize()} ({confidence}%)
        </div>
        <div class="confidence-bar">
            <div class="confidence-fill"
                 style="width: {confidence}%; background: {fill_color};">
            </div>
        </div>
    </div>
    """


def get_info_card(label: str, value: str) -> str:
    """Return HTML for a styled key-value info card."""
    return f"""
    <div class="info-card">
        <div class="info-card-label">{label}</div>
        <div class="info-card-value">{value}</div>
    </div>
    """


def get_privacy_notice() -> str:
    """Return HTML for the GDPR privacy notice."""
    notice_text = _C.PRIVACY_NOTICE.format(company=_C.COMPANY_NAME)
    return f"""
    <div class="privacy-notice">
        🔒 <strong>Privacy Notice:</strong> {notice_text}
    </div>
    """


def get_progress_tracker(phase: str, progress: float, phase_labels: dict) -> str:
    """Return HTML for the multi-stage progress tracker."""
    phases_order = list(phase_labels.keys())
    current_idx = phases_order.index(phase) if phase in phases_order else -1
    if phase == "ended":
        current_idx = len(phases_order)

    phase_spans = ""
    for i, (key, label) in enumerate(phase_labels.items()):
        if i < current_idx:
            css_class = "progress-phase completed"
        elif i == current_idx:
            css_class = "progress-phase active"
        else:
            css_class = "progress-phase"
        phase_spans += f'<div class="{css_class}">{label}</div>'

    pct = int(progress * 100)

    return f"""
    <div class="progress-container">
        <div class="progress-header">Screening Progress</div>
        <div class="progress-bar-bg">
            <div class="progress-bar-fill" style="width: {pct}%;"></div>
        </div>
        <div class="progress-phases">{phase_spans}</div>
    </div>
    """


def get_language_badge(language_code: str, language_name: str) -> str:
    """Return HTML for the language detection badge."""
    return f"""
    <div class="lang-badge">
        🌐 {language_name} ({language_code})
    </div>
    """
