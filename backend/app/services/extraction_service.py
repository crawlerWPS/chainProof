import json
from datetime import date
from sqlmodel import Session, select
from app.models.document import Document
from app.models.extracted_field import ExtractedField
from app.services.kimi_service import KimiService


DATE_FIELDS = {"sign_date", "invoice_date", "order_date", "delivery_date", "acceptance_date", "payment_due_date"}


def _parse_date(value):
    if not value:
        return None
    if isinstance(value, date):
        return value
    return date.fromisoformat(str(value)[:10])


def classify_document(session: Session, document_id: int) -> Document:
    document = session.get(Document, document_id)
    if not document:
        raise ValueError("document not found")
    kimi = KimiService()
    if not document.kimi_file_id:
        document.kimi_file_id = kimi.upload_file(document.file_path)
    content = kimi.get_file_content(document.kimi_file_id)
    result = kimi.classify_document_type(content)
    document.kimi_raw_content = content
    document.document_type = result.get("document_type", "other")
    document.kimi_raw_response = json.dumps(result, ensure_ascii=False)
    document.kimi_extract_status = "success"
    session.add(document)
    session.commit()
    session.refresh(document)
    return document


def extract_document(session: Session, document_id: int) -> ExtractedField:
    document = session.get(Document, document_id)
    if not document:
        raise ValueError("document not found")
    if document.document_type == "unknown":
        classify_document(session, document_id)
        session.refresh(document)
    kimi = KimiService()
    content = document.kimi_raw_content or kimi.get_file_content(document.kimi_file_id)
    data = kimi.extract_fields(content, document.document_type)
    values = {}
    for field in ExtractedField.model_fields:
        if field in {"id", "document_id", "created_at"}:
            continue
        value = data.get(field)
        if field in DATE_FIELDS:
            value = _parse_date(value)
        if field in {"missing_fields", "uncertain_fields"}:
            value = json.dumps(value or [], ensure_ascii=False)
        values[field] = value
    values["raw_json"] = json.dumps(data, ensure_ascii=False)
    existing = session.exec(select(ExtractedField).where(ExtractedField.document_id == document.id)).first()
    if existing:
        for key, value in values.items():
            setattr(existing, key, value)
        field_record = existing
    else:
        field_record = ExtractedField(document_id=document.id, **values)
    document.kimi_extract_status = "success"
    document.review_status = "extracted"
    document.extraction_method = "mock" if kimi._mock_enabled() else "kimi_file"
    document.kimi_raw_response = json.dumps(data, ensure_ascii=False)
    session.add(field_record)
    session.add(document)
    session.commit()
    session.refresh(field_record)
    return field_record


def extraction_payload(field_record: ExtractedField) -> dict:
    return {
        "document_id": field_record.document_id,
        "document_type": field_record.document_type,
        "raw_json": json.loads(field_record.raw_json or "{}"),
        "confidence": field_record.confidence,
        "missing_fields": json.loads(field_record.missing_fields or "[]"),
        "uncertain_fields": json.loads(field_record.uncertain_fields or "[]"),
    }
