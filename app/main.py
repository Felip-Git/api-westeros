
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database.database import criar_tabelas
from app.models.casa import Casa
from app.models.personagem import Personagem
from app.routers import casas, personagens


@asynccontextmanager
async def lifespan(app: FastAPI):
    criar_tabelas()
    yield


app = FastAPI(
    title="API Westeros",
    description="API para gerenciamento de personagens e casas de Westeros.",
    version="1.0.0",
    lifespan=lifespan
)


@app.get("/")
def inicio():
    return {
        "mensagem": "Bem-vindo à API Westeros!",
        "status": "online"
    }


app.include_router(personagens.router)
app.include_router(casas.router)
