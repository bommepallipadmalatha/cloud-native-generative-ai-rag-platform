
from pydantic import BaseModel
from typing import Optional


class HealthResponse(BaseModel):
    status: str


class DocumentUploadResponse(BaseModel):
    document_id: str
    filename: str
    message: str
    status: str


class QuestionRequest(BaseModel):
    question: str
    document_id: Optional[str] = None


class AnswerResponse(BaseModel):
    question: str
    answer: str
    sources: list[str]
