from datetime import datetime, timezone
from typing import Optional
from sqlmodel import Field, SQLModel


class VerificationResult(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    application_id: int = Field(foreign_key="financingapplication.id", index=True)
    rule_code: str
    rule_name: str
    rule_category: str
    result: str
    severity: str
    description: str
    suggestion: str
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
