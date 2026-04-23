from fastapi import FastAPI
from routes.characters import router as characters_router
from routes.battle import router as battle_router

app = FastAPI(
    title="RPG Battle API",
    description="API REST para gestión de personajes y simulación de batallas en un juego de rol",
    version="1.0.0"
)

app.include_router(characters_router, prefix="/characters", tags=["Personajes"])
app.include_router(battle_router, prefix="/battle", tags=["Batallas"])

@app.get("/")
def root():
    return {"message": "Bienvenido a la API de RPG Battles", "version": "1.0.0"}
