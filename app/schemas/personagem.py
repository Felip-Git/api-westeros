
from pydantic import BaseModel, Field

from app.schemas.casa import CasaResponse


class PersonagemCreate(BaseModel):
    nome: str = Field(
        min_length=1,
        description="Nome completo do personagem"
    )

    casa_id: int = Field(
        gt=0,
        description="ID da casa à qual o personagem pertence"
    )

    titulo: str | None = Field(
        default=None,
        description="Título ou ocupação do personagem"
    )

    idade: int = Field(
        ge=0,
        description="Idade do personagem"
    )

    vivo: bool = Field(
        default=True,
        description="Indica se o personagem está vivo"
    )


class PersonagemResponse(BaseModel):
    id: int
    nome: str
    titulo: str | None
    idade: int
    vivo: bool
    casa: CasaResponse
