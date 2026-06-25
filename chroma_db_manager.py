import chromadb
from sentence_transformers import SentenceTransformer
from datetime import datetime

# Chroma client
client = chromadb.PersistentClient(path="./jarvis_memory")

# Collection
collection = client.get_or_create_collection("memory")

# Embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Memory text
text = "I want to become an AI engineer"

# Convert to embedding
embedding = model.encode(text).tolist()

# Store memory
collection.add(
    documents=[text],
    embeddings=[embedding],
    ids=["1"],
    metadatas=[{
        "type": "career_goal",
        "time": str(datetime.now())
    }]
)

# Query
query = "What career does the user want?"

query_embedding = model.encode(query).tolist()

results = collection.query(
    query_embeddings=[query_embedding],
    n_results=1
)

print(results)