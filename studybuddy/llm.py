
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

def get_llm(temperature=0.3):
    load_dotenv()

    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        llm = ChatGroq(
            model=os.getenv("GROQ_MODEL_LARGE", "openai/gpt-oss-120b"),
            temperature=temperature
        )

    elif provider == "ollama":
        llm = ChatOllama(
            model=os.getenv("OLLAMA_MODEL", "llama3.2"),
            temperature=temperature
        )

    else:
        raise ValueError("LLM_PROVIDER must be groq or ollama")

    return llm
