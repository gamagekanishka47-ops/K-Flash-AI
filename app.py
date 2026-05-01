import streamlit as st
from groq import Groq

# Page Setup (ChatGPT style)
st.set_page_config(page_title="K-Flash AI Pro", page_icon="⚡", layout="centered")

# Custom CSS for Dark Theme
st.markdown("""
    <style>
    .stApp { background-color: #121212; color: white; }
    </style>
    """, unsafe_allow_html=True)

st.title("⚡ K-Flash AI Pro")

# Sidebar for logo or settings
with st.sidebar:
    st.header("K-Flash Settings")
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.rerun()

# Initialize Groq Client
client = Groq(api_key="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")

# Chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Displaying chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Getting AI response
    with st.chat_message("assistant"):
        full_response = ""
        placeholder = st.empty()
        
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
            stream=True
        )
        
        for chunk in completion:
            full_response += (chunk.choices[0].delta.content or "")
            placeholder.markdown(full_response + "▌")
        
        placeholder.markdown(full_response)
        
    st.session_state.messages.append({"role": "assistant", "content": full_response})
