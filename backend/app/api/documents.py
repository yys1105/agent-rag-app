from pathlib import Path

from fastapi import APIRouter, File, UploadFile

from app.core.config import settings
from app.rag.loaders import load_text_file
from app.rag.retriever import retriever
from app.rag.splitter import split_text
from app.schemas.documents import DocumentSummary

router = APIRouter(prefix="/api/documents", tags=["documents"])


@router.get("", response_model=list[DocumentSummary])
def list_documents() -> list[DocumentSummary]:
    upload_dir = Path(settings.upload_dir).resolve()
    upload_dir.mkdir(parents=True, exist_ok=True)
    return [DocumentSummary(name=item.name, size=item.stat().st_size) for item in upload_dir.iterdir() if item.is_file()]


@router.post("/upload", response_model=DocumentSummary)
async def upload_document(file: UploadFile = File(...)) -> DocumentSummary:
    upload_dir = Path(settings.upload_dir).resolve()
    upload_dir.mkdir(parents=True, exist_ok=True)
    target = upload_dir / Path(file.filename or "document.txt").name
    content = await file.read()
    target.write_bytes(content)
    text = load_text_file(target)
    retriever.add(target.name, split_text(text))
    return DocumentSummary(name=target.name, size=target.stat().st_size)
