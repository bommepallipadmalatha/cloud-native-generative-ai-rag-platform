# Cloud-Native Generative AI RAG Platform

An AI-powered document question-answering platform built using Python, FastAPI, Retrieval-Augmented Generation (RAG), FAISS, Sentence Transformers, and Ollama.

## Overview

The Cloud-Native Generative AI RAG Platform allows users to upload PDF documents and ask questions about their content using Generative AI.

The application extracts text from uploaded documents, divides it into smaller chunks, generates vector embeddings, retrieves relevant information, and uses a Large Language Model (LLM) to generate context-aware answers.

The goal is to build a practical, scalable AI application using modern Generative AI and cloud-native technologies.

## Key Features

- PDF document upload and text extraction
- Intelligent text chunking
- Text embedding generation using Sentence Transformers
- Vector similarity search using FAISS
- Relevant document retrieval
- AI-generated answers using Ollama
- REST API development using FastAPI
- Interactive API testing using Swagger UI
- Document-specific retrieval using document IDs (multi-document support under validation)

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | FastAPI |
| API Server | Uvicorn |
| Generative AI | Ollama, Llama 3 |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| PDF Processing | PyPDF |
| Data Validation | Pydantic |
| HTTP Requests | Requests |
| Version Control | Git and GitHub |

## Project Architecture

1. **Document Upload:** Users upload PDF documents through the API.
2. **Text Extraction:** PyPDF extracts text from PDF files.
3. **Text Chunking:** Extracted text is divided into smaller chunks.
4. **Embedding Generation:** Sentence Transformers converts text chunks into numerical vectors.
5. **Vector Storage:** FAISS stores the generated embeddings.
6. **Information Retrieval:** The retriever finds relevant document chunks based on the user's question.
7. **Answer Generation:** Ollama uses the retrieved context to generate an answer.
8. **API Response:** FastAPI returns the generated answer and relevant source content.

## Project Structure

```text
cloud-native-generative-ai-rag-platform/
│
├── backend/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── schemas.py
│   ├── document_processor.py
│   ├── chunking.py
│   ├── embedding.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── llm_service.py
│
├── ai_engine/
├── database/
├── docker/
├── frontend/
├── infrastructure/
├── tests/
├── sample_documents/
│
├── .github/
│   └── workflows/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/bommepallipadmalatha/cloud-native-generative-ai-rag-platform.git
```

### 2. Navigate to the Project Directory

```bash
cd cloud-native-generative-ai-rag-platform
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Install and Start Ollama

Install Ollama and download the Llama 3 model:

```bash
ollama pull llama3
```

Ensure Ollama is running locally before using the question-answering API.

### 7. Start the FastAPI Server

```bash
python -m uvicorn backend.main:app --reload
```

## API Documentation

After starting the application, open:

**Swagger UI:**

http://127.0.0.1:8000/docs

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Application welcome message |
| GET | `/health` | Health check |
| POST | `/upload` | Upload a PDF document |
| POST | `/ask` | Ask questions about uploaded documents |

### Example Question Request

```json
{
  "question": "How many annual leave days do employees receive?",
  "document_id": null
}
```

The API returns an AI-generated answer along with relevant source content.

## Example Use Case

**Input Question:**

How many annual leave days do employees receive?

**Retrieved Document Information:**

Annual Leave: 18 days per calendar year.

**Generated Answer:**

According to the document, employees receive 18 days of annual leave per calendar year.

## Learning Outcomes

Through this project, I am developing practical skills in:

- Python backend development
- Generative AI and Large Language Models
- Retrieval-Augmented Generation (RAG)
- Natural Language Processing
- Text embeddings and semantic search
- Vector databases
- REST API development
- Git and GitHub

## Future Enhancements

- React-based user interface
- Persistent vector database
- Improved document processing and retrieval
- Docker containerization
- Cloud deployment
- CI/CD automation using GitHub Actions
- Authentication and document management
- Automated testing and monitoring

## Author

**Sri Harika Padma Latha Bommepalli**

GitHub: https://github.com/bommepallipadmalatha

LinkedIn: https://www.linkedin.com/in/bommepalli-sri-harika-padmalatha/

---

*This project is being developed as a hands-on learning and portfolio project focused on Generative AI, RAG systems, Python, and cloud-native application development.*
