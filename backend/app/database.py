from sqlmodel import SQLModel, Session, create_engine
from .config import get_settings

engine = create_engine(get_settings().database_url, echo=False)


def create_db_and_tables() -> None:
    from .models import application, document, enterprise, extracted_field, relation, verification  # noqa

    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
