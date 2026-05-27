from datetime import datetime
from pydantic import BaseModel


class EnterpriseCreate(BaseModel):
    name: str
    credit_code: str
    enterprise_type: str
    industry: str = ""
    region: str = ""
    role_type: str = ""
    is_core: bool = False
    risk_level: str = "low"


class EnterpriseRead(EnterpriseCreate):
    id: int
    created_at: datetime
    updated_at: datetime
