from fastapi import APIRouter, Body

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
def cadastrar_personagem(
    personagem: dict = Body(
        example={
            "nome": "Arya Stark",
            "casa": "Stark",
            "titulo": "Ninguém",
            "idade": 18,
            "vivo": True
        }
    )
):
    personagem["id"] = len(personagens) + 1

    personagens.append(personagem)

    return {
        "mensagem": "Personagem cadastrado com sucesso!",
        "personagem": personagem
    }

@router.put("/{personagem_id}")
def atualizar_personagem(personagem_id: int, novos_dados: dict):

    for indice, personagem in enumerate(personagens):

        if personagem["id"] == personagem_id:

            novos_dados["id"] = personagem_id

            personagens[indice] = novos_dados

            return {
                "mensagem": "Personagem atualizado com sucesso!",
                "personagem": novos_dados
            }

    return {"mensagem": "Personagem não encontrado!"}

@router.delete("/{personagem_id}")
def excluir_personagem(personagem_id: int):

    for indice, personagem in enumerate(personagens):

        if personagem["id"] == personagem_id:

            personagem_removido = personagens.pop(indice)

            return {
                "mensagem": "Personagem removido com sucesso!",
                "personagem": personagem_removido
            }

    return {"mensagem": "Personagem não encontrado!"}