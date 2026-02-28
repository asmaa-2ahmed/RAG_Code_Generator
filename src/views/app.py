# src/views/app.py
"""
Streamlit App
-------------
Orchestrates all UI components. This file only handles:
  - Page config & state initialization
  - Component composition
  - Input/send logic
  - State mutations (messages, counters, flags)

No CSS, no HTML blobs, no business logic — those live in their own modules.

Run with:
    streamlit run src/views/app.py
"""

import sys
import os

# Allow imports from src/ when running from views/
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import streamlit as st
from conversation import get_orchestrator

from views.styles import inject_styles
from views.sidebar import render_sidebar
from views.chat import render_chat, detect_tag
from views.teach import render_teach_panel


# ── Page Config ───────────────────────────────────────────────────────────

st.set_page_config(
    page_title="CodeGen AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ── Inject CSS ────────────────────────────────────────────────────────────

inject_styles()


# ── Session State Init ────────────────────────────────────────────────────

def _init_state() -> None:
    defaults = {
        "session_id":   "streamlit_session",
        "messages":     [],
        "show_teach":   False,
        "turn_count":   0,
        "taught_count": 0,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val

_init_state()


# ── Orchestrator (cached per session) ────────────────────────────────────

@st.cache_resource
def _load_orchestrator(session_id: str):
    return get_orchestrator(session_id)

orch = _load_orchestrator(st.session_state.session_id)


# ── Sidebar ───────────────────────────────────────────────────────────────

action = render_sidebar(
    turn_count=st.session_state.turn_count,
    taught_count=st.session_state.taught_count,
)

if action == "toggle_teach":
    st.session_state.show_teach = not st.session_state.show_teach
    st.rerun()

if action == "clear":
    orch.clear()
    st.session_state.messages = []
    st.session_state.turn_count = 0
    st.rerun()


# ── Header ────────────────────────────────────────────────────────────────

st.markdown("""
<div class='header-container'>
    <span class='header-icon'>⚡</span>
    <div>
        <p class='header-title'>CodeGen AI</p>
        <p class='header-sub'>RAG-Powered Python Code Generator</p>
    </div>
</div>
""", unsafe_allow_html=True)


# ── Teach Panel ───────────────────────────────────────────────────────────

if st.session_state.show_teach:
    teach_result = render_teach_panel(orch)
    if teach_result:
        st.session_state.taught_count += 1
        st.session_state.show_teach = False
        st.success(teach_result)
        st.rerun()
    st.divider()


# ── Chat History ──────────────────────────────────────────────────────────

render_chat(st.session_state.messages)


# ── Input Bar ─────────────────────────────────────────────────────────────

st.divider()

input_col, btn_col = st.columns([6, 1])

with input_col:
    user_input = st.text_input(
        "",
        placeholder="Write a function to... / Explain how... / What is...",
        label_visibility="collapsed",
        key="chat_input",
    )

with btn_col:
    send = st.button("Send ➤", use_container_width=True)


# ── Handle Send ───────────────────────────────────────────────────────────

if send and user_input.strip():
    prompt = user_input.strip()

    st.session_state.messages.append({"role": "user", "content": prompt})
    st.session_state.turn_count += 1

    with st.spinner("⚡ Generating..."):
        try:
            response = orch.chat(prompt)
            tag = detect_tag(prompt, response)
            st.session_state.messages.append({
                "role":    "assistant",
                "content": response,
                "tag":     tag,
            })
        except Exception as e:
            st.session_state.messages.append({
                "role":    "assistant",
                "content": f"❌ Error: {str(e)}",
                "tag":     "memory",
            })

    st.rerun()