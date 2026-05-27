from datetime import date, datetime, timezone
from typing import Optional
from sqlmodel import Field, SQLModel


class ExtractedField(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    document_id: int = Field(foreign_key="document.id", index=True)
    document_type: str = "unknown"
    document_title: Optional[str] = None
    seller_name: Optional[str] = None
    seller_credit_code: Optional[str] = None
    buyer_name: Optional[str] = None
    buyer_credit_code: Optional[str] = None
    payer_name: Optional[str] = None
    payee_name: Optional[str] = None
    contract_no: Optional[str] = None
    invoice_no: Optional[str] = None
    order_no: Optional[str] = None
    logistics_no: Optional[str] = None
    acceptance_no: Optional[str] = None
    amount: Optional[float] = None
    tax_amount: Optional[float] = None
    total_amount: Optional[float] = None
    goods_name: Optional[str] = None
    quantity: Optional[float] = None
    unit: Optional[str] = None
    unit_price: Optional[float] = None
    sign_date: Optional[date] = None
    invoice_date: Optional[date] = None
    order_date: Optional[date] = None
    delivery_date: Optional[date] = None
    acceptance_date: Optional[date] = None
    payment_due_date: Optional[date] = None
    bank_account: Optional[str] = None
    currency: str = "CNY"
    confidence: float = 0
    missing_fields: str = "[]"
    uncertain_fields: str = "[]"
    raw_json: str = "{}"
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
