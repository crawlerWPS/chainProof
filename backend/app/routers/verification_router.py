from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import get_session
from app.models.verification import VerificationResult
from app.services.report_service import build_report
from app.services.verification_service import run_verification

router = APIRouter(prefix="/api/applications", tags=["verification"])


@router.post("/{application_id}/verify")
def verify(application_id: int, session: Session = Depends(get_session)):
    try:
        return run_verification(session, application_id)
    except ValueError as exc:
        raise HTTPException(404, str(exc)) from exc


@router.get("/{application_id}/verification-results")
def verification_results(application_id: int, session: Session = Depends(get_session)):
    return session.exec(select(VerificationResult).where(VerificationResult.application_id == application_id)).all()


@router.get("/{application_id}/report")
def report(application_id: int, session: Session = Depends(get_session)):
    try:
        return build_report(session, application_id)
    except ValueError as exc:
        raise HTTPException(404, str(exc)) from exc
