"""API REST de gerenciamento de tarefas, com armazenamento em memória."""

from itertools import count

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="API de Tarefas")


class TarefaCriacao(BaseModel):
    titulo: str


class TarefaAtualizacao(BaseModel):
    titulo: str
    concluida: bool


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


def buscar_ou_404(tarefa_id: int) -> Tarefa:
    if tarefa_id not in tarefas:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefas[tarefa_id]


@app.get("/tarefas")
async def listar_tarefas() -> list[Tarefa]:
    return list(tarefas.values())


@app.get("/tarefas/{id}")
async def obter_tarefa(id: int) -> Tarefa:
    return buscar_ou_404(id)


@app.put("/tarefas/{id}")
async def atualizar_tarefa(id: int, dados: TarefaAtualizacao) -> Tarefa:
    tarefa = buscar_ou_404(id)
    tarefa.titulo = dados.titulo
    tarefa.concluida = dados.concluida
    return tarefa
