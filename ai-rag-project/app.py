from ingest import ingest_document
from rag_pipeline import generate_answer

if __name__ == "__main__":
    sample_text = """
    Artificial Intelligence is transforming healthcare.
    Machine learning improves financial predictions.
    AI enhances education systems.
    """
    ingest_document(sample_text)

    while True:
        question = input("Ask a question: ")

        if not question.endswith("?"):
            print("Please ask a meaningful question ending with '?'\n")
            continue

        answer = generate_answer(question)
        print(answer)