import streamlit as st
from groq import Groq
import os

st.set_page_config(page_title="AI Chatbot", layout="wide")

# Load API Key from Render Environment Variable
groq_api_key = os.getenv("GROQ_API_KEY")

client = Groq(api_key=groq_api_key)

st.title("AI Chatbot 🤖")


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Display chat messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])


# Input box
user_input = st.chat_input("پیامت را وارد کن...")

if user_input:
    # Add user message to chat
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Display user message
    with st.chat_message("user"):
        st.write(user_input)

    try:
        # Create response with new Groq SDK syntax
        response = client.chat.completions.create(
            messages=st.session_state.messages,
            model="llama-3.1-8b-instant"
        )

        bot_message = response.choices[0].message.content

        # Add bot message to chat history
        st.session_state.messages.append(
            {"role": "assistant", "content": bot_message})

        # Display bot message
        with st.chat_message("assistant"):
            st.write(bot_message)

    except Exception as e:
        st.error(f"Error: {e}")
