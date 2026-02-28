import streamlit as st
from conversation import get_orchestrator

# ── Page Config ───────────────────────────────────────────────────────────

st.set_page_config(
    page_title="CodeGen AI",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=DM+Sans:wght@300;400;500;600&display=swap');

/* ── Reset & Base ── */
html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #0a0a0f;
    color: #e8e8f0;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0f0f1a;
    border-right: 1px solid #1e1e2e;
}

[data-testid="stSidebar"] * {
    color: #e8e8f0 !important;
}

/* ── Header ── */
.header-container {
    display: flex;
    align-items: center;
    gap: 14px;
    padding: 2rem 0 1.5rem 0;
    border-bottom: 1px solid #1e1e2e;
    margin-bottom: 2rem;
}

.header-icon {
    font-size: 2.4rem;
    line-height: 1;
}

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

/* ── Chat Messages ── */
.chat-wrapper {
    display: flex;
    flex-direction: column;
    gap: 1.2rem;
    padding-bottom: 1rem;
}

.msg-user {
    display: flex;
    justify-content: flex-end;
}

.msg-assistant {
    display: flex;
    justify-content: flex-start;
}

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

.avatar {
    width: 32px;
    height: 32px;
    border-radius: 50%;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.9rem;
    flex-shrink: 0;
    margin-top: 2px;
}

.avatar-user {
    background: linear-gradient(135deg, #4f46e5, #7c3aed);
    margin-left: 8px;
    order: 2;
}

.avatar-assistant {
    background: #1e1e2e;
    margin-right: 8px;
}

.msg-pair-user {
    display: flex;
    align-items: flex-start;
    justify-content: flex-end;
}

.msg-pair-assistant {
    display: flex;
    align-items: flex-start;
    justify-content: flex-start;
}

/* ── Status tags ── */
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

/* ── Input area ── */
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
    cursor: pointer !important;
}

.stButton > button:hover {
    opacity: 0.88 !important;
}

/* Secondary button style */
.btn-secondary > button {
    background: #13131f !important;
    border: 1px solid #1e1e2e !important;
    color: #a0a0c0 !important;
}

/* ── Divider ── */
hr {
    border-color: #1e1e2e !important;
    margin: 1.5rem 0 !important;
}

/* ── Empty state ── */
.empty-state {
    text-align: center;
    padding: 4rem 2rem;
    color: #3a3a5a;
}

.empty-state .big-icon {
    font-size: 3.5rem;
    margin-bottom: 1rem;
    display: block;
}

.empty-state h3 {
    font-family: 'Space Mono', monospace;
    color: #4a4a6a;
    font-size: 1.1rem;
    margin-bottom: 0.5rem;
}

.empty-state p {
    font-size: 0.85rem;
    color: #3a3a5a;
    line-height: 1.6;
}

/* ── Teach panel ── */
.teach-panel {
    background: #0f0f1a;
    border: 1px solid #1e1e2e;
    border-radius: 14px;
    padding: 1.5rem;
    margin-top: 1rem;
}

/* ── Scrollable chat ── */
.chat-scroll {
    max-height: 62vh;
    overflow-y: auto;
    padding-right: 4px;
    scrollbar-width: thin;
    scrollbar-color: #1e1e2e transparent;
}

/* ── Metric cards ── */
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

/* hide streamlit branding */
#MainMenu, footer, header { visibility: hidden; }
</style>
""", unsafe_allow_html=True)


# ── Session State Init ────────────────────────────────────────────────────

def init_state():
    if "session_id" not in st.session_state:
        st.session_state.session_id = "streamlit_session"
    if "messages" not in st.session_state:
        st.session_state.messages = []  # list of {"role", "content", "tag"}
    if "show_teach" not in st.session_state:
        st.session_state.show_teach = False
    if "turn_count" not in st.session_state:
        st.session_state.turn_count = 0
    if "taught_count" not in st.session_state:
        st.session_state.taught_count = 0

init_state()


# ── Orchestrator ──────────────────────────────────────────────────────────

@st.cache_resource
def load_orchestrator(session_id: str):
    return get_orchestrator(session_id)

orch = load_orchestrator(st.session_state.session_id)


# ── Sidebar ───────────────────────────────────────────────────────────────

with st.sidebar:
    st.markdown("""
    <div style='padding: 1rem 0 0.5rem 0;'>
        <p style='font-family: Space Mono, monospace; font-size: 1rem; font-weight: 700; margin:0;'>⚡ CodeGen AI</p>
        <p style='font-size: 0.72rem; color: #6b6b8a; text-transform: uppercase; letter-spacing: 0.08em; margin:0;'>RAG · Memory · Self-Learning</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    # Session ID
    st.markdown("<p style='font-size:0.78rem; color:#6b6b8a; text-transform:uppercase; letter-spacing:0.08em; margin-bottom:6px;'>Session</p>", unsafe_allow_html=True)
    new_session = st.text_input("", value=st.session_state.session_id, label_visibility="collapsed", key="session_input")
    if new_session != st.session_state.session_id:
        st.session_state.session_id = new_session
        st.session_state.messages = []
        st.rerun()

    st.divider()

    # Stats
    st.markdown("<p style='font-size:0.78rem; color:#6b6b8a; text-transform:uppercase; letter-spacing:0.08em; margin-bottom:10px;'>Stats</p>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-value'>{st.session_state.turn_count}</div>
            <div class='metric-label'>Turns</div>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-value'>{st.session_state.taught_count}</div>
            <div class='metric-label'>Taught</div>
        </div>""", unsafe_allow_html=True)

    st.divider()

    # Actions
    st.markdown("<p style='font-size:0.78rem; color:#6b6b8a; text-transform:uppercase; letter-spacing:0.08em; margin-bottom:10px;'>Actions</p>", unsafe_allow_html=True)

    if st.button("🧠 Teach New Function", use_container_width=True):
        st.session_state.show_teach = not st.session_state.show_teach

    st.markdown('<div class="btn-secondary">', unsafe_allow_html=True)
    if st.button("🧹 Clear Session", use_container_width=True):
        orch.clear()
        st.session_state.messages = []
        st.session_state.turn_count = 0
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)

    st.divider()

    # Legend
    st.markdown("""
    <p style='font-size:0.78rem; color:#6b6b8a; text-transform:uppercase; letter-spacing:0.08em; margin-bottom:10px;'>Response Types</p>
    <div style='display:flex; flex-direction:column; gap:6px;'>
        <span class='tag tag-generate'>⚙ Generate</span>
        <span class='tag tag-explain'>📖 Explain</span>
        <span class='tag tag-learn'>🤔 Unknown</span>
        <span class='tag tag-memory'>💬 Memory</span>
    </div>
    """, unsafe_allow_html=True)


# ── Main Content ──────────────────────────────────────────────────────────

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
    st.markdown("<div class='teach-panel'>", unsafe_allow_html=True)
    st.markdown("#### 🧠 Teach a New Function")
    st.markdown("<p style='font-size:0.85rem; color:#6b6b8a;'>Add new knowledge to the vector store so the system can answer similar questions in the future.</p>", unsafe_allow_html=True)

    t_col1, t_col2 = st.columns([1, 2])
    with t_col1:
        fn_name = st.text_input("Function name", placeholder="e.g. bubble_sort")
        explanation = st.text_area("Explanation", placeholder="What does this function do?", height=100)
    with t_col2:
        code = st.text_area("Python code", placeholder="def bubble_sort(arr):\n    ...", height=150)

    teach_col1, teach_col2 = st.columns([1, 5])
    with teach_col1:
        if st.button("✅ Save", use_container_width=True):
            if fn_name and code and explanation:
                result = orch.teach(fn_name, code, explanation)
                st.session_state.taught_count += 1
                st.session_state.show_teach = False
                st.success(result)
                st.rerun()
            else:
                st.warning("Please fill in all three fields.")
    with teach_col2:
        st.markdown('<div class="btn-secondary">', unsafe_allow_html=True)
        if st.button("✕ Cancel", use_container_width=False):
            st.session_state.show_teach = False
            st.rerun()
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)
    st.divider()


# ── Chat History ──────────────────────────────────────────────────────────

def tag_html(tag: str) -> str:
    mapping = {
        "generate": "<span class='tag tag-generate'>⚙ Generate</span>",
        "explain":  "<span class='tag tag-explain'>📖 Explain</span>",
        "learn":    "<span class='tag tag-learn'>🤔 Unknown</span>",
        "memory":   "<span class='tag tag-memory'>💬 Memory</span>",
    }
    return mapping.get(tag, "")


if not st.session_state.messages:
    st.markdown("""
    <div class='empty-state'>
        <span class='big-icon'>⚡</span>
        <h3>Ready to generate</h3>
        <p>Ask me to write Python code, explain a concept,<br>or teach me something new via the sidebar.</p>
    </div>
    """, unsafe_allow_html=True)
else:
    chat_html = "<div class='chat-wrapper'>"
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            chat_html += f"""
            <div class='msg-pair-user'>
                <div class='bubble-user'>{msg['content']}</div>
                <div class='avatar avatar-user'>👤</div>
            </div>"""
        else:
            tag = tag_html(msg.get("tag", ""))
            content = msg["content"].replace("\n", "<br>")
            chat_html += f"""
            <div class='msg-pair-assistant'>
                <div class='avatar avatar-assistant'>⚡</div>
                <div>
                    {tag}
                    <div class='bubble-assistant'>{content}</div>
                </div>
            </div>"""
    chat_html += "</div>"
    st.markdown(chat_html, unsafe_allow_html=True)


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

    # Append user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.session_state.turn_count += 1

    with st.spinner("⚡ Generating..."):
        try:
            response = orch.chat(prompt)

            # Detect tag from response content
            tag = "memory"
            lower = response.lower()
            if "```python" in lower or "def " in lower:
                tag = "generate"
            elif "🤔" in response or "don't know" in lower:
                tag = "learn"
            elif "explain" in prompt.lower() or "what is" in prompt.lower() or "how does" in prompt.lower():
                tag = "explain"

            st.session_state.messages.append({
                "role": "assistant",
                "content": response,
                "tag": tag,
            })
        except Exception as e:
            st.session_state.messages.append({
                "role": "assistant",
                "content": f"❌ Error: {str(e)}",
                "tag": "memory",
            })

    st.rerun()