from fastapi import FastAPI
from src.routers import root

app = FastAPI()

app.include_router(root.router)