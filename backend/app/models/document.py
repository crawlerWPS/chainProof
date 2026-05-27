from datetime import datetime, timezone
from typing import Optional
from sqlmodel import Field, SQLModel


class Document(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    application_id: int = Field(foreign_key="financingapplication.id", index=True)
    file_name: str
    file_path: str
    file_ext: str
    file_size: int = 0
    document_type: str = "unknown"
    uploaded_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    upload_status: str = "success"
    kimi_file_id: str = ""
    kimi_extract_status: str = "pending"
    kimi_raw_content: str = ""
    kimi_raw_response: str = ""
    extraction_method: str = "mock"
    extraction_error: str = ""
    review_status: str = "pending"
