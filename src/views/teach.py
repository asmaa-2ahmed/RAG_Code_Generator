# src/views/teach.py
"""
Teach Panel Component
---------------------
Renders the collapsible form that lets users teach the system
a new function (name + code + explanation).

Returns:
  result : str | None  — confirmation message if saved, None otherwise
"""

import streamlit as st


def render_teach_panel(orch) -> str | None:
    """
    Render the teach form panel.

    Args:
        orch : ConversationOrchestrator — used to call .teach()

    Returns:
        Confirmation string if the form was submitted successfully,
        None otherwise.
    """
    result = None

    st.markdown("<div class='teach-panel'>", unsafe_allow_html=True)
    st.markdown("#### 🧠 Teach a New Function")
    st.markdown(
        "<p style='font-size:0.85rem; color:#6b6b8a;'>"
        "Add new knowledge to the vector store so the system can answer "
        "similar questions in the future.</p>",
        unsafe_allow_html=True,
    )

    left, right = st.columns([1, 2])

    with left:
        fn_name = st.text_input(
            "Function name",
            placeholder="e.g. bubble_sort",
            key="teach_fn_name",
        )
        explanation = st.text_area(
            "Explanation",
            placeholder="What does this function do?",
            height=108,
            key="teach_explanation",
        )

    with right:
        code = st.text_area(
            "Python code",
            placeholder="def bubble_sort(arr):\n    ...",
            height=168,
            key="teach_code",
        )

    save_col, cancel_col, _ = st.columns([1, 1, 4])

    with save_col:
        if st.button("✅ Save", use_container_width=True, key="teach_save"):
            if fn_name and code and explanation:
                result = orch.teach(fn_name, code, explanation)
            else:
                st.warning("Please fill in all three fields.")

    with cancel_col:
        st.markdown('<div class="btn-secondary">', unsafe_allow_html=True)
        if st.button("✕ Cancel", use_container_width=True, key="teach_cancel"):
            st.session_state.show_teach = False
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    return result