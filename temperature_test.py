from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# Temperature 0
llm1 = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)

# Temperature 1
llm2 = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=1
)

question = "Write a short creative story about a robot."

reply1 = llm1.invoke(question)
reply2 = llm2.invoke(question)

print("\nTEMPERATURE 0:\n")
print(reply1.content)

print("\nTEMPERATURE 1:\n")
print(reply2.content)