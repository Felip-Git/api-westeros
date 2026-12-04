
from sqlmodel import SQLModel, Field, Relationship


class Personagem(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)

    nome: str
    titulo: str | None = None
    idade: int
    vivo: bool = True

    casa_id: int = Field(foreign_key="casa.id")

    casa: "Casa" = Relationship(
        back_populates="personagens"
    )
