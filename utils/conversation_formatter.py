from database.models import Message


def format_conversation(messages: list[Message]) -> str:
    """
    Convert recent chat history into a string that can be
    passed to the LLM.
    """

    if not messages:
        return ""

    # Show oldest message first
    messages = list(reversed(messages))

    history = []

    for msg in messages:

        if msg.direction == "incoming":
            history.append(f"User: {msg.message_text}")

        else:
            history.append(f"Assistant: {msg.message_text}")

    return "\n".join(history)