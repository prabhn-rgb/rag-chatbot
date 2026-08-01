from models.embeddings import embeddings

text = "FastAPI is a modern Python framework."

vector = embeddings.embed_query(text)

print("Vector Length:", len(vector))
print(vector[:10])