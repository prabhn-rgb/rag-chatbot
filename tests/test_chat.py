from services.chat_service import get_chat_response

print("=" * 50)
print("WhatsApp RAG Chatbot")
print("Type 'exit' to quit")
print("=" * 50)

while True:
    question = input("\nYou: ")

    if question.lower() == "exit":
        print("Goodbye!")
        break

    answer = get_chat_response(question)

    print("\nBot:", answer)