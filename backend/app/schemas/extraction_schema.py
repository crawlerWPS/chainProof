from pydantic import BaseModel


class ExtractionRead(BaseModel):
    document_id: int
    document_type: str
    raw_json: dict
    confidence: float
    missing_fields: list[str]
    uncertain_fields: list[str]
