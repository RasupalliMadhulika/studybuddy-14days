
from dotenv import load_dotenv
from langchain_groq import ChatGroq

def get_llm(temperature=0.3):
    load_dotenv()

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=temperature
    )

    return llm
