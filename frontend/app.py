import streamlit as st
import requests
st.title("Welcome AI assistant Devops chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


if ask := st.chat_input("What is up?"):
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(ask)

st.session_state.messages.append({"role": "user", "content": ask})

response = requests.post(
    "http://localhost:8000/ask",
    json={"prompt": ask},
)

print(response.status_code)
print(response.text)
