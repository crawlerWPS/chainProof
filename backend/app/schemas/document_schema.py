from datetime import datetime
from pydantic import BaseModel


class DocumentRead(BaseModel):
    id: int
    application_id: int
    file_name: str
    file_ext: str
    file_size: int
    document_type: str
    uploaded_at: datetime
    upload_status: str
    kimi_extract_status: str
    extraction_method: str
    review_status: str
