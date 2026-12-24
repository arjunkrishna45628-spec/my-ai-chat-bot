import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env
load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("API key not found. Check your .env file.")
    st.stop()

# Initialize Groq
client = Groq(api_key=api_key)

# Main page
st.title("🤖 My AI Chatbot")
st.write("Powered by Groq")

# Sidebar
personality = st.sidebar.selectbox(
    "Choose AI Personality",
    ["Friendly", "Teacher", "Professional", "Funny", "Creative"]
)

# Create chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Clear chat
if st.sidebar.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Get user input
question = st.chat_input("Ask me anything...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    # Add personality and conversation history
    messages = [
        {
            "role": "system",
            "content": f"You are a {personality} AI assistant."
        }
    ] + st.session_state.messages

    try:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=messages
                )

                answer = response.choices[0].message.content

            st.markdown(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

    except Exception as e:
        st.error(f"Something went wrong: {e}")
        st.session_state.messages.pop()