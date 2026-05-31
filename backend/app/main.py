from pathlib import Path

from fastapi import FastAPI, File, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from .llm import generate_with_llm
from .rag import KnowledgeBase, build_grounded_answer
from .schemas import ChatRequest, ChatResponse, DocumentSummary, UploadResponse
from .storage import SUPPORTED_EXTENSIONS, ensure_data_dir, safe_document_name


BASE_DIR = Path(__file__).resolve().parents[1]
DOCUMENT_DIR = BASE_DIR / "data" / "documents"

ensure_data_dir(DOCUMENT_DIR)
knowledge_base = KnowledgeBase(DOCUMENT_DIR)

app = FastAPI(title="Campus RAG Assistant", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup() -> None:
    knowledge_base.rebuild()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/documents", response_model=list[DocumentSummary])
def list_documents() -> list[DocumentSummary]:
    return knowledge_base.list_documents()


@app.post("/documents/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)) -> UploadResponse:
    suffix = Path(file.filename or "").suffix.lower()
    if suffix not in SUPPORTED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"Only {', '.join(sorted(SUPPORTED_EXTENSIONS))} files are supported.",
        )

    target = DOCUMENT_DIR / safe_document_name(file.filename or "document.txt")
    target.write_bytes(await file.read())
    try:
        summary = knowledge_base.add_path(target)
    except Exception as exc:
        target.unlink(missing_ok=True)
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return UploadResponse(document=summary, message="文档已加入知识库")


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest) -> ChatResponse:
    sources = knowledge_base.search(request.question)
    answer = await generate_with_llm(request.question, sources)
    return ChatResponse(
        answer=answer or build_grounded_answer(request.question, sources),
        sources=sources,
    )
