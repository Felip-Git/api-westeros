
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.database.database import obter_sessao
from app.models.casa import Casa
from app.schemas.casa import CasaCreate


router = APIRouter(
    prefix="/casas",
    tags=["Casas"]
)


@router.post("/")
def cadastrar_casa(
    dados: CasaCreate,
    sessao: Session = Depends(obter_sessao)
):
    casa_existente = sessao.exec(
        select(Casa).where(Casa.nome == dados.nome)
    ).first()

    if casa_existente:
        raise HTTPException(
            status_code=409,
            detail="Esta casa já está cadastrada!"
        )

    nova_casa = Casa(**dados.model_dump())

    sessao.add(nova_casa)
    sessao.commit()
    sessao.refresh(nova_casa)

    return {
        "mensagem": "Casa cadastrada com sucesso!",
        "casa": nova_casa
    }


@router.get("/")
def listar_casas(
    sessao: Session = Depends(obter_sessao)
):
    return sessao.exec(select(Casa)).all()


@router.get("/{casa_id}")
def buscar_casa(
    casa_id: int,
    sessao: Session = Depends(obter_sessao)
):
    casa = sessao.get(Casa, casa_id)

    if not casa:
        raise HTTPException(
            status_code=404,
            detail="Casa não encontrada!"
        )

    return casa


@router.delete("/{casa_id}")
def excluir_casa(
    casa_id: int,
    sessao: Session = Depends(obter_sessao)
):
    casa = sessao.get(Casa, casa_id)

    if not casa:
        raise HTTPException(
            status_code=404,
            detail="Casa não encontrada!"
        )

    if casa.personagens:
        raise HTTPException(
            status_code=409,
            detail="Não é possível excluir uma casa que possui personagens!"
        )

    sessao.delete(casa)
    sessao.commit()

    return {
        "mensagem": "Casa removida com sucesso!",
        "casa": casa
    }
