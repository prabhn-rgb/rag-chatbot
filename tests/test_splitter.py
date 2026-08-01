from utils.document_loader import load_documents
from utils.text_splitter import split_documents

docs = load_documents("documents/sample.txt")

chunks = split_documents(docs)

print("Total Chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print("=" * 40)
    print(f"Chunk {i+1}")
    print(chunk.page_content)