
from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
import shutil
import uuid

from backend.schemas import (
    DocumentUploadResponse,
    QuestionRequest,
    AnswerResponse
)

from backend.document_processor import extract_text_from_pdf
from backend.chunking import split_text_into_chunks
from backend.embedding import EmbeddingGenerator
from backend.vector_store import VectorStore
from backend.retriever import DocumentRetriever
from backend.llm_service import LLMService


app = FastAPI(
    title="Cloud Native Generative AI RAG Platform",
    description="An AI-powered document question-answering platform",
    version="1.0.0"
)


# Upload directory
UPLOAD_DIR = Path("uploaded_documents")
UPLOAD_DIR.mkdir(exist_ok=True)

# Shared AI components
embedding_generator = None
llm = None

# Separate retriever for every uploaded document
retrievers = {}

# Uploaded document information
documents = {}


@app.on_event("startup")
def initialize_rag():
    global embedding_generator, llm

    embedding_generator = EmbeddingGenerator()
    llm = LLMService(model="llama3")


@app.get("/")
def home():
    return {
        "message": "Welcome to the Generative AI RAG Platform!",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/upload", response_model=DocumentUploadResponse)
async def upload_document(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    document_id = str(uuid.uuid4())
    file_path = UPLOAD_DIR / f"{document_id}.pdf"

    try:
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        extracted_text = extract_text_from_pdf(str(file_path))

        if not extracted_text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in the PDF."
            )

        chunks = split_text_into_chunks(
            extracted_text,
            chunk_size=500,
            overlap=50
        )

        embeddings = embedding_generator.generate_embeddings(chunks)

        vector_store = VectorStore(
            dimension=embeddings.shape[1]
        )

        vector_store.add_documents(embeddings, chunks)

        document_retriever = DocumentRetriever(
            embedding_generator,
            vector_store
        )

        retrievers[document_id] = document_retriever
        documents[document_id] = file.filename

        return {
            "document_id": document_id,
            "filename": file.filename,
            "message": "Document uploaded successfully.",
            "status": "success"
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(error)}"
        )

    finally:
        await file.close()


@app.post("/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):

    if llm is None:
        raise HTTPException(
            status_code=503,
            detail="AI service is not initialized."
        )

    if not retrievers:
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF document first."
        )

    document_id = request.document_id

    if document_id:
        if document_id not in retrievers:
            raise HTTPException(
                status_code=404,
                detail="Document ID not found."
            )

        selected_retriever = retrievers[document_id]

    else:
        if len(retrievers) > 1:
            raise HTTPException(
                status_code=400,
                detail="Multiple documents found. Please provide a document_id."
            )

        selected_retriever = next(iter(retrievers.values()))

    try:
        retrieved_chunks = selected_retriever.retrieve(
            request.question,
            top_k=3
        )

        if not retrieved_chunks:
            raise HTTPException(
                status_code=404,
                detail="No relevant information found."
            )

        context = "\n".join(retrieved_chunks)

        answer = llm.generate_answer(
            request.question,
            context
        )

        return {
            "question": request.question,
            "answer": answer,
            "sources": retrieved_chunks
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Question processing failed: {str(error)}"
        )
