from fastapi import APIRouter, Request
from typing import Dict, Any

from services.chat_service import get_chat_response

router = APIRouter()

VERIFY_TOKEN = "roboking123"


@router.get("/")
async def verify_webhook(request: Request):
    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        return int(challenge)

    return {"message": "Verification Failed"}


@router.post("/")
async def receive_message(body: Dict[str, Any]):

    print("Received Body:")
    print(body)

    try:
        # Extract phone number
        phone_number = body["entry"][0]["changes"][0]["value"]["messages"][0]["from"]

        # Extract user message
        message = body["entry"][0]["changes"][0]["value"]["messages"][0]["text"]["body"]

        print("Phone Number:", phone_number)
        print("User Message:", message)

        # Generate chatbot response
        response = get_chat_response(
            phone_number=phone_number,
            question=message
        )

        print("Bot Reply:", response)

    except Exception as e:
        print("Error:", e)

    return {"status": "received"}