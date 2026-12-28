"""API REST de gerenciamento de tarefas, com armazenamento em memória."""

from itertools import count

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="API de Tarefas")


class TarefaCriacao(BaseModel):
    titulo: str


class Tarefa(BaseModel):
    id: int
    titulo: str
    concluida: bool


# Store em memória: existe apenas enquanto o processo estiver em execução.
tarefas: dict[int, Tarefa] = {}
proximo_id = count(1)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/tarefas", status_code=201)
async def criar_tarefa(dados: TarefaCriacao) -> Tarefa:
    tarefa = Tarefa(id=next(proximo_id), titulo=dados.titulo, concluida=False)
    tarefas[tarefa.id] = tarefa
    return tarefa
