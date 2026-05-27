from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import get_session
from app.models.application import FinancingApplication
from app.models.enterprise import Enterprise
from app.schemas.application_schema import ApplicationCreate, ApplicationUpdate

router = APIRouter(prefix="/api/applications", tags=["applications"])


def _decorate(session: Session, app: FinancingApplication) -> dict:
    data = app.model_dump()
    applicant = session.get(Enterprise, app.applicant_enterprise_id)
    core = session.get(Enterprise, app.core_enterprise_id)
    data["applicant_name"] = applicant.name if applicant else ""
    data["core_enterprise_name"] = core.name if core else ""
    return data


@router.get("")
def list_applications(session: Session = Depends(get_session)):
    apps = session.exec(select(FinancingApplication).order_by(FinancingApplication.created_at.desc())).all()
    return [_decorate(session, app) for app in apps]


@router.post("")
def create_application(payload: ApplicationCreate, session: Session = Depends(get_session)):
    app = FinancingApplication(**payload.model_dump())
    session.add(app)
    session.commit()
    session.refresh(app)
    return _decorate(session, app)


@router.get("/{application_id}")
def get_application(application_id: int, session: Session = Depends(get_session)):
    app = session.get(FinancingApplication, application_id)
    if not app:
        raise HTTPException(404, "application not found")
    return _decorate(session, app)


@router.put("/{application_id}")
def update_application(application_id: int, payload: ApplicationUpdate, session: Session = Depends(get_session)):
    app = session.get(FinancingApplication, application_id)
    if not app:
        raise HTTPException(404, "application not found")
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(app, key, value)
    app.updated_at = datetime.now(timezone.utc)
    session.add(app)
    session.commit()
    session.refresh(app)
    return _decorate(session, app)


@router.delete("/{application_id}")
def delete_application(application_id: int, session: Session = Depends(get_session)):
    app = session.get(FinancingApplication, application_id)
    if not app:
        raise HTTPException(404, "application not found")
    session.delete(app)
    session.commit()
    return {"ok": True}
