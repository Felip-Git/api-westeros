from fastapi import FastAPI
from app.routers import personagens

app = FastAPI(
    title="API Westeros",
    description="API para gerenciamento de personagens e casas de Westeros.",
    version="1.0.0"
)


@app.get("/")
def inicio():
    return {
        "mensagem": "Bem-vindo à API Westeros!",
        "status": "online"
    }


app.include_router(personagens.router)