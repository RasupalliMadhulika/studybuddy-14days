
import json
from pathlib import Path

import streamlit as st

from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

from studybuddy.llm import get_llm
from studybuddy.chains import study_chain, make_flashcards, summarise_chain
from studybuddy.loaders import load_all
from studybuddy.document import read_document, summarize_document
from studybuddy.rag import create_vector_store, ask_question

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
uploaded_file = st.sidebar.file_uploader(
    "📂 Upload your study document",
    type=["pdf", "txt"]
)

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
# DOCUMENT SUMMARIZATION


if uploaded_file is not None:

    st.subheader("📄 Document Summarization")

    if st.button("Summarize Document"):

        try:
            with st.spinner("Reading and summarizing your document..."):

                document_text = read_document(uploaded_file)

                if document_text.strip():

                    summary = summarize_document(document_text)

                    st.session_state.summary = summary

                else:
                    st.warning("No readable text found.")

        except Exception as e:
            st.error(f"Error: {e}")

    # Display summary

    if "summary" in st.session_state:
        st.markdown("### 📝 Summary")
        st.write(st.session_state.summary)

# DAY 9: CHAT WITH YOUR DOCUMENTS

# DAY 11: ASK MY NOTES

st.divider()
st.subheader("📚 Ask My Notes")

st.write(
    "Ask questions from your study documents and get answers with source references."
)

if st.button("Build / Update Knowledge Base"):

    try:
        with st.spinner("Checking your study documents..."):
            create_vector_store()

        st.success("Knowledge base is ready!")

    except Exception as e:
        st.error(f"Error creating knowledge base: {e}")


document_question = st.text_input(
    "Ask a question about your notes",
    placeholder="Example: What is Artificial Intelligence?"
)

if st.button("Get Answer"):

    if document_question.strip():

        try:
            with st.spinner("Searching your notes..."):

                answer, sources = ask_question(
                    document_question.strip()
                )

            st.markdown("### Answer")
            st.write(answer)

            with st.expander("📚 View Sources"):

                seen_sources = set()

                for doc in sources:

                    source = doc.metadata.get(
                        "source", "Unknown source"
                    )

                    page = doc.metadata.get("page_label")

                    if page is None and doc.metadata.get("page") is not None:
                        page = int(doc.metadata["page"]) + 1

                    page_text = (
                        f"Page {page}"
                        if page is not None
                        else "Page not available"
                    )

                    source_name = source.replace("\\", "/").split("/")[-1]

                    key = (source_name, page_text)

                    if key not in seen_sources:
                        st.write(f"- **{source_name}** — {page_text}")
                        seen_sources.add(key)

        except Exception as e:
            st.error(f"Error: {e}")

    else:
        st.warning("Please enter a question.")

# DAY 8: SUMMARISE MY NOTES

st.subheader("📚 Summarise my notes")

if st.button("Summarise my notes"):

    try:
        with st.spinner("Loading and summarising your notes..."):

            documents = load_all("data")

            if not documents:
                st.warning("No PDF or TXT files found in data folder.")

            else:
                summaries = []

                for doc in documents:

                    summary = summarise_chain.invoke({
                        "text": doc.page_content
                    })

                    summaries.append({
                        "source": doc.metadata.get("source", "Unknown"),
                        "summary": summary
                    })

                st.session_state.notes_summaries = summaries

    except Exception as e:
        st.error(f"Error: {e}")


if "notes_summaries" in st.session_state:

    for item in st.session_state.notes_summaries:

        st.markdown(f"### 📄 {item['source']}")
        st.write(item["summary"])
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
