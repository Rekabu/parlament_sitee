<<<<<<< HEAD
from sqlmodel import SQLModel, Session, create_engine
from app.core.config import settings


engine = create_engine(
    settings.database_url,
    echo=True,
    connect_args=(
        {"check_same_thread": False}
        if settings.database_url.startswith("sqlite")
        else {}
    ),
)


def get_session():
    with Session(engine) as session:
=======
from sqlmodel import SQLModel, Session, create_engine
from app.core.config import settings


engine = create_engine(
    settings.database_url,
    echo=True,
    connect_args=(
        {"check_same_thread": False}
        if settings.database_url.startswith("sqlite")
        else {}
    ),
)


def get_session():
    with Session(engine) as session:
>>>>>>> 45005c0859b7d75d46a75790334d5fe203a875dc
        yield session