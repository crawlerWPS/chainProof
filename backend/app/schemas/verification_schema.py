from datetime import datetime
from pydantic import BaseModel


class VerificationRead(BaseModel):
    id: int
    application_id: int
    rule_code: str
    rule_name: str
    rule_category: str
    result: str
    severity: str
    description: str
    suggestion: str
    created_at: datetime
