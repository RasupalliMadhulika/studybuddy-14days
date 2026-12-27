# StudyBuddy – 14 Days of AI Agents

A friendly AI-powered study assistant built using Python, LangChain, and Streamlit as part of my 14-Day AI Agents Challenge.

## About the Project

StudyBuddy helps students learn technical topics through simple explanations, interactive flashcards, and AI-powered conversations.

## Features

- **AI Chat:** Ask questions and get beginner-friendly answers.
- **Chat Memory:** Maintains recent conversation history.
- **Personal Memory:** Saves and recalls personal information such as exam dates, college names, and important facts.
- **Topic Explanation:** Explains technical topics in simple English.
- **Flashcard Generator:** Creates flashcards for revision.

## Technologies Used

- Python
- LangChain
- Groq LLM
- Streamlit
- Pydantic
- JSON

## Project Structure

```text
studybuddy-14days/
│
├── app.py
├── memory.json
├── personal_facts.json
├── requirements.txt
├── README.md
│
├── studybuddy/
│   ├── llm.py
│   ├── chains.py
│   └── schemas.py
│
└── daily/
```

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/RasupalliMadhulika/studybuddy-14days.git
```

2. Open the project folder.

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the Streamlit application:

```bash
streamlit run app.py
```

## Day 7 Achievement

Built a Streamlit web application integrating:

- Chat
- Explain
- Flashcards
- Persistent conversation memory
- Personal fact memory

## Challenge

14-Day AI Agents Challenge – Building StudyBuddy step by step.

## Author

Madhulika
