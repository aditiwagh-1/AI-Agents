import streamlit as st
from main import ask_agent

st.title("🍕 Pizza Restaurant AI Agent")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask about the pizza reviews..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Searching reviews and thinking..."):
            response = ask_agent(prompt)
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
