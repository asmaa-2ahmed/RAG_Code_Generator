# src/views/chat.py
"""
Chat Component
--------------
Renders the conversation history as styled chat bubbles,
or an empty state if no messages exist yet.

Each message dict has:
  { "role": "user" | "assistant", "content": str, "tag": str }

Tags: "generate" | "explain" | "learn" | "memory"
"""

import streamlit as st


# ── Tag → HTML ────────────────────────────────────────────────────────────

_TAG_HTML: dict[str, str] = {
    "generate": "<span class='tag tag-generate'>⚙ Generate</span>",
    "explain":  "<span class='tag tag-explain'>📖 Explain</span>",
    "learn":    "<span class='tag tag-learn'>🤔 Unknown</span>",
    "memory":   "<span class='tag tag-memory'>💬 Memory</span>",
}


def _tag(tag: str) -> str:
    return _TAG_HTML.get(tag, "")


# ── Empty State ───────────────────────────────────────────────────────────

def render_empty_state() -> None:
    st.markdown("""
    <div class='empty-state'>
        <span class='big-icon'>⚡</span>
        <h3>Ready to generate</h3>
        <p>Ask me to write Python code, explain a concept,<br>
           or teach me something new via the sidebar.</p>
    </div>
    """, unsafe_allow_html=True)


# ── Chat History ──────────────────────────────────────────────────────────

def render_chat(messages: list[dict]) -> None:
    """
    Render all messages as chat bubbles.

    Args:
        messages : list of {"role", "content", "tag"} dicts
    """
    if not messages:
        render_empty_state()
        return

    html = "<div class='chat-wrapper'>"

    for msg in messages:
        content = msg["content"].replace("\n", "<br>")

        if msg["role"] == "user":
            html += f"""
            <div class='msg-pair-user'>
                <div class='bubble-user'>{content}</div>
                <div class='avatar avatar-user'>👤</div>
            </div>"""
        else:
            tag_badge = _tag(msg.get("tag", "memory"))
            html += f"""
            <div class='msg-pair-assistant'>
                <div class='avatar avatar-assistant'>⚡</div>
                <div>
                    {tag_badge}
                    <div class='bubble-assistant'>{content}</div>
                </div>
            </div>"""

    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)


# ── Tag Auto-Detector ─────────────────────────────────────────────────────

def detect_tag(prompt: str, response: str) -> str:
    """
    Infer the response tag from the prompt and response content.
    Used by app.py before storing the assistant message.

    Args:
        prompt   : the user's original query
        response : the assistant's response string

    Returns:
        str — one of "generate" | "explain" | "learn" | "memory"
    """
    if "🤔" in response or "don't know" in response.lower():
        return "learn"
    if "```python" in response or "def " in response:
        return "generate"
    lower_prompt = prompt.lower()
    if any(kw in lower_prompt for kw in ("explain", "what is", "how does", "how do")):
        return "explain"
    return "memory"