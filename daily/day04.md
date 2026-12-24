
# Day 04 - Prompt Templates and First Chain

## What I Learned

1. Prompt Templates:
   Learned how to create prompts using variables like {topic} and {level}.

2. LCEL:
   Learned how to connect different components using the pipe (|) operator.

3. Output Parser:
   Used StrOutputParser to convert AI responses into plain text.

4. Batch Processing:
   Learned how to process multiple inputs using .batch().

## Challenge Completed

Built two AI chains:

- explain_chain: Explains a topic at a selected learning level.
- study_chain: Converts the explanation into three revision points.

## Topics Tested

1. Tokens
2. Temperature
3. Context Window

## Workflow vs Agent

A workflow follows predefined steps designed by the developer, whereas an agent decides its own steps to achieve a goal.

## Project Task

Created studybuddy/chains.py with explain_chain and study_chain.

## Status

Day 4 completed successfully.
