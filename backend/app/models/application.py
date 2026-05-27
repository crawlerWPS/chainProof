from datetime import datetime, timezone
from typing import Optional
from sqlmodel import Field, SQLModel


class FinancingApplication(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    application_no: str = Field(index=True, unique=True)
    applicant_enterprise_id: int = Field(foreign_key="enterprise.id", index=True)
    core_enterprise_id: int = Field(foreign_key="enterprise.id", index=True)
    financing_type: str
    amount: float
    status: str = "draft"
    risk_score: float = 0
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
