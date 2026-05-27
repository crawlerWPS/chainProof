from sqlmodel import Session, select, delete
from app.models.application import FinancingApplication
from app.models.document import Document
from app.models.extracted_field import ExtractedField
from app.models.verification import VerificationResult
from app.rules.graph_rules import check_graph_rules
from app.rules.material_rules import check_materials
from app.rules.receivable_rules import check_receivables


def run_verification(session: Session, application_id: int) -> list[VerificationResult]:
    application = session.get(FinancingApplication, application_id)
    if not application:
        raise ValueError("application not found")
    documents = session.exec(select(Document).where(Document.application_id == application_id)).all()
    fields = session.exec(
        select(ExtractedField).join(Document, Document.id == ExtractedField.document_id).where(Document.application_id == application_id)
    ).all()
    session.exec(delete(VerificationResult).where(VerificationResult.application_id == application_id))
    rules = []
    rules.extend(check_graph_rules(session, application))
    rules.extend(check_materials(session, application, documents, fields))
    rules.extend(check_receivables(session, application, fields))
    records = [VerificationResult(application_id=application_id, **rule) for rule in rules]
    high_count = sum(1 for r in records if r.result in {"fail", "warning", "manual_review"})
    application.risk_score = min(100, high_count * 12)
    application.status = "need_supplement" if any(r.result in {"fail", "warning"} for r in records) else "passed"
    for record in records:
        session.add(record)
    session.add(application)
    session.commit()
    return session.exec(select(VerificationResult).where(VerificationResult.application_id == application_id)).all()
