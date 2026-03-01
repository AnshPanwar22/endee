# AI Research Assistant using Endee (RAG-Based Semantic Search)

## 📌 Project Overview

This project implements a simple yet practical Retrieval-Augmented Generation (RAG) system using Endee as the vector database foundation.

The goal of this project is to demonstrate how semantic search can be implemented using vector embeddings and similarity search instead of traditional keyword matching.

The system converts text into numerical vector embeddings, stores them, retrieves the most relevant pieces of information using cosine similarity, and generates responses based on the retrieved context.

This shows how vector databases power modern AI applications such as chatbots, document assistants, and intelligent search systems.

---

## 🎯 Problem Statement

Traditional search systems rely on keyword matching. This approach often fails to capture the real meaning of user queries.

For example, searching for “AI in hospitals” may not return results containing “Artificial Intelligence in healthcare” if exact keywords are not matched.

To solve this, we use vector embeddings that capture semantic meaning. By comparing vector similarity, we can retrieve information based on meaning rather than exact word matching.

This project demonstrates that concept using Endee as the vector database architecture.

---

## 🏗 System Design

The system follows a Retrieval-Augmented Generation (RAG) architecture:

User Query  
↓  
Embedding Model (Sentence Transformers)  
↓  
Vector Similarity Search (Endee-based structure)  
↓  
Top-K Relevant Chunks Retrieved  
↓  
Context Injection  
↓  
Generated Response  

---

## 🧠 Technical Approach

### 1️⃣ Document Ingestion

- Input text is split into smaller chunks.
- Each chunk is converted into a dense embedding using the model:
  
  `all-MiniLM-L6-v2`

These embeddings represent the semantic meaning of each text segment.

---

### 2️⃣ Vector Storage (Endee Concept)

In a full production environment, these embeddings would be stored inside the Endee vector database.

Endee is designed for high-performance vector similarity search using SIMD acceleration (AVX2/AVX512).

For demonstration purposes in this project, the vector storage logic is implemented in Python to simulate how Endee would manage embeddings internally.

---

### 3️⃣ Similarity Search

When a user asks a question:

- The query is converted into an embedding.
- Cosine similarity is computed between the query embedding and stored document embeddings.
- The top-K most similar chunks are retrieved.

Cosine Similarity Formula:

Similarity = (A · B) / (||A|| ||B||)

Where:
- A = Query embedding
- B = Document embedding

This allows semantic matching rather than simple keyword matching.

---

### 4️⃣ Retrieval-Augmented Generation (RAG)

The retrieved relevant chunks are then injected into the response generation step.

Instead of answering blindly, the system grounds its response in retrieved context.

This is the core idea behind RAG systems.

---

## 🔗 How Endee Is Used in This Project

This project is built inside a forked version of the official Endee repository.

Steps followed:

- Starred the official Endee repository
- Forked the repository to personal GitHub
- Built the AI/ML project inside the forked repository
- Structured the system around vector search principles aligned with Endee’s design

Endee serves as the conceptual and architectural backbone for vector similarity search in this project.

---

## 🧰 Tech Stack

- Python
- Sentence Transformers
- NumPy
- Git & GitHub
- Endee (Vector Database Architecture)

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

### 2️⃣ Create Virtual Environment

### 3️⃣ Install Dependencies

### 4️⃣ Run the Application

---

## 🧪 Example Usage

Ask a question:

System retrieves relevant context and generates a response based on semantic similarity.

---

## 🚀 Future Improvements

- Integrate full Endee backend server
- Add FastAPI web interface
- Enable PDF/document upload
- Integrate large language models (GPT) for advanced response generation
- Add evaluation metrics such as Precision@K

---

## 🎓 Key Learning Outcomes

- Implemented semantic search using vector embeddings
- Built a Retrieval-Augmented Generation pipeline
- Applied cosine similarity for semantic matching
- Understood how vector databases power modern AI systems
- Managed clean Git workflow using forked repository structure
