from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import OllamaLLM
import streamlit as st
import os
#from pathlib import Path
from dotenv import load_dotenv

load_dotenv()
#load_dotenv(Path(__file__).resolve().parent.parent / ".env")

os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")
os.environ["LANGCHAIN_PROJECT"] = os.getenv("LANGCHAIN_PROJECT", "chatbot")

#prompt template

prompt_template = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that can answer questions about the user's input."),
    ("human", "Question: {question}")
])

#llm Ollama 2.0t

llm = OllamaLLM(model="llama2")
output_parser = StrOutputParser()
chain = prompt_template | llm | output_parser

#streamlit framework

st.title("LangChain Chatbot")
input_text = st.text_input("search topics")

if input_text:
    st.write(chain.invoke({"question": input_text}))
