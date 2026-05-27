from datetime import date, datetime, timezone
from typing import Optional
from sqlmodel import Field, SQLModel


class SupplyChainRelation(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    source_enterprise_id: int = Field(foreign_key="enterprise.id", index=True)
    target_enterprise_id: int = Field(foreign_key="enterprise.id", index=True)
    relation_type: str
    amount: float = 0
    start_date: date
    end_date: date
    frequency: int = 1
    invoice_count: int = 0
    contract_count: int = 0
    is_abnormal: bool = False
    abnormal_reason: str = ""
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
