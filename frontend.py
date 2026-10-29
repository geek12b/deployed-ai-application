
import os

import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://localhost:8000").rstrip("/")

st.set_page_config(
    page_title="Nexus AI | Intelligent Workspace",
    page_icon="✳️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------- Visual design ----------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

    :root {
        --bg: #0b1020;
        --panel: #11182b;
        --border: #27324a;
        --muted: #97a6c2;
        --accent: #8b7cff;
        --cyan: #63e6e2;
    }

    .stApp {
        background:
            radial-gradient(ellipse at 75% 0%, rgba(94, 75, 210, 0.13), transparent 40%),
            #0b1020;
        color: #eef2ff;
        font-family: 'DM Sans', sans-serif;
    }

    h1, h2, h3, .brand {
        font-family: 'Space Grotesk', sans-serif !important;
        letter-spacing: -0.5px;
    }

    [data-testid="stSidebar"] {
        background: #0e1527;
        border-right: 1px solid #27324a;
    }

    [data-testid="stSidebar"] > div:first-child {
        padding-top: 1.5rem;
    }

    .brand {
        font-size: 1.45rem;
        font-weight: 700;
        color: #f3f5ff;
        margin-bottom: 0.25rem;
    }

    .brand span { color: #9b8cff; }

    .muted {
        color: #97a6c2;
        font-size: 0.9rem;
    }

    .hero {
        padding: 1.5rem 0 1rem 0;
    }

    .eyebrow {
        color: #a89cff;
        font-size: 0.76rem;
        font-weight: 700;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 0.5rem;
    }

    .hero h1 {
        font-size: clamp(2rem, 4vw, 3.2rem);
        line-height: 1.12;
        margin: 0;
        color: #f3f5ff;
    }

    .hero p {
        color: #a5b2cc;
        font-size: 1rem;
        max-width: 680px;
        line-height: 1.7;
        margin-top: 0.8rem;
    }

    .panel {
        background: linear-gradient(135deg, rgba(24, 34, 59, 0.96),
            rgba(17, 24, 43, 0.96));
        border: 1px solid #293550;
        border-radius: 16px;
        padding: 1rem 1.1rem;
        min-height: 108px;
    }

    .panel-label {
        color: #97a6c2;
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 1px;
    }

    .panel-value {
        color: #f3f5ff;
        font-size: 1.1rem;
        font-weight: 700;
        margin-top: 0.55rem;
    }

    .panel-detail {
        color: #a5b2cc;
        font-size: 0.82rem;
        margin-top: 0.25rem;
    }

    .section-label {
        color: #a5b2cc;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 1.2px;
        text-transform: uppercase;
        margin: 1.25rem 0 0.6rem 0;
    }

    .stButton > button {
        border-radius: 10px;
        border: 1px solid #303c59;
        background: #151e33;
        color: #e8edff;
        min-height: 2.7rem;
        transition: all 0.15s ease;
    }

    .stButton > button:hover {
        border-color: #8b7cff;
        color: white;
        background: #202745;
    }

    .stChatMessage {
        background: rgba(20, 29, 49, 0.75);
        border: 1px solid #27324a;
        border-radius: 15px;
        padding: 1rem;
        margin-bottom: 0.8rem;
    }

    [data-testid="stChatInput"] {
        border-color: #3b4664;
    }

    [data-testid="stChatInput"] textarea {
        color: #f3f5ff;
    }

    [data-testid="stExpander"] {
        border: 1px solid #303c59;
        border-radius: 10px;
    }

    hr {
        border-color: #27324a;
    }

    .footer {
        color: #71809e;
        font-size: 0.78rem;
        text-align: center;
        padding: 1.5rem 0 0.5rem 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- Session state ----------
if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


def submit_example(prompt):
    st.session_state.pending_prompt = prompt


# ---------- Sidebar ----------
with st.sidebar:
    st.markdown(
        '<div class="brand">✳ <span>NEXUS</span> AI</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="muted">Your local intelligent workspace</div>',
        unsafe_allow_html=True,
    )
    st.divider()

    st.markdown("#### WORKSPACE")
    mode_label = st.radio(
        "Execution mode",
        ["Direct Chat", "Agent Mode"],
        help="Direct Chat calls the LLM. Agent Mode can also use Python tools and research retrieval.",
    )
    mode = "chat" if mode_label == "Direct Chat" else "agent"

    st.markdown("#### SYSTEM STATUS")
    try:
        health = requests.get(f"{API_URL}/health", timeout=2)
        api_online = health.ok
    except requests.RequestException:
        api_online = False

    if api_online:
        st.success("API connected", icon="🟢")
    else:
        st.error("API offline", icon="🔴")
        st.caption("Start FastAPI on port 8000.")

    st.caption(f"Backend: {API_URL}")

    st.divider()
    st.markdown("#### CAPABILITIES")
    st.markdown("🧠  **LLM inference**")
    st.markdown("🧮  **Calculator tool**")
    st.markdown("🕒  **Time lookup tool**")
    st.markdown("📚  **Research retrieval**")

    st.divider()
    if st.button("＋ New conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.caption("Powered by FastAPI · Streamlit · Ollama")


# ---------- Main workspace ----------
st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">AI ENGINEERING WORKSPACE</div>
        <h1>Think bigger.<br>Build smarter.</h1>
        <p>
            Explore ideas with a local language model, or let an AI agent
            reason through tasks using tools and scientific research retrieval.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Status cards
c1, c2, c3 = st.columns(3)

with c1:
    st.markdown(
        """
        <div class="panel">
            <div class="panel-label">Language model</div>
            <div class="panel-value">Qwen3 · 8B</div>
            <div class="panel-detail">Local inference through Ollama</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c2:
    st.markdown(
        f"""
        <div class="panel">
            <div class="panel-label">Current mode</div>
            <div class="panel-value">{mode_label}</div>
            <div class="panel-detail">{"LLM conversation" if mode == "chat" else "Tools + research retrieval"}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with c3:
    st.markdown(
        f"""
        <div class="panel">
            <div class="panel-label">Conversation</div>
            <div class="panel-value">{len(st.session_state.messages)} messages</div>
            <div class="panel-detail">History kept in this session</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# Quick-start prompts
if not st.session_state.messages:
    st.markdown(
        '<div class="section-label">START WITH AN EXAMPLE</div>',
        unsafe_allow_html=True,
    )

    if mode == "chat":
        examples = [
            ("💡 Explain an AI concept", "Explain RAG in simple terms with an example."),
            ("🧠 Explore AI systems", "What are the main components of a production AI application?"),
            ("✍️ Help me brainstorm", "Give me three practical ideas for using AI in scientific research."),
        ]
    else:
        examples = [
            ("🧮 Test the calculator", "Calculate 347 * 29"),
            ("📚 Search research", "Search the research papers for synthetic OCT-A vessel maps generated from fundus images."),
            ("🛠️ Combine tools", "Calculate 6000 / 3 and tell me the current time in San Francisco."),
        ]

    cols = st.columns(3)
    for col, (label, prompt_text) in zip(cols, examples):
        with col:
            st.button(
                label,
                key=f"example_{mode}_{label}",
                use_container_width=True,
                on_click=submit_example,
                args=(prompt_text,),
            )

# Conversation history
st.markdown(
    '<div class="section-label">CONVERSATION</div>',
    unsafe_allow_html=True,
)

for item in st.session_state.messages:
    with st.chat_message(item["role"]):
        st.markdown(item["content"])

        if item.get("trace"):
            with st.expander("🔎 View agent execution trace"):
                st.json(item["trace"])

# Input
typed_prompt = st.chat_input("Ask anything or describe a task...")
prompt = st.session_state.pending_prompt or typed_prompt
st.session_state.pending_prompt = None

if prompt:
    st.session_state.messages.append(
        {"role": "user", "content": prompt, "mode": mode}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner(
            "Thinking with Qwen3..." if mode == "chat"
            else "Agent is working through your task..."
        ):
            try:
                response = requests.post(
                    f"{API_URL}/chat",
                    json={"message": prompt, "mode": mode},
                    timeout=180,
                )
                response.raise_for_status()
                result = response.json()

                reply = result.get("reply", "The API returned no reply.")
                trace = result.get("trace", [])

                st.markdown(reply)

                if trace:
                    with st.expander("🔎 View agent execution trace"):
                        st.json(trace)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": reply,
                        "trace": trace,
                        "mode": mode,
                    }
                )

            except requests.RequestException as error:
                st.error(
                    f"Could not reach the AI backend: {error}. "
                    "Verify that FastAPI and Ollama are running."
                )

            except (ValueError, KeyError) as error:
                st.error(f"Could not process the API response: {error}")

    st.rerun()

st.markdown(
    '<div class="footer">NEXUS AI · Local-first intelligence · Built with FastAPI and Streamlit</div>',
    unsafe_allow_html=True,
)

