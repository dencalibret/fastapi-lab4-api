from fastapi import FastAPI
from src.external_api.router import router as external_router

app = FastAPI(title="Lab 4 – External API + Docker")

app.include_router(external_router)

@app.get("/")
def root():
    return {"message": "FastAPI Lab 4 — everything works!"}