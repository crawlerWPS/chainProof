from fastapi import APIRouter, Depends
from sqlmodel import Session
from app.database import get_session
from app.services.graph_service import get_graph

router = APIRouter(prefix="/api/graph", tags=["graph"])


@router.get("")
def graph(session: Session = Depends(get_session)):
    return get_graph(session)


@router.get("/abnormal")
def abnormal_graph(session: Session = Depends(get_session)):
    return get_graph(session, abnormal_only=True)
