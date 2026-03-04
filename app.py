import streamlit as st

from core.state_manager import initialize_state
from core.conversation_flow import handle_stage

st.set_page_config(
    page_title="TalentScout AI",
    page_icon="🤖",
    layout="centered"
)

initialize_state()

st.title("TalentScout AI Hiring Assistant")

# -----------------------------------------------------
# Show greeting once
# -----------------------------------------------------

if "greeting_shown" not in st.session_state:
    st.session_state["greeting_shown"] = False

if not st.session_state["greeting_shown"]:
    response = handle_stage(
        st.session_state.get("stage", "greeting"),
        "",
        st.session_state
    )

    if response:
        st.session_state["messages"].append(
            {"role": "assistant", "content": response}
        )

    st.session_state["greeting_shown"] = True

# -----------------------------------------------------
# Display chat history
# -----------------------------------------------------

for message in st.session_state.get("messages", []):
    with st.chat_message(message["role"]):
        st.write(message["content"])

# -----------------------------------------------------
# Stop if completed
# -----------------------------------------------------

if st.session_state.get("completed", False):
    st.stop()

# -----------------------------------------------------
# Handle user input
# -----------------------------------------------------

user_input = st.chat_input("Type your response here")

if user_input:

    user_input = user_input.strip()

    # Add user message
    st.session_state["messages"].append(
        {"role": "user", "content": user_input}
    )

    # IMPORTANT: Always pass CURRENT stage
    current_stage = st.session_state.get("stage", "greeting")

    response = handle_stage(
        current_stage,
        user_input,
        st.session_state
    )

    # Ensure stage persists properly
    st.session_state["stage"] = st.session_state.get("stage", current_stage)

    if response:
        st.session_state["messages"].append(
            {"role": "assistant", "content": response}
        )

    st.rerun()