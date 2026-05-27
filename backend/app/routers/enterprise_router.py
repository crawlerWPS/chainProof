from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from app.database import get_session
from app.models.enterprise import Enterprise
from app.schemas.enterprise_schema import EnterpriseCreate

router = APIRouter(prefix="/api/enterprises", tags=["enterprises"])


@router.get("")
def list_enterprises(session: Session = Depends(get_session)):
    return session.exec(select(Enterprise).order_by(Enterprise.id)).all()


@router.get("/{enterprise_id}")
def get_enterprise(enterprise_id: int, session: Session = Depends(get_session)):
    enterprise = session.get(Enterprise, enterprise_id)
    if not enterprise:
        raise HTTPException(404, "enterprise not found")
    return enterprise


@router.post("")
def create_enterprise(payload: EnterpriseCreate, session: Session = Depends(get_session)):
    enterprise = Enterprise(**payload.model_dump())
    session.add(enterprise)
    session.commit()
    session.refresh(enterprise)
    return enterprise
