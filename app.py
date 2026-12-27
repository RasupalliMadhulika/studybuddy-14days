
import json
from pathlib import Path

import streamlit as st

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

from studybuddy.llm import get_llm
from studybuddy.chains import study_chain, make_flashcards


# PAGE CONFIGURATION

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="centered"
)

st.title("📚 StudyBuddy")
st.caption("Your personal AI study assistant")


# CHAT MEMORY AND PERSONAL MEMORY

memory_file = Path(__file__).with_name("memory.json")
facts_file = Path(__file__).with_name("personal_facts.json")

SYSTEM_MESSAGE = """
You are StudyBuddy, a friendly study helper for beginners.

You can answer questions about the user using the personal facts
provided below and the conversation history.

If a personal fact is not available, say you do not know.
Never invent personal information.
"""

# Load personal facts
if facts_file.exists():
    try:
        with open(facts_file, "r", encoding="utf-8") as file:
            personal_facts = json.load(file)
    except (json.JSONDecodeError, OSError):
        personal_facts = {}
else:
    personal_facts = {}

if "messages" not in st.session_state:

    if memory_file.exists():
        try:
            with open(memory_file, "r", encoding="utf-8") as file:
                st.session_state.messages = json.load(file)
        except (json.JSONDecodeError, OSError):
            st.session_state.messages = []
    else:
        st.session_state.messages = []

    st.session_state.messages = st.session_state.messages[-4:]

if "mode" not in st.session_state:
    st.session_state.mode = "Chat"


# SIDEBAR

st.sidebar.title("📚 StudyBuddy Menu")

topic = st.sidebar.text_input(
    "Enter your study topic",
    placeholder="Example: Artificial Intelligence"
)

if st.sidebar.button("💬 Chat", use_container_width=True):
    st.session_state.mode = "Chat"

col1, col2 = st.sidebar.columns(2)

with col1:
    explain_clicked = st.button("Explain", use_container_width=True)

with col2:
    flashcards_clicked = st.button("Flashcards", use_container_width=True)


# EXPLAIN MODE

if explain_clicked:

    if topic.strip():
        st.session_state.mode = "Explain"

        try:
            with st.spinner("Preparing explanation..."):
                result = study_chain.invoke({
                    "level": "beginner",
                    "topic": topic.strip()
                })
                st.session_state.explanation = result

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.sidebar.warning("Please enter a topic!")


# FLASHCARDS MODE

if flashcards_clicked:

    if topic.strip():
        st.session_state.mode = "Flashcards"

        try:
            with st.spinner("Creating flashcards..."):
                result = make_flashcards(topic.strip())
                st.session_state.flashcards = result

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.sidebar.warning("Please enter a topic!")


# DISPLAY EXPLAIN MODE

if st.session_state.mode == "Explain":

    st.subheader("📖 Topic Explanation")

    if "explanation" in st.session_state:
        st.markdown(st.session_state.explanation)
    else:
        st.info("Enter a topic and click Explain.")


# DISPLAY FLASHCARDS MODE

elif st.session_state.mode == "Flashcards":

    st.subheader("🗂️ Your Flashcards")

    if "flashcards" in st.session_state:

        result = st.session_state.flashcards
        st.write(f"Topic: **{result.topic}**")

        for i, card in enumerate(result.cards, start=1):
            with st.expander(f"Card {i}: {card.question}"):
                st.write("**Answer:**")
                st.write(card.answer)

    else:
        st.info("Enter a topic and click Flashcards.")


# CHAT MODE

elif st.session_state.mode == "Chat":

    st.subheader("💬 Chat with StudyBuddy")

    for message in st.session_state.messages:

        role = "user" if message["role"] == "human" else "assistant"

        with st.chat_message(role):
            st.write(message["content"])

    if prompt := st.chat_input("Ask me anything you are studying..."):

        with st.chat_message("user"):
            st.write(prompt)

        # Add personal facts to the system message
        facts_text = json.dumps(personal_facts, indent=2)

        system_prompt = (
            SYSTEM_MESSAGE
            + "\n\nPersonal facts about the user:\n"
            + facts_text
        )

        history = [
            SystemMessage(content=system_prompt)
        ]

        for message in st.session_state.messages:

            if message["role"] == "human":
                history.append(HumanMessage(content=message["content"]))

            elif message["role"] == "ai":
                history.append(AIMessage(content=message["content"]))

        history.append(HumanMessage(content=prompt))

        with st.chat_message("assistant"):

            with st.spinner("StudyBuddy is thinking..."):

                try:
                    reply = get_llm().invoke(history)
                    st.write(reply.content)

                    st.session_state.messages.extend([
                        {"role": "human", "content": prompt},
                        {"role": "ai", "content": reply.content}
                    ])

                    st.session_state.messages = (
                        st.session_state.messages[-4:]
                    )

                    with open(memory_file, "w", encoding="utf-8") as file:
                        json.dump(
                            st.session_state.messages,
                            file,
                            indent=4
                        )

                except Exception as e:
                    st.error(f"Something went wrong: {e}")


# PERSONAL MEMORY SECTION

st.sidebar.divider()
st.sidebar.subheader("🧠 Personal Memory")

fact_key = st.sidebar.selectbox(
    "What do you want StudyBuddy to remember?",
    ["name", "college", "course", "exam_date", "important_fact"]
)

fact_value = st.sidebar.text_input("Enter the information")

if st.sidebar.button("Save Memory"):

    if fact_value.strip():

        if fact_key == "important_fact":
            personal_facts.setdefault("important_facts", []).append(
                fact_value.strip()
            )
        else:
            personal_facts[fact_key] = fact_value.strip()

        with open(facts_file, "w", encoding="utf-8") as file:
            json.dump(personal_facts, file, indent=4)

        st.sidebar.success("Personal information saved!")

    else:
        st.sidebar.warning("Please enter information.")


st.sidebar.caption("StudyBuddy v0.1 | Built with Streamlit")
