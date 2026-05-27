from datetime import datetime, timezone
from typing import Optional
from sqlmodel import Field, SQLModel


class Enterprise(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    credit_code: str = Field(index=True, unique=True)
    enterprise_type: str
    industry: str
    region: str
    role_type: str
    is_core: bool = False
    risk_level: str = "low"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
