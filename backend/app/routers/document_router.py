from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile
from sqlmodel import Session, select
from app.database import get_session
from app.models.document import Document
from app.services.document_service import save_upload

router = APIRouter(prefix="/api/documents", tags=["documents"])


@router.post("/upload")
def upload_document(
    application_id: int = Form(...),
    document_type: str = Form("unknown"),
    files: list[UploadFile] = File(...),
    session: Session = Depends(get_session),
):
    return [save_upload(session, application_id, file, document_type) for file in files]


@router.get("/{document_id}")
def get_document(document_id: int, session: Session = Depends(get_session)):
    document = session.get(Document, document_id)
    if not document:
        raise HTTPException(404, "document not found")
    return document


@router.get("/application/{application_id}")
def list_documents(application_id: int, session: Session = Depends(get_session)):
    return session.exec(select(Document).where(Document.application_id == application_id)).all()
