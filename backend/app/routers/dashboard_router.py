from fastapi import APIRouter, Depends
from sqlmodel import Session, func, select
from app.database import get_session
from app.models.application import FinancingApplication
from app.models.document import Document
from app.models.enterprise import Enterprise
from app.models.verification import VerificationResult

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])


@router.get("/summary")
def dashboard_summary(session: Session = Depends(get_session)):
    enterprise_count = session.exec(select(func.count(Enterprise.id))).one()
    application_count = session.exec(select(func.count(FinancingApplication.id))).one()
    pending_count = session.exec(select(func.count(FinancingApplication.id)).where(FinancingApplication.status.in_(["draft", "submitted", "reviewing"]))).one()
    high_risk_count = session.exec(select(func.count(FinancingApplication.id)).where(FinancingApplication.risk_score >= 60)).one()
    missing_count = session.exec(select(func.count(FinancingApplication.id)).where(FinancingApplication.status == "need_supplement")).one()
    records = session.exec(select(VerificationResult).order_by(VerificationResult.created_at.desc()).limit(8)).all()
    docs = session.exec(select(func.count(Document.id))).one()
    return {
        "enterprise_count": enterprise_count,
        "application_count": application_count,
        "pending_count": pending_count,
        "high_risk_count": high_risk_count,
        "missing_count": missing_count,
        "document_count": docs,
        "recent_records": records,
    }
