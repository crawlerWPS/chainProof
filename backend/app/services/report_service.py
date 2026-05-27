from sqlmodel import Session, select
from app.models.application import FinancingApplication
from app.models.document import Document
from app.models.enterprise import Enterprise
from app.models.verification import VerificationResult


def build_report(session: Session, application_id: int) -> dict:
    app = session.get(FinancingApplication, application_id)
    if not app:
        raise ValueError("application not found")
    applicant = session.get(Enterprise, app.applicant_enterprise_id)
    core = session.get(Enterprise, app.core_enterprise_id)
    documents = session.exec(select(Document).where(Document.application_id == application_id)).all()
    results = session.exec(select(VerificationResult).where(VerificationResult.application_id == application_id)).all()
    fails = [r for r in results if r.result in {"fail", "warning", "manual_review"}]
    risk = "high" if any(r.severity in {"critical", "high"} and r.result != "pass" for r in results) else "medium" if fails else "low"
    return {
        "application": app,
        "applicant_name": applicant.name if applicant else "",
        "core_enterprise_name": core.name if core else "",
        "conclusion": "建议补正后人工复核" if fails else "材料核验通过，建议进入后续人工审批",
        "risk_level": risk,
        "material_integrity": f"已上传 {len(documents)} 份材料",
        "exceptions": [r.description for r in fails],
        "supplements": [r.suggestion for r in fails if r.suggestion],
        "manager_advice": "关注高风险规则、核心企业确权文件和回款路径。" if fails else "可按行内流程继续推进。",
        "results": results,
        "documents": documents,
    }
