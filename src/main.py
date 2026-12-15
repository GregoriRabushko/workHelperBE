from fastapi import FastAPI
from src.routers import root, health, equipment

app = FastAPI()

app.include_router(root.router)
app.include_router(health.router)
app.include_router(equipment.router)