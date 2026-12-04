
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session, select
from sqlalchemy.orm import selectinload

from app.database.database import obter_sessao
from app.models.personagem import Personagem
from app.models.casa import Casa
from app.schemas.personagem import PersonagemCreate, PersonagemResponse


router = APIRouter(
    prefix="/personagens",
    tags=["Personagens"]
)


@router.post("/", response_model=PersonagemResponse)
def cadastrar_personagem(
    dados: PersonagemCreate,
    sessao: Session = Depends(obter_sessao)
):
    casa = sessao.get(Casa, dados.casa_id)

    if not casa:
        raise HTTPException(
            status_code=404,
            detail="Casa não encontrada!"
        )

    novo_personagem = Personagem(**dados.model_dump())

    sessao.add(novo_personagem)
    sessao.commit()

    personagem = sessao.exec(
        select(Personagem)
        .where(Personagem.id == novo_personagem.id)
        .options(selectinload(Personagem.casa))
    ).first()

    return personagem



@router.get("/", response_model=list[PersonagemResponse])
def listar_personagens(
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    sessao: Session = Depends(obter_sessao)
):
    consulta = (
        select(Personagem)
        .options(selectinload(Personagem.casa))
        .offset(offset)
        .limit(limit)
    )

    return sessao.exec(consulta).all()



@router.get("/{personagem_id}", response_model=PersonagemResponse)
def buscar_personagem(
    personagem_id: int,
    sessao: Session = Depends(obter_sessao)
):
    consulta = (
        select(Personagem)
        .where(Personagem.id == personagem_id)
        .options(selectinload(Personagem.casa))
    )

    personagem = sessao.exec(consulta).first()

    if not personagem:
        raise HTTPException(
            status_code=404,
            detail="Personagem não encontrado!"
        )

    return personagem


@router.put("/{personagem_id}", response_model=PersonagemResponse)
def atualizar_personagem(
    personagem_id: int,
    novos_dados: PersonagemCreate,
    sessao: Session = Depends(obter_sessao)
):
    personagem = sessao.get(Personagem, personagem_id)

    if not personagem:
        raise HTTPException(
            status_code=404,
            detail="Personagem não encontrado!"
        )

    casa = sessao.get(Casa, novos_dados.casa_id)

    if not casa:
        raise HTTPException(
            status_code=404,
            detail="Casa não encontrada!"
        )

    dados = novos_dados.model_dump()

    for campo, valor in dados.items():
        setattr(personagem, campo, valor)

    sessao.add(personagem)
    sessao.commit()

    consulta = (
        select(Personagem)
        .where(Personagem.id == personagem_id)
        .options(selectinload(Personagem.casa))
    )

    return sessao.exec(consulta).first()


@router.delete("/{personagem_id}")
def excluir_personagem(
    personagem_id: int,
    sessao: Session = Depends(obter_sessao)
):
    personagem = sessao.get(Personagem, personagem_id)

    if not personagem:
        raise HTTPException(
            status_code=404,
            detail="Personagem não encontrado!"
        )

    sessao.delete(personagem)
    sessao.commit()

    return {
        "mensagem": "Personagem removido com sucesso!",
        "personagem_id": personagem_id
    }
