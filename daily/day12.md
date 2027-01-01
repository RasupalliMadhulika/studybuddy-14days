# Day 12 – Introduction to n8n and AI Workflow Automation

## What I learned

Today, I explored **n8n**, a visual workflow automation tool, and built an AI-powered StudyBuddy workflow.

### Concepts learned

- **Triggers:** Start a workflow when an event occurs or when manually executed.
- **Nodes:** Individual building blocks that perform specific tasks.
- **JSON Data Flow:** Nodes pass structured data in JSON format.
- **Expressions:** Dynamically access data using expressions like `{{ $json.title }}`.
- **HTTP Request:** Fetch information from external APIs.
- **Edit Fields:** Select and modify the data passed between nodes.
- **Basic LLM Chain:** Send information to an AI model and generate responses.

## Workflow built

Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain → Groq Chat Model

### What the workflow does

1. Starts manually.
2. Fetches Transformer architecture information from Wikipedia.
3. Extracts the title and summary.
4. Sends the information to Groq.
5. Generates exactly three beginner-friendly learning points.

## Comparison: Python vs n8n

- In Python, I write code to create and execute an LLM chain.
- In n8n, I connect visual nodes to build an automation workflow.

## Outcome

Successfully built and executed my first AI-powered visual automation workflow using n8n, Wikipedia API, and Groq.