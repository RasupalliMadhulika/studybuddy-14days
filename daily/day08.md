# Day 8 - Document Loading and Summarization

## 1. Document Loading
- Loaded PDF and TXT documents.
- Used PyPDFLoader and TextLoader.
- Extracted text from documents successfully.

## 2. Stuff Summarization
- Loaded a Wikipedia page about Large Language Models using WebBaseLoader.
- Summarized the complete page in a single LLM call.
- Generated summaries with key concepts, applications, benefits, and challenges.

## 3. Map-Reduce Summarization
- Loaded PDF documents using PyPDFLoader.
- Split document text into smaller chunks.
- Summarized each chunk separately (Map).
- Combined the summaries into one final summary (Reduce).

## 4. Streamlit Integration
- Integrated document summarization into the StudyBuddy application.
- Added PDF and TXT upload functionality.
- Tested TXT and PDF summarization.
- Added an option to summarize multiple notes from the data folder.
- Displayed generated summaries in Streamlit.

## 5. Comparison

| Feature | Stuff Method | Map-Reduce Method |
|---|---|---|
| Input | Entire text | Smaller chunks |
| LLM calls | One call | Multiple calls |
| Speed | Faster for short text | Usually slower |
| Long documents | Limited by context window | Suitable for long documents |
| Process | Direct summarization | Summarize and combine |

## 6. Conclusion
Successfully implemented document loading and summarization using LangChain. Tested Stuff and Map-Reduce methods and integrated document summarization into the StudyBuddy Streamlit application.
