from fastapi import APIRouter
from app.schemas import ChatRequest
from services.chat_service import get_chat_response

router = APIRouter()


@router.post("/")
def chat(request: ChatRequest):

    answer = get_chat_response(
    phone_number="919999999999",
    question=request.question
)

    return {
        "question": request.question,
        "answer": answer
    }