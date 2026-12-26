
# Day 06 - Chatbot Memory

## 1. Objective
Build a chatbot that remembers previous conversations using chat history and JSON file storage.

## 2. Concepts Learned
- Conversation history
- SystemMessage, HumanMessage and AIMessage
- Persistent memory using JSON
- Loading and saving conversation history
- Chat history trimming

## 3. Implementation
Created a StudyBuddy chatbot using LangChain.

Used memory.json to save conversation history so that information remains available after restarting the program.

Implemented history trimming to keep the system message and last 4 conversation messages.

## 4. Testing
- Tested chatbot conversation.
- Saved name and exam date.
- Restarted the program and checked memory.
- Tested favourite subject recall.
- Checked whether older information was forgotten after trimming.

## 5. Result
Successfully implemented chatbot memory using JSON storage and chat history trimming.
