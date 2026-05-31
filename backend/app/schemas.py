from pydantic import BaseModel, Field


class Source(BaseModel):
    document_id: str
    title: str
    snippet: str
    score: float


class ChatRequest(BaseModel):
    question: str = Field(min_length=2, max_length=500)


class ChatResponse(BaseModel):
    answer: str
    sources: list[Source]


class DocumentSummary(BaseModel):
    document_id: str
    title: str
    chunks: int
    characters: int


class UploadResponse(BaseModel):
    document: DocumentSummary
    message: str
