import requests
import streamlit as st

def get_google_response(input_text):
    response=requests.post("http://localhost:8000/essay/invoke", 
    json={'input': {'topic': input_text}})

    if response.status_code != 200:
        return f"API error {response.status_code}: {response.text}"

    return response.json()['output']['content']


def get_ollama_response(input_text):
    response=requests.post("http://localhost:8000/poem/invoke",
     json={'input': {'topic': input_text}})

    if response.status_code != 200:
        return f"API error {response.status_code}: {response.text}"

    return response.json()['output']

#streamlit framework

st.title("LangChain demo with api")
input_text1 = st.text_input("write an essay on")
input_text2 = st.text_input("write a poem on ")

if input_text1:
    st.write(get_google_response(input_text1))

if input_text2:
    st.write(get_ollama_response(input_text2))

