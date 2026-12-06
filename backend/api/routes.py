import hashlib
from io import BytesIO
from pathlib import Path
from fastapi import APIRouter,Depends,File,HTTPException,UploadFile
from pypdf import PdfReader
from sqlalchemy.orm import Session
from backend.core.config import settings
from backend.database.models import DocumentRecord
from backend.database.session import get_db
from backend.schemas import ChatRequest,ChatResponse,DocumentResponse
from backend.services.orchestrator import Orchestrator
from backend.services.rag_service import RAGService

router=APIRouter()
_orchestrator=None; _rag=None
def get_orchestrator():
    global _orchestrator
    if _orchestrator is None:_orchestrator=Orchestrator()
    return _orchestrator
def get_rag():
    global _rag
    if _rag is None:_rag=RAGService()
    return _rag
@router.get("/health")
def health():return {"status":"ok","app":settings.app_name}
@router.post("/chat",response_model=ChatResponse)
def chat(payload:ChatRequest,db:Session=Depends(get_db)):
    try:return get_orchestrator().answer(db,payload.question)
    except RuntimeError as exc:raise HTTPException(503,str(exc)) from exc
    except Exception as exc:raise HTTPException(500,"Request failed; inspect server logs.") from exc
@router.post("/documents",response_model=DocumentResponse)
async def upload(file:UploadFile=File(...),db:Session=Depends(get_db)):
    name=Path(file.filename or "upload").name; ext=Path(name).suffix.lower()
    if ext not in {".pdf",".txt",".md"}:raise HTTPException(415,"Supported formats: PDF, TXT, MD.")
    raw=await file.read(settings.max_upload_mb*1024*1024+1)
    if len(raw)>settings.max_upload_mb*1024*1024:raise HTTPException(413,"Upload too large.")
    try:
        content="\\n".join(p.extract_text() or "" for p in PdfReader(BytesIO(raw)).pages) if ext==".pdf" else raw.decode("utf-8")
    except Exception as exc:raise HTTPException(400,"Could not parse file.") from exc
    digest=hashlib.sha256(raw).hexdigest()
    existing=db.query(DocumentRecord).filter_by(content_hash=digest).first()
    if existing:return {"document_id":existing.id,"filename":existing.filename,"chunks":0,"status":"already_indexed"}
    rec=DocumentRecord(filename=name,content_hash=digest);db.add(rec);db.commit();db.refresh(rec)
    chunks=get_rag().add_document(rec.id,name,content)
    return {"document_id":rec.id,"filename":name,"chunks":chunks,"status":"indexed"}
