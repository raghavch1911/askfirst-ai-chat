import requests
import streamlit as st

API_URL = "https://askfirst-ai-chat-4u9b.onrender.com"

st.set_page_config(
    page_title="AskFirst AI",
    page_icon="🤖",
    layout="wide"
)

# Header
st.markdown("""
# 🤖 AskFirst AI

### Persistent Memory Chat Assistant
Powered by FastAPI + Groq + SQLite
""")

# Session State
if "current_thread" not in st.session_state:
    st.session_state.current_thread = None

# -------------------------
# SIDEBAR
# -------------------------

st.sidebar.title("💬 Chats")

if st.sidebar.button("➕ New Chat", use_container_width=True):

    response = requests.post(
        f"{API_URL}/thread"
    )

    thread = response.json()

    st.session_state.current_thread = thread["id"]

    st.rerun()

st.sidebar.divider()

try:
    threads = requests.get(
        f"{API_URL}/threads"
    ).json()

except Exception:
    threads = []

for thread in reversed(threads):

    if st.sidebar.button(
        f"📝 {thread['title']}",
        key=f"thread_{thread['id']}",
        use_container_width=True
    ):
        st.session_state.current_thread = thread["id"]
        st.rerun()

st.sidebar.divider()

st.sidebar.info(
    "Create multiple chats and switch between them.\n\n"
    "The assistant remembers important information across threads."
)

# -------------------------
# MAIN CHAT AREA
# -------------------------

if st.session_state.current_thread:

    st.caption(
        f"Current Chat ID: {st.session_state.current_thread}"
    )

    try:

        messages = requests.get(
            f"{API_URL}/thread/{st.session_state.current_thread}"
        ).json()

    except Exception:

        messages = []

    for msg in messages:

        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    prompt = st.chat_input(
        "Type your message..."
    )

    if prompt:

        with st.spinner("Thinking..."):

            response = requests.post(
                f"{API_URL}/chat",
                json={
                    "thread_id": st.session_state.current_thread,
                    "message": prompt
                }
            )

        st.rerun()

else:

    st.markdown("---")

    st.info(
        "👈 Create a new chat from the sidebar to begin."
    )

    st.markdown("""
### Features

✅ Multiple Chat Threads

✅ Persistent Conversation History

✅ Universal Memory Across Threads

✅ FastAPI Backend

✅ SQLite Database

✅ Groq LLM Integration

✅ Streamlit Frontend
""")