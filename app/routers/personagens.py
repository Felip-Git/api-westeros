from fastapi import APIRouter

router = APIRouter(
    prefix="/personagens",
    tags=["Personagens"]
)

personagens = []


@router.get("/")
def listar_personagens():
    return personagens


@router.post("/")
def cadastrar_personagem(personagem: dict):
    personagem["id"] = len(personagens) + 1

    personagens.append(personagem)

    return {
        "mensagem": "Personagem cadastrado com sucesso!",
        "personagem": personagem
    }