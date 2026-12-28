"""API REST de gerenciamento de tarefas, com armazenamento em memória."""

from fastapi import FastAPI

app = FastAPI(title="API de Tarefas")


@app.get("/health")
async def health():
    return {"status": "ok"}
