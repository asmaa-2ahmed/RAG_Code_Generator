# src/views/sidebar.py
"""
Sidebar Component
-----------------
Renders the full left sidebar:
  - Branding
  - Session ID control
  - Stats (turns + taught count)
  - Action buttons (teach toggle, clear)
  - Response type legend

Returns:
  action : str | None  — "toggle_teach" | "clear" | None
"""

import streamlit as st


def render_sidebar(turn_count: int, taught_count: int) -> str | None:
    """
    Render the sidebar and return any triggered action.

    Args:
        turn_count   : total chat turns this session
        taught_count : total functions taught this session

    Returns:
        "toggle_teach" | "clear" | None
    """
    action = None

    with st.sidebar:

        # ── Branding ──────────────────────────────────────────────────────
        st.markdown("""
        <div style='padding: 1rem 0 0.5rem 0;'>
            <p style='font-family: Space Mono, monospace; font-size: 1rem;
                      font-weight: 700; margin:0;'>⚡ CodeGen AI</p>
            <p style='font-size: 0.72rem; color: #6b6b8a; text-transform: uppercase;
                      letter-spacing: 0.08em; margin:0;'>RAG · Memory · Self-Learning</p>
        </div>
        """, unsafe_allow_html=True)

        st.divider()

        # ── Session ID ────────────────────────────────────────────────────
        st.markdown(
            "<p style='font-size:0.78rem; color:#6b6b8a; text-transform:uppercase;"
            "letter-spacing:0.08em; margin-bottom:6px;'>Session</p>",
            unsafe_allow_html=True,
        )
        new_session = st.text_input(
            "",
            value=st.session_state.session_id,
            label_visibility="collapsed",
            key="session_input",
        )
        if new_session and new_session != st.session_state.session_id:
            st.session_state.session_id = new_session
            st.session_state.messages = []
            st.rerun()

        st.divider()

        # ── Stats ─────────────────────────────────────────────────────────
        st.markdown(
            "<p style='font-size:0.78rem; color:#6b6b8a; text-transform:uppercase;"
            "letter-spacing:0.08em; margin-bottom:10px;'>Stats</p>",
            unsafe_allow_html=True,
        )
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value'>{turn_count}</div>
                <div class='metric-label'>Turns</div>
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-value'>{taught_count}</div>
                <div class='metric-label'>Taught</div>
            </div>""", unsafe_allow_html=True)

        st.divider()

        # ── Action Buttons ────────────────────────────────────────────────
        st.markdown(
            "<p style='font-size:0.78rem; color:#6b6b8a; text-transform:uppercase;"
            "letter-spacing:0.08em; margin-bottom:10px;'>Actions</p>",
            unsafe_allow_html=True,
        )

        if st.button("🧠 Teach New Function", use_container_width=True):
            action = "toggle_teach"

        st.markdown('<div class="btn-secondary">', unsafe_allow_html=True)
        if st.button("🧹 Clear Session", use_container_width=True):
            action = "clear"
        st.markdown('</div>', unsafe_allow_html=True)

        st.divider()

        # ── Legend ────────────────────────────────────────────────────────
        st.markdown("""
        <p style='font-size:0.78rem; color:#6b6b8a; text-transform:uppercase;
                  letter-spacing:0.08em; margin-bottom:10px;'>Response Types</p>
        <div style='display:flex; flex-direction:column; gap:6px;'>
            <span class='tag tag-generate'>⚙ Generate</span>
            <span class='tag tag-explain'>📖 Explain</span>
            <span class='tag tag-learn'>🤔 Unknown</span>
            <span class='tag tag-memory'>💬 Memory</span>
        </div>
        """, unsafe_allow_html=True)

    return action