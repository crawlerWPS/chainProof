from pathlib import Path
from fastapi import UploadFile
from sqlmodel import Session
from app.config import get_settings
from app.models.document import Document


def save_upload(session: Session, application_id: int, file: UploadFile, document_type: str = "unknown") -> Document:
    upload_dir = Path(get_settings().upload_dir)
    upload_dir.mkdir(parents=True, exist_ok=True)
    target = upload_dir / f"{application_id}_{file.filename}"
    content = file.file.read()
    target.write_bytes(content)
    document = Document(
        application_id=application_id,
        file_name=file.filename or target.name,
        file_path=str(target),
        file_ext=target.suffix.lower().lstrip("."),
        file_size=len(content),
        document_type=document_type or "unknown",
    )
    session.add(document)
    session.commit()
    session.refresh(document)
    return document
