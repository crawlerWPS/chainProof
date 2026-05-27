from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import create_db_and_tables
from app.routers import (
    application_router,
    dashboard_router,
    document_router,
    enterprise_router,
    extraction_router,
    graph_router,
    verification_router,
)

app = FastAPI(title="链证通：供应链全景与材料智能核验平台")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(dashboard_router.router)
app.include_router(enterprise_router.router)
app.include_router(graph_router.router)
app.include_router(application_router.router)
app.include_router(document_router.router)
app.include_router(extraction_router.router)
app.include_router(verification_router.router)


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


@app.get("/")
def root():
    return {"name": "链证通", "status": "running"}
