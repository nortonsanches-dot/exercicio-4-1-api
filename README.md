# Exercício 4.1 — API REST de uma aplicação de TODO list (POST/GET/PUT)

**Aluno:** _Seu Nome Completo Aqui_
**Disciplina:** IDP-TD 2026
**Framework usado:** FastAPI + Uvicorn

---

## O que esta API faz

API REST que serve de **backend de uma aplicação de TODO list** — gerencia
**tarefas** (`{id, titulo, concluida}`), com armazenamento em memória, rodando em
`http://localhost:8000`. Implementa POST (criar), GET (ler) e
PUT (atualizar), seguindo o contrato do tutorial do exercício 4.1.

## Estrutura

- [app/main.py](app/main.py) — implementação da API
- [app/\_\_init\_\_.py](app/__init__.py) — marca `app` como pacote Python
- [requirements.txt](requirements.txt) — dependências (`fastapi`, `uvicorn`)
- [`.autograde-exercise`](.autograde-exercise) — marcador do autograder (conteúdo: `4.1`)

## Como rodar

Requer Python 3.10 ou superior. Crie e ative o ambiente virtual:

```bash
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Linux/macOS
source .venv/bin/activate
```

Instale as dependências e inicie a API:

```bash
pip install -r requirements.txt
uvicorn app.main:app --port 8000
```

A documentação interativa fica em `http://localhost:8000/docs`.

## Como validar

Com a API rodando (recém-reiniciada, store vazio), em outro terminal dentro do repo:

```bash
autograde validar 4.1
```

## Endpoints

| Método | Rota | Descrição |
|---|---|---|
| GET | `/health` | liveness — `{"status":"ok"}` |
| POST | `/tarefas` | cria tarefa a partir de `{"titulo": "..."}` (201) |
| GET | `/tarefas/{id}` | lê uma tarefa (404 se não existe) |
| GET | `/tarefas` | lista todas |
| PUT | `/tarefas/{id}` | atualiza `titulo` e `concluida` (404 se não existe) |

## Decisões de implementação

- **Framework:** o FastAPI valida a entrada a partir dos tipos declarados e gera
  a documentação automaticamente. Corpo inválido ou incompleto recebe `422`.
- **Store:** um dicionário `{id: tarefa}` em memória, com acesso direto pelo `id`.
  Os dados são perdidos quando o processo termina, como pede o contrato.
- **`id`:** gerado por um contador iniciado em 1, independente do tamanho do
  dicionário. O cliente não informa o `id`.
- **Modelos separados:** criação (`titulo`), atualização (`titulo` e `concluida`)
  e resposta (`id`, `titulo` e `concluida`) têm modelos próprios. Assim, toda
  tarefa nasce com `concluida: false`.
- **404:** a função `buscar_ou_404` centraliza a verificação usada por GET e PUT.
- **Concorrência:** as rotas são `async` e não têm `await` no meio das alterações,
  portanto cada uma executa por inteiro antes da próxima. Isso vale para um único
  processo; com vários workers, cada um teria seu próprio dicionário.
