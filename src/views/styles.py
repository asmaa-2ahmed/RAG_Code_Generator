# src/views/styles.py
"""
Styles
------
All CSS for the Streamlit UI in one place.
Import and call inject_styles() at the top of app.py.
"""

import streamlit as st


CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Base ── */
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
.stApp { background-color: #0a0a0f; color: #e8e8f0; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0f0f1a;
    border-right: 1px solid #1e1e2e;
}
[data-testid="stSidebar"] * { color: #e8e8f0 !important; }

/* ── Header ── */
.header-container {
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 2rem 0 1.5rem 0;
    border-bottom: 1px solid #1e1e2e;
    margin-bottom: 2rem;
}
.header-icon { font-size: 2.4rem; line-height: 1; }
.header-title {
    font-family: 'Space Mono', monospace;
    font-size: 1.6rem;
    font-weight: 700;
    color: #e8e8f0;
    letter-spacing: -0.5px;
    margin: 0;
}
.header-sub {
    font-size: 0.8rem;
    color: #6b6b8a;
    font-weight: 400;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin: 0;
}

/* ── Chat Bubbles ── */
.chat-wrapper { display: flex; flex-direction: column; gap: 1.2rem; padding-bottom: 1rem; }

.bubble-user {
    background: linear-gradient(135deg, #4f46e5, #7c3aed);
    color: #fff;
    padding: 0.75rem 1.1rem;
    border-radius: 18px 18px 4px 18px;
    max-width: 72%;
    font-size: 0.95rem;
    line-height: 1.55;
    box-shadow: 0 4px 20px rgba(79,70,229,0.3);
}

.bubble-assistant {
    background: #13131f;
    border: 1px solid #1e1e2e;
    color: #e8e8f0;
    padding: 0.85rem 1.1rem;
    border-radius: 18px 18px 18px 4px;
    max-width: 82%;
    font-size: 0.95rem;
    line-height: 1.6;
    box-shadow: 0 4px 20px rgba(0,0,0,0.3);
}
.bubble-assistant pre {
    background: #0a0a0f !important;
    border: 1px solid #1e1e2e;
    border-radius: 8px;
    padding: 1rem;
    overflow-x: auto;
    margin: 0.6rem 0;
}
.bubble-assistant code {
    font-family: 'Space Mono', monospace;
    font-size: 0.82rem;
    color: #a5b4fc;
}

/* ── Avatars ── */
.avatar {
    width: 32px; height: 32px;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.9rem; flex-shrink: 0; margin-top: 2px;
}
.avatar-user    { background: linear-gradient(135deg, #4f46e5, #7c3aed); margin-left: 8px; order: 2; }
.avatar-assistant { background: #1e1e2e; margin-right: 8px; }

.msg-pair-user      { display: flex; align-items: flex-start; justify-content: flex-end; }
.msg-pair-assistant { display: flex; align-items: flex-start; justify-content: flex-start; }

/* ── Response Tags ── */
.tag {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 20px;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    margin-bottom: 6px;
}
.tag-generate { background: #1a2e1a; color: #4ade80; border: 1px solid #166534; }
.tag-explain  { background: #1a1f2e; color: #818cf8; border: 1px solid #3730a3; }
.tag-learn    { background: #2e1a1a; color: #f87171; border: 1px solid #991b1b; }
.tag-memory   { background: #1e1a2e; color: #c084fc; border: 1px solid #7e22ce; }

/* ── Inputs ── */
.stTextInput input, .stTextArea textarea {
    background: #13131f !important;
    border: 1px solid #1e1e2e !important;
    border-radius: 12px !important;
    color: #e8e8f0 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.95rem !important;
    padding: 0.75rem 1rem !important;
}
.stTextInput input:focus, .stTextArea textarea:focus {
    border-color: #4f46e5 !important;
    box-shadow: 0 0 0 2px rgba(79,70,229,0.2) !important;
}

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #4f46e5, #7c3aed) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.9rem !important;
    padding: 0.55rem 1.4rem !important;
    transition: opacity 0.2s !important;
}
.stButton > button:hover { opacity: 0.88 !important; }
.btn-secondary > button {
    background: #13131f !important;
    border: 1px solid #1e1e2e !important;
    color: #a0a0c0 !important;
}

/* ── Metric Cards ── */
.metric-card {
    background: #13131f;
    border: 1px solid #1e1e2e;
    border-radius: 12px;
    padding: 1rem 1.2rem;
    text-align: center;
}
.metric-value {
    font-family: 'Space Mono', monospace;
    font-size: 1.6rem;
    color: #818cf8;
    font-weight: 700;
}
.metric-label {
    font-size: 0.75rem;
    color: #6b6b8a;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-top: 2px;
}

/* ── Teach Panel ── */
.teach-panel {
    background: #0f0f1a;
    border: 1px solid #1e1e2e;
    border-radius: 14px;
    padding: 1.5rem;
    margin-top: 1rem;
}

/* ── Empty State ── */
.empty-state {
    text-align: center;
    padding: 4rem 2rem;
    color: #3a3a5a;
}
.empty-state .big-icon { font-size: 3.5rem; margin-bottom: 1rem; display: block; }
.empty-state h3 {
    font-family: 'Space Mono', monospace;
    color: #4a4a6a;
    font-size: 1.1rem;
    margin-bottom: 0.5rem;
}
.empty-state p { font-size: 0.85rem; color: #3a3a5a; line-height: 1.6; }

/* ── Misc ── */
hr { border-color: #1e1e2e !important; margin: 1.5rem 0 !important; }
#MainMenu, footer, header { visibility: hidden; }
</style>
"""


def inject_styles() -> None:
    """Inject all custom CSS into the Streamlit page."""
    st.markdown(CSS, unsafe_allow_html=True)