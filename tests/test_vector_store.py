from utils.document_loader import load_documents
from utils.text_splitter import split_documents
from utils.vector_store import create_vector_store

docs = load_documents("documents/sample.txt")

chunks = split_documents(docs)

vector_store = create_vector_store(chunks)

print("Vector DB created successfully!")
print("Total Chunks Stored:", vector_store._collection.count())