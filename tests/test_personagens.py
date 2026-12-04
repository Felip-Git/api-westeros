
import pytest

from fastapi.testclient import TestClient
from sqlmodel import SQLModel, Session, create_engine
from sqlmodel.pool import StaticPool

from app.main import app
from app.database.database import obter_sessao


@pytest.fixture(name="sessao")
def sessao_fixture():
    engine_teste = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool
    )

    SQLModel.metadata.create_all(engine_teste)

    with Session(engine_teste) as sessao:
        yield sessao

    SQLModel.metadata.drop_all(engine_teste)
    engine_teste.dispose()


@pytest.fixture(name="cliente")
def cliente_fixture(sessao):
    def obter_sessao_teste():
        yield sessao

    app.dependency_overrides[obter_sessao] = obter_sessao_teste

    with TestClient(app) as cliente:
        yield cliente

    app.dependency_overrides.clear()


def criar_casa(cliente, nome="Stark"):
    resposta = cliente.post(
        "/casas/",
        json={
            "nome": nome,
            "lema": "O inverno está chegando",
            "regiao": "Norte"
        }
    )

    return resposta.json()["casa"]["id"]


def criar_personagem(cliente, casa_id, nome="Arya Stark"):
    return cliente.post(
        "/personagens/",
        json={
            "nome": nome,
            "casa_id": casa_id,
            "titulo": "Ninguém",
            "idade": 18,
            "vivo": True
        }
    )


# TESTES DE PERSONAGENS

def test_cadastrar_personagem(cliente):
    casa_id = criar_casa(cliente)

    resposta = criar_personagem(cliente, casa_id)

    assert resposta.status_code == 200
    assert resposta.json()["nome"] == "Arya Stark"
    assert resposta.json()["casa"]["nome"] == "Stark"


def test_listar_personagens(cliente):
    resposta = cliente.get("/personagens/")

    assert resposta.status_code == 200
    assert isinstance(resposta.json(), list)


def test_personagem_inexistente(cliente):
    resposta = cliente.get("/personagens/9999")

    assert resposta.status_code == 404


def test_cadastrar_personagem_sem_casa(cliente):
    resposta = criar_personagem(cliente, 9999)

    assert resposta.status_code == 404


def test_idade_negativa(cliente):
    casa_id = criar_casa(cliente)

    resposta = cliente.post(
        "/personagens/",
        json={
            "nome": "Arya Stark",
            "casa_id": casa_id,
            "idade": -5,
            "vivo": True
        }
    )

    assert resposta.status_code == 422


def test_atualizar_personagem(cliente):
    casa_id = criar_casa(cliente)
    resposta_cadastro = criar_personagem(cliente, casa_id)

    personagem_id = resposta_cadastro.json()["id"]

    resposta = cliente.put(
        f"/personagens/{personagem_id}",
        json={
            "nome": "Arya Stark",
            "casa_id": casa_id,
            "titulo": "Assassina",
            "idade": 19,
            "vivo": True
        }
    )

    assert resposta.status_code == 200
    assert resposta.json()["idade"] == 19
    assert resposta.json()["titulo"] == "Assassina"


def test_excluir_personagem(cliente):
    casa_id = criar_casa(cliente)
    resposta_cadastro = criar_personagem(cliente, casa_id)

    personagem_id = resposta_cadastro.json()["id"]

    resposta = cliente.delete(
        f"/personagens/{personagem_id}"
    )

    assert resposta.status_code == 200

    busca = cliente.get(
        f"/personagens/{personagem_id}"
    )

    assert busca.status_code == 404


def test_paginacao_personagens(cliente):
    casa_id = criar_casa(cliente)

    criar_personagem(cliente, casa_id, "Arya Stark")
    criar_personagem(cliente, casa_id, "Sansa Stark")
    criar_personagem(cliente, casa_id, "Bran Stark")

    resposta = cliente.get(
        "/personagens/?offset=0&limit=2"
    )

    assert resposta.status_code == 200
    assert len(resposta.json()) == 2


def test_validacao_paginacao(cliente):
    resposta = cliente.get(
        "/personagens/?offset=-1&limit=10"
    )

    assert resposta.status_code == 422


# TESTES DE CASAS

def test_cadastrar_casa(cliente):
    resposta = cliente.post(
        "/casas/",
        json={
            "nome": "Targaryen",
            "lema": "Fogo e Sangue",
            "regiao": "Pedra do Dragão"
        }
    )

    assert resposta.status_code == 200
    assert resposta.json()["casa"]["nome"] == "Targaryen"


def test_casa_duplicada(cliente):
    criar_casa(cliente)

    resposta = cliente.post(
        "/casas/",
        json={
            "nome": "Stark",
            "lema": "O inverno está chegando",
            "regiao": "Norte"
        }
    )

    assert resposta.status_code == 409


def test_listar_casas(cliente):
    criar_casa(cliente)

    resposta = cliente.get("/casas/")

    assert resposta.status_code == 200
    assert len(resposta.json()) == 1


def test_buscar_casa(cliente):
    casa_id = criar_casa(cliente)

    resposta = cliente.get(
        f"/casas/{casa_id}"
    )

    assert resposta.status_code == 200
    assert resposta.json()["nome"] == "Stark"


def test_excluir_casa_com_personagens(cliente):
    casa_id = criar_casa(cliente)
    criar_personagem(cliente, casa_id)

    resposta = cliente.delete(
        f"/casas/{casa_id}"
    )

    assert resposta.status_code == 409


def test_excluir_casa_sem_personagens(cliente):
    casa_id = criar_casa(cliente)

    resposta = cliente.delete(
        f"/casas/{casa_id}"
    )

    assert resposta.status_code == 200

    busca = cliente.get(
        f"/casas/{casa_id}"
    )

    assert busca.status_code == 404
