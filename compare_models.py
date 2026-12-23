
import time
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

load_dotenv()

models = {
    "Groq Large": ChatGroq(model="openai/gpt-oss-120b"),
    "Groq Small": ChatGroq(model="openai/gpt-oss-20b"),
    "Ollama Local": ChatOllama(model="llama3.2")
}

prompts = [
    "What is generative AI? Explain in simple words.",
    "What is the difference between AI and ML? Give simple examples.",
    "Explain Python loops with a small example."
]

for name, model in models.items():
    print("\n==============================")
    print("MODEL:", name)
    print("==============================")

    for prompt in prompts:
        start = time.time()

        answer = model.invoke(prompt).content

        end = time.time()

        print("\nQuestion:", prompt)
        print("Time:", round(end - start, 2), "seconds")
        print("Answer:", answer)
