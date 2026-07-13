import os

import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langserve import add_routes

load_dotenv()

if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("GOOGLE_API_KEY is not set. Add it to your .env file.")

app = FastAPI(
    title="LangChain server",
    version="1.0",
    description="A simple API server",
)

google_model = ChatGoogleGenerativeAI(model="gemini-2.0-flash", temperature=0)
ollama_model = OllamaLLM(model="llama2")

prompt_essay = ChatPromptTemplate.from_template(
    "Write me an essay about {topic} with 100 words."
)
prompt_poem = ChatPromptTemplate.from_template(
    "Write me a poem about {topic} with 100 words."
)

add_routes(app, google_model, path="/google_genai")
add_routes(app, prompt_essay | google_model, path="/essay")
add_routes(app, prompt_poem | ollama_model, path="/poem")

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)



