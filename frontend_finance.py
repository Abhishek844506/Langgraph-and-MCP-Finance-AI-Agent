import streamlit as st
import asyncio
from backend_finance import workflow
import time

st.set_page_config(
    page_title="Finance Advisor AI Agent",
    page_icon="💰",
    layout="centered"
)

st.title("💰 Finance Advisor AI Agent")
st.caption(
    "Supported Workflows: Stock Analysis 📈 | Market News 📰 | SIP Calculator 💰"
)

# Session State
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User Input
user_input = st.chat_input(
    "Ask about stocks, SIP calculations or market news..."
)

if user_input:

    # Display User Message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.write(user_input)

    # Assistant Response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            result = asyncio.run(
                workflow.ainvoke(
                    {
                        "query": user_input
                    }
                )
            )

            response = result["response"]

            st.markdown(response)

    # Save Assistant Response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )