# Day 8 – Document Loading and Summarization

## 1. Stuff Summarization

- Loaded a Wikipedia page about Large Language Models using `WebBaseLoader`.
- Used the Stuff method to summarize the entire web page.
- The complete text was passed to the LLM in a single call.
- Generated a summary containing key concepts, applications, benefits, and challenges.

## 2. Map-Reduce Summarization

- Loaded a PDF document using `PyPDFLoader`.
- Divided the document text into smaller chunks.
- Summarized each chunk separately (Map).
- Combined the smaller summaries into one final summary (Reduce).
- Generated an organized summary with important headings and key points.

## 3. Comparison

| Feature | Stuff Method | Map-Reduce Method |
|---|---|---|
| Input | Entire text | Smaller chunks |
| LLM calls | One call | Multiple calls |
| Speed | Faster for short text | Usually slower |
| Long documents | Limited by context window | Suitable for long documents |
| Process | Direct summarization | Summarize and combine |

## 4. Conclusion

The Stuff method is simple and faster for short documents. The Map-Reduce method is useful for long documents because it processes smaller chunks and combines their summaries.

Both methods successfully generated summaries during this task.