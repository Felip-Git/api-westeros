
from sqlmodel import SQLModel, create_engine, Session

DATABASE_URL = "sqlite:///./westeros.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=True
)


def criar_tabelas():
    SQLModel.metadata.create_all(engine)


def obter_sessao():
    with Session(engine) as sessao:
        yield sessao
