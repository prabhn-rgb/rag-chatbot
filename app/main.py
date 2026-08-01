import logging

from fastapi import FastAPI
from routes.chat import router as chat_router
from routes.webhook import router as webhook_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

app = FastAPI(
    title="WhatsApp RAG Chatbot",
    version="1.0.0",
    description="RAG-powered WhatsApp chatbot using LangChain and Groq."
)

app.include_router(chat_router, prefix="/chat", tags=["Chat"])
app.include_router(webhook_router, prefix="/webhook", tags=["Webhook"])


@app.get("/")
def home():
    return {"message": "Welcome to WhatsApp RAG Chatbot"}