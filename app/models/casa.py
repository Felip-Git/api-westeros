
from sqlmodel import SQLModel, Field, Relationship


class Casa(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    nome: str = Field(
        unique=True,
        index=True
    )

    lema: str | None = None
    regiao: str | None = None

    personagens: list["Personagem"] = Relationship(
        back_populates="casa"
    )
