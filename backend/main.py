from fastapi import FastAPI

app = FastAPI(
    title="Cloud Native Generative AI RAG Platform",
    description="An AI-powered document question-answering platform",
    version="1.0.0"
)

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