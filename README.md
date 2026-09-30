# WhatsApp RAG Chatbot

A Retrieval-Augmented Generation (RAG) powered WhatsApp chatbot built using FastAPI, LangChain, ChromaDB, Hugging Face Embeddings, and Groq LLM.

## Features

- WhatsApp chatbot backend using FastAPI
- Retrieval-Augmented Generation (RAG)
- Chroma vector database
- Hugging Face embeddings
- Groq LLM integration
- Conversation history support
- Conversation summarization
- Intent detection
- Modular project architecture

## Tech Stack

- Python
- FastAPI
- LangChain
- ChromaDB
- Hugging Face Embeddings
- Groq
- SQLAlchemy
- PostgreSQL

## Project Structure

```
app/
├── main.py

database/
├── db.py
├── models.py

documents/

models/
├── embeddings.py
├── llm.py

rag/
├── rag_chain.py

repositories/

routes/

services/

utils/

requirements.txt
README.md
```

## Installation

1. Clone the repository

```bash
git clone <repository-url>
```

2. Create a virtual environment

```bash
python -m venv venv
```

3. Activate the virtual environment

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

4. Install dependencies

```bash
pip install -r requirements.txt
```

5. Create a `.env` file and configure the required environment variables.

6. Run the application

```bash
uvicorn app.main:app --reload
```

## Future Improvements

- Product search integration
- Order placement
- Order tracking
- WhatsApp Business API integration
- Multi-document support

## Author

Prabhnoor Singh
