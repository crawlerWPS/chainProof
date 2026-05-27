from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import get_session
from app.models.extracted_field import ExtractedField
from app.services.extraction_service import classify_document, extract_document, extraction_payload

router = APIRouter(prefix="/api/documents", tags=["extraction"])


@router.post("/{document_id}/classify-by-kimi")
def classify_by_kimi(document_id: int, session: Session = Depends(get_session)):
    try:
        return classify_document(session, document_id)
    except ValueError as exc:
        raise HTTPException(404, str(exc)) from exc


@router.post("/{document_id}/extract-by-kimi")
def extract_by_kimi(document_id: int, session: Session = Depends(get_session)):
    try:
        field = extract_document(session, document_id)
        return extraction_payload(field)
    except ValueError as exc:
        raise HTTPException(404, str(exc)) from exc


@router.post("/{document_id}/auto-extract")
def auto_extract(document_id: int, session: Session = Depends(get_session)):
    try:
        classify_document(session, document_id)
        field = extract_document(session, document_id)
        return extraction_payload(field)
    except ValueError as exc:
        raise HTTPException(404, str(exc)) from exc


@router.get("/{document_id}/extracted-fields")
def get_extracted_fields(document_id: int, session: Session = Depends(get_session)):
    field = session.exec(select(ExtractedField).where(ExtractedField.document_id == document_id)).first()
    if not field:
        raise HTTPException(404, "extracted field not found")
    return extraction_payload(field)
