from utils.document_loader import load_documents
from utils.text_splitter import split_documents
from utils.retriever import get_retriever

docs = load_documents("documents/sample.txt")

chunks = split_documents(docs)

retriever = get_retriever(chunks)

results = retriever.invoke("What is RAG?")

print("=" * 50)

for doc in results:
    print(doc.page_content)
    print("-" * 50)