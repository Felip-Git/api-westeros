
from pydantic import BaseModel, Field


class CasaCreate(BaseModel):
    nome: str = Field(
        min_length=1,
        description="Nome da casa"
    )

    lema: str | None = Field(
        default=None,
        description="Lema da casa"
    )

    regiao: str | None = Field(
        default=None,
        description="Região de Westeros onde a casa está localizada"
    )


class CasaResponse(BaseModel):
    id: int
    nome: str
    lema: str | None
    regiao: str | None
