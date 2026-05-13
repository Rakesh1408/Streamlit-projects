from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
import streamlit as st
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
llm=ChatGoogleGenerativeAI(model="gemini-2.5-flash")

if "messages" not in st.session_state:
    st.session_state.messages=[
        SystemMessage(content="You are a helpful assistant that gives information about astronauts")
    ]

st.title("Astrounat Chatbot ")

if "messages" not in st.session_state:
    st.session_state.messages=[
        SystemMessage(content="You are a astronauts")
    ]
for message in st.session_state.messages:
    if isinstance(message, HumanMessage):
        with st.chat_message("user"):
            st.markdown(message.content)
    elif isinstance(message, AIMessage):
        with st.chat_message("assistant"):
            st.markdown(message.content)
prompt=st.chat_input("Enter your prompt here...")
if prompt:
  with st.chat_message("user"):
    st.markdown(prompt)
    st.session_state.messages.append(HumanMessage(content=prompt))
  with st.chat_message("assistant"):
    st.write(llm.invoke(prompt).content)
    st.session_state.messages.append(AIMessage(content=llm.invoke(prompt).content))