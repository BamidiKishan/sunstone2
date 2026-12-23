from langchain_ollama import OllamaEmbeddings

embeddings_model = OllamaEmbeddings(
    model="nomic-embed-text"
)

print("Testing Ollama embeddings...")

vector = embeddings_model.embed_query(
    "What is artificial intelligence?"
)

print("Success!")
print("Vector dimensions:", len(vector))
print("First 5 values:", vector[:5])