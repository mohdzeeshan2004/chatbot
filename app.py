import streamlit as st
import anthropic
import os

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Claude Chat",
    page_icon="✦",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');

/* Root theme */
:root {
    --bg:          #0f0f11;
    --surface:     #17171b;
    --surface2:    #1e1e24;
    --border:      #2a2a33;
    --accent:      #7c6dfa;
    --accent-soft: #7c6dfa22;
    --text:        #e8e8f0;
    --muted:       #6b6b7e;
    --user-bg:     #1e1c2e;
    --ai-bg:       #161619;
}

/* Global */
html, body, [data-testid="stAppViewContainer"] {
    background: var(--bg) !important;
    color: var(--text);
    font-family: 'Inter', sans-serif;
}

[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border);
}

/* Sidebar content */
section[data-testid="stSidebar"] .stMarkdown p {
    color: var(--muted);
    font-size: 0.82rem;
    line-height: 1.6;
}
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: var(--text) !important;
    font-weight: 600;
}

/* Main header */
.chat-header {
    text-align: center;
    padding: 2rem 0 1.5rem;
}
.chat-header .logo {
    font-size: 2.2rem;
    color: var(--accent);
    letter-spacing: -1px;
    font-weight: 300;
    line-height: 1;
    margin-bottom: 0.4rem;
}
.chat-header h1 {
    font-size: 1.4rem !important;
    font-weight: 600;
    color: var(--text) !important;
    margin: 0 !important;
    padding: 0 !important;
}
.chat-header p {
    color: var(--muted);
    font-size: 0.88rem;
    margin-top: 0.25rem;
}

/* Message bubbles */
.msg-row {
    display: flex;
    gap: 0.75rem;
    margin: 0.6rem 0;
    align-items: flex-start;
}
.msg-row.user  { flex-direction: row-reverse; }

.avatar {
    width: 32px; height: 32px;
    border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 0.75rem; font-weight: 600;
    flex-shrink: 0; margin-top: 2px;
}
.avatar.ai   { background: var(--accent); color: #fff; }
.avatar.user { background: var(--surface2); color: var(--accent); border: 1px solid var(--border); }

.bubble {
    max-width: 78%;
    padding: 0.7rem 1rem;
    border-radius: 16px;
    font-size: 0.92rem;
    line-height: 1.65;
    word-break: break-word;
}
.bubble.ai {
    background: var(--ai-bg);
    border: 1px solid var(--border);
    border-top-left-radius: 4px;
    color: var(--text);
}
.bubble.user {
    background: var(--user-bg);
    border: 1px solid #312d5a;
    border-top-right-radius: 4px;
    color: var(--text);
}

/* Code blocks inside messages */
.bubble code {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.82em;
    background: var(--surface2);
    padding: 0.15em 0.4em;
    border-radius: 4px;
    color: #a78bfa;
}
.bubble pre {
    background: var(--surface2) !important;
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 0.85rem 1rem;
    overflow-x: auto;
    margin: 0.5rem 0;
}
.bubble pre code { background: transparent; padding: 0; }

/* Thinking indicator */
.thinking {
    display: flex; gap: 5px; align-items: center;
    padding: 0.6rem 0;
}
.dot {
    width: 7px; height: 7px;
    background: var(--accent);
    border-radius: 50%;
    opacity: 0.4;
    animation: blink 1.2s infinite;
}
.dot:nth-child(2) { animation-delay: 0.2s; }
.dot:nth-child(3) { animation-delay: 0.4s; }
@keyframes blink { 0%,80%,100%{opacity:0.2} 40%{opacity:1} }

/* Input area */
[data-testid="stChatInput"] {
    border-top: 1px solid var(--border) !important;
    background: var(--surface) !important;
    padding: 0.75rem 1rem !important;
}
[data-testid="stChatInput"] textarea {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 12px !important;
    color: var(--text) !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.92rem !important;
}
[data-testid="stChatInput"] textarea:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px var(--accent-soft) !important;
}
[data-testid="stChatInputSubmitButton"] button {
    background: var(--accent) !important;
    border-radius: 8px !important;
}

/* Selectbox / sliders in sidebar */
.stSelectbox label, .stSlider label, .stTextArea label {
    color: var(--muted) !important;
    font-size: 0.82rem !important;
}
.stSelectbox > div > div {
    background: var(--surface2) !important;
    border-color: var(--border) !important;
    color: var(--text) !important;
}

/* Buttons */
.stButton > button {
    background: transparent;
    border: 1px solid var(--border);
    color: var(--muted);
    border-radius: 8px;
    font-size: 0.82rem;
    transition: all 0.15s;
}
.stButton > button:hover {
    border-color: var(--accent);
    color: var(--accent);
}

/* Divider */
hr { border-color: var(--border) !important; }

/* Hide Streamlit branding */
#MainMenu, footer { visibility: hidden; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ✦ Claude Chat")
    st.markdown("---")

    api_key = st.text_input(
        "Anthropic API Key",
        type="password",
        placeholder="sk-ant-...",
        help="Get your key at console.anthropic.com",
    )

    st.markdown("---")
    st.markdown("**Model**")
    model = st.selectbox(
        "Model",
        options=[
            "claude-sonnet-4-6",
            "claude-haiku-4-5-20251001",
        ],
        label_visibility="collapsed",
    )

    st.markdown("**System prompt**")
    system_prompt = st.text_area(
        "System prompt",
        value="You are Claude, a helpful, harmless, and honest AI assistant.",
        height=100,
        label_visibility="collapsed",
    )

    max_tokens = st.slider("Max tokens", 256, 4096, 1024, 128)

    st.markdown("---")
    if st.button("🗑  Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.markdown("---")
    st.markdown("""
<p>Built with <a href="https://streamlit.io" style="color:#7c6dfa">Streamlit</a> 
and the <a href="https://docs.anthropic.com" style="color:#7c6dfa">Anthropic API</a>.</p>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="chat-header">
  <div class="logo">✦</div>
  <h1>Claude Chat</h1>
  <p>Powered by Anthropic · Ask me anything</p>
</div>
""", unsafe_allow_html=True)

# ── Render existing messages ──────────────────────────────────────────────────
def render_message(role: str, content: str):
    if role == "user":
        st.markdown(f"""
<div class="msg-row user">
  <div class="avatar user">You</div>
  <div class="bubble user">{content}</div>
</div>""", unsafe_allow_html=True)
    else:
        st.markdown(f"""
<div class="msg-row ai">
  <div class="avatar ai">✦</div>
  <div class="bubble ai">{content}</div>
</div>""", unsafe_allow_html=True)

for msg in st.session_state.messages:
    render_message(msg["role"], msg["content"])

# ── Chat input ────────────────────────────────────────────────────────────────
if prompt := st.chat_input("Message Claude…"):
    if not api_key:
        st.warning("⚠️ Add your Anthropic API key in the sidebar to start chatting.", icon="🔑")
        st.stop()

    # Store & display user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    render_message("user", prompt)

    # Thinking indicator
    thinking_placeholder = st.empty()
    thinking_placeholder.markdown("""
<div class="msg-row ai">
  <div class="avatar ai">✦</div>
  <div class="bubble ai">
    <div class="thinking"><div class="dot"></div><div class="dot"></div><div class="dot"></div></div>
  </div>
</div>""", unsafe_allow_html=True)

    # Call Claude API
    try:
        client = anthropic.Anthropic(api_key=api_key)
        response = client.messages.create(
            model=model,
            max_tokens=max_tokens,
            system=system_prompt,
            messages=st.session_state.messages,
        )
        assistant_reply = response.content[0].text
    except anthropic.AuthenticationError:
        thinking_placeholder.empty()
        st.error("❌ Invalid API key. Check your key in the sidebar.")
        st.session_state.messages.pop()  # Remove the user message we just added
        st.stop()
    except anthropic.RateLimitError:
        thinking_placeholder.empty()
        st.error("⏳ Rate limit reached. Please wait a moment and try again.")
        st.session_state.messages.pop()
        st.stop()
    except Exception as e:
        thinking_placeholder.empty()
        st.error(f"❌ Error: {e}")
        st.session_state.messages.pop()
        st.stop()

    # Replace thinking indicator with actual response
    thinking_placeholder.empty()
    st.session_state.messages.append({"role": "assistant", "content": assistant_reply})
    render_message("assistant", assistant_reply)
