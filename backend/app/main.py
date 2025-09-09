from fastapi import FastAPI
from .db import create_db_and_tables
from .routers import health, generate, poems

app = FastAPI(title="Pashto Poetry Explorer", version="0.1.0")

app.include_router(health.router)
app.include_router(generate.router)
app.include_router(poems.router)


@app.on_event("startup")
def on_startup():
    create_db_and_tables()


@app.get("/", tags=["system"])
def root():
    return {"name": "Pashto-Poetry-Explorer", "status": "ready"}
