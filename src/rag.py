import os
import chromadb
from sentence_transformers import SentenceTransformer

# Load once at startup
model = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.EphemeralClient()
collection = client.create_collection("music_knowledge")

def build_knowledge_base():
    """Load genre and mood text files into ChromaDB."""
    docs = []
    ids = []

    for filename in ["genres.txt", "moods.txt"]:
        path = os.path.join("data", filename)
        with open(path, "r") as f:
            entries = f.read().split("\n\n")
            for i, entry in enumerate(entries):
                if entry.strip():
                    docs.append(entry.strip())
                    ids.append(f"{filename}_{i}")

    embeddings = model.encode(docs).tolist()
    collection.add(documents=docs, embeddings=embeddings, ids=ids)
    print(f"Knowledge base built with {len(docs)} entries.")

def retrieve(query: str, top_k: int = 3) -> str:
    """Find the most relevant knowledge base entries for a user query."""
    query_embedding = model.encode([query]).tolist()
    results = collection.query(query_embeddings=query_embedding, n_results=top_k)
    docs = results["documents"][0]
    return "\n\n".join(docs)