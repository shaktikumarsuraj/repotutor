import uuid
import streamlit as st
from src.agent_graph import build_agent_graph

st.set_page_config(page_title="RepoTutor", page_icon="🧠", layout="wide")
st.title("🧠 RepoTutor — Code Reviewer & Study Agent")


def extract_text(content) -> str:
    """Safely extract readable text from str or Responses-API list blocks."""
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return "\n".join(
            block.get("text", "")
            for block in content
            if isinstance(block, dict) and block.get("type") == "text"
        )
    return str(content)


# Session state setup
if "agent" not in st.session_state:
    st.session_state.agent = build_agent_graph()
if "thread_id" not in st.session_state:
    st.session_state.thread_id = str(uuid.uuid4())
if "history" not in st.session_state:
    st.session_state.history = []

# Sidebar controls
with st.sidebar:
    st.header("Controls")
    if st.button("New Conversation"):
        st.session_state.thread_id = str(uuid.uuid4())
        st.session_state.history = []
        st.rerun()
    st.caption(f"Thread ID: `{st.session_state.thread_id[:8]}...`")

# Render chat history
for role, text in st.session_state.history:
    with st.chat_message(role):
        st.markdown(text)

# User input
if prompt := st.chat_input("Ask about your repo, or paste Python code to review..."):
    st.session_state.history.append(("user", prompt))
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            config = {"configurable": {"thread_id": st.session_state.thread_id}}
            result = st.session_state.agent.invoke(
                {"messages": [("user", prompt)]}, config=config
            )
            reply = extract_text(result["messages"][-1].content)
            st.markdown(reply)

    st.session_state.history.append(("assistant", reply))