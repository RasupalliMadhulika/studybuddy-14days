from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm
# Get the LLM
llm = get_llm()
# STEP 1: Explain Prompt

explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])
# Create Explain Chain
explain_chain = explain_prompt | llm | StrOutputParser()
# STEP 2: Study Prompt

points_prompt = ChatPromptTemplate.from_template(
    "Turn this into 3 short revision bullet points:\n\n{text}"
)
# Create Study Chain

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)
# Test Explain Chain

if __name__ == "__main__":

    result = explain_chain.invoke({
        "level": "school",
        "topic": "Artificial Intelligence"
    })

    print("\n--- EXPLAIN CHAIN ---")
    print(result)
    print("\n--- STUDY CHAIN (BATCH) ---")

    topics = [
        {"level": "college", "topic": "Tokens"},
        {"level": "college", "topic": "Temperature"},
        {"level": "college", "topic": "Context Window"}
    ]

    results = study_chain.batch(topics)

    for result in results:
        print(result)
        print("-------------------")