from rag.rag_chain import ask_rag

question = "What is RAG?"

answer = ask_rag(question)

print("=" * 50)
print("Question:", question)
print("Answer:")
print(answer)