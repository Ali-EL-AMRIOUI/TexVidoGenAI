from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from app.api.routes_generate import router as generate_router
import os

app = FastAPI(title="GenAI Video Backend")

# Création des dossiers nécessaires si inexistants
os.makedirs("app/static/videos", exist_ok=True)
os.makedirs("app/static/assets/music", exist_ok=True)

# Pour que tu puisses voir tes vidéos dans ton navigateur
app.mount("/static", StaticFiles(directory="app/static"), name="static")

# Inclusion de ta route de génération
app.include_router(generate_router)

@app.get("/")
async def root():
    return {"message": "Serveur GenAI prêt sur Razer Blade 18"}