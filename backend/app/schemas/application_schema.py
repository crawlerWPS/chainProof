from datetime import datetime
from pydantic import BaseModel


class ApplicationCreate(BaseModel):
    application_no: str
    applicant_enterprise_id: int
    core_enterprise_id: int
    financing_type: str
    amount: float
    status: str = "draft"
    risk_score: float = 0


class ApplicationUpdate(BaseModel):
    financing_type: str | None = None
    amount: float | None = None
    status: str | None = None
    risk_score: float | None = None


class ApplicationRead(ApplicationCreate):
    id: int
    applicant_name: str | None = None
    core_enterprise_name: str | None = None
    created_at: datetime
    updated_at: datetime
