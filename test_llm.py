

from studybuddy.llm import get_llm

model = get_llm()

response = model.invoke(
    "What is generative AI? Explain in simple words."
)

print(response.content)