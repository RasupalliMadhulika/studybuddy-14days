
import json
from pathlib import Path

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)
from studybuddy.llm import get_llm

llm = get_llm()

memory_file = Path(__file__).with_name("memory.json")

history = [
    SystemMessage(
        content="You are StudyBuddy, a friendly study helper for beginners."
    )
]

# Load previous conversation
if memory_file.exists():
    with open(memory_file, "r", encoding="utf-8") as file:
        saved_history = json.load(file)

    for message in saved_history:
        if message["role"] == "human":
            history.append(HumanMessage(content=message["content"]))
        elif message["role"] == "ai":
            history.append(AIMessage(content=message["content"]))

# Keep system message and last 4 messages
history = [history[0]] + history[-4:]

print("StudyBuddy Chat")
print("Type 'exit' to stop.")

while True:
    text = input("You: ")

    if text.lower() in {"quit", "exit"}:
        break

    history.append(HumanMessage(content=text))

    reply = llm.invoke(history)

    history.append(reply)

    # Keep system message and last 4 messages
    history = [history[0]] + history[-4:]

    print("StudyBuddy:", reply.content)

    # Save conversation
    saved_history = []

    for message in history[1:]:
        if isinstance(message, HumanMessage):
            saved_history.append({
                "role": "human",
                "content": message.content
            })
        elif isinstance(message, AIMessage):
            saved_history.append({
                "role": "ai",
                "content": message.content
            })

    with open(memory_file, "w", encoding="utf-8") as file:
        json.dump(saved_history, file, indent=4)
