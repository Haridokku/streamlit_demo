import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st
# from langchain_core.globals import set_debug
# set_debug(True)

load_dotenv()

st.title("Google Generative AI Chatbot")

with st.sidebar:
    st.title("Provide Your Google API Key")
    GOOGLE_API_KEY = st.text_input("Google API Key", type="password")
if not GOOGLE_API_KEY:
    st.info("Please provide your Google API Key in the sidebar to use the chatbot.")
    st.stop()

llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash", api_key=GOOGLE_API_KEY)

question = st.text_input("Enter the question: ")

if question:
    response = llm.invoke(question)
    st.write(response.text)