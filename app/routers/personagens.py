from fastapi import APIRouter

router = APIRouter(
    prefix="/personagens",
    tags=["Personagens"]
)

personagens = []


@router.get("/")
def listar_personagens():
    return personagens


@router.get("/{personagem_id}")
def buscar_personagem(personagem_id: int):

    for personagem in personagens:
        if personagem["id"] == personagem_id:
            return personagem

    return {"mensagem": "Personagem não encontrado!"}

@router.post("/")
def cadastrar_personagem(personagem: dict):
    personagem["id"] = len(personagens) + 1

    personagens.append(personagem)

    return {
        "mensagem": "Personagem cadastrado com sucesso!",
        "personagem": personagem
    }