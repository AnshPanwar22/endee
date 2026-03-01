from ingest import model, db
import numpy as np

def generate_answer(query):
    query_embedding = model.encode(query)
    results = db.query(query_embedding)

    context = "\n".join(results)

    answer = f"""
Retrieved Context:
{context}

Answer:
The retrieved information suggests that:
{context.split('.')[0]}.
"""
    return answer