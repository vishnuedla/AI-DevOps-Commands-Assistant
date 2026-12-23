import streamlit as st
import requests
import json
st.title("Welcome AI assistant Devops chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


st.chat_message("assistant")
st.write("Enter your query")


if ask := st.chat_input("ask Devops related queries"):
    with st.chat_message("user"):
     st.markdown(ask)
    response = requests.post(
    "http://localhost:8000/ask",
    json={"prompt": ask}
   )

st.session_state.messages.append({"role": "user", "content": ask})



response = requests.get(
    "http://localhost:8000/get",
    timeout=120)
llm_response = response.json().get("response")

explain = llm_response ["explain"]
example = llm_response["example"]
command = llm_response["command"]

final_output_prompt = f"{explain}\n\nKindly find example: {example}\n\nSample Command: {command}"

with st.chat_message("assistant"):
    response = st.write(final_output_prompt)
# Add assistant response to chat history
st.session_state.messages.append({"role": "assistant", "content": response})






