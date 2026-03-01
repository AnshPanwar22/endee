from sentence_transformers import SentenceTransformer
import numpy as np

# Simulated Endee client interface
class EndeeVectorDB:
    def __init__(self):
        self.vectors = []
        self.metadata = []

    def add(self, vector, text):
        self.vectors.append(vector)
        self.metadata.append(text)

    def query(self, query_vector, top_k=3):
        similarities = []
        for vec in self.vectors:
            sim = np.dot(vec, query_vector) / (
                np.linalg.norm(vec) * np.linalg.norm(query_vector)
            )
            similarities.append(sim)

        top_indices = np.argsort(similarities)[-top_k:][::-1]
        return [self.metadata[i] for i in top_indices]


model = SentenceTransformer("all-MiniLM-L6-v2")
db = EndeeVectorDB()

def ingest_document(text):
    chunks = text.split(".")
    for chunk in chunks:
        if chunk.strip():
            embedding = model.encode(chunk)
            db.add(embedding, chunk)

if __name__ == "__main__":
    sample_text = """
    Artificial Intelligence is transforming healthcare.
    Machine learning improves financial predictions.
    AI enhances education systems.
    """
    ingest_document(sample_text)
    print("Document ingested successfully.")