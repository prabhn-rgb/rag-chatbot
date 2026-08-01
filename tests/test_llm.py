from models.llm import llm
from utils.prompts import chat_prompt

question = "Explain FastAPI in two lines."

prompt = chat_prompt.invoke(
    {
        "question": question
    }
)

response = llm.invoke(prompt)

print("=" * 50)
print("Question:", question)
print("Answer:")
print(response.content)