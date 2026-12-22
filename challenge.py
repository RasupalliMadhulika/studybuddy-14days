from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3
)

question = "Explain Machine Learning with a real-life example."

# 1. Patient Teacher
reply1 = llm.invoke([
    ("system", "You are a patient teacher for beginners."),
    ("human", question)
])

# 2. Strict Examiner
reply2 = llm.invoke([
    ("system", "You are a strict examiner. Give a formal answer."),
    ("human", question)
])

# 3. Cricket Friend
reply3 = llm.invoke([
    ("system", "You are a friendly cricket fan. Explain using cricket examples."),
    ("human", question)
])

print("\nPATIENT TEACHER:\n", reply1.content)
print("\nSTRICT EXAMINER:\n", reply2.content)
print("\nCRICKET FRIEND:\n", reply3.content)