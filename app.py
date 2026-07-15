from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

#creating my propts
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Please respond to the question asked."),
    ("user", "Question: {question}")
])

#streamlite tital
st.title("My Chatgpt")
input_text = st.text_input("what quetion do you have in mind")
#ollama gemma model 
llm = Ollama (model="gemma2:2b")
output_parser = StrOutputParser()
chain =prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({"question":input_text}))
