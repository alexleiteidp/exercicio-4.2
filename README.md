# Exercício 4.2 — MCP server local que consome a API (4.1)

**Aluno:** Alexander Andrade Leite
**Disciplina:** IDP-TD 2026

---

## O que este projeto faz

Um **MCP server local** que expõe tools para um agente de IA criar e listar tarefas. As tools são implementadas chamando a **API REST do Exercício 4.1** (`http://localhost:8000`, repositório [exercicio-4.1](https://github.com/alexleiteidp/exercicio-4.1)).

```
Agente / LLM ──MCP──▶ servidor_mcp.py ──HTTP──▶ API 4.1
```

## Estrutura

- [servidor_mcp.py](servidor_mcp.py): MCP server com as tools `criar_tarefa` e `listar_tarefas`
- [cliente_teste.py](cliente_teste.py): sobe o server via stdio, exercita as tools e imprime o envelope JSON
- [requirements.txt](requirements.txt): `mcp<2`, `httpx`
- [`.autograde-exercise`](.autograde-exercise): um arquivo com esse nome e o conteúdo `4.2`

## Tools expostas

| Tool | Assinatura | O que faz |
|---|---|---|
| `criar_tarefa` | `criar_tarefa(titulo: str) -> dict` | `POST /tarefas` na API e devolve a tarefa criada |
| `listar_tarefas` | `listar_tarefas() -> list` | `GET /tarefas` na API e devolve a lista |

## Como rodar

```bash
# Terminal A — API do 4.1 (reinicie para o store ficar limpo)
uvicorn app.main:app --port 8000

# Terminal B — neste repo
pip install -r requirements.txt
python cliente_teste.py
```

## Como validar

Com a API do 4.1 no ar:

```bash
autograde validar 4.2
```

## Decisões de implementação

- **`mcp<2`:** a versão 2.x do SDK renomeou o `FastMCP` (agora `MCPServer`). Fixei a série 1.x para seguir o esqueleto do tutorial.
- **Saída limpa:** o autograder lê o stdout e o stderr juntos. Por isso o server roda com `log_level="WARNING"` e o log do `httpx` fica em `WARNING`. O cliente também manda o stderr do server para o nulo, e o stdout traz só o envelope JSON.
- **Leitura do resultado das tools:** o cliente lê primeiro o `structuredContent` (no qual o FastMCP embrulha listas em `{"result": [...]}`) e, se ele não existir, lê o texto JSON do `content`. Assim o envelope sai igual em versões diferentes do SDK.
- **Mesmo Python:** o cliente sobe o server com `sys.executable`, para não depender de qual `python` está no PATH.

## Reflexão — o que o MCP abstraiu

O MCP tornou irrelevante para quem chama a tool **todo o detalhe HTTP da API**: URL, porta, verbo (`POST`/`GET`), cabeçalho `Content-Type`, formato do corpo e códigos de status. O agente só precisa saber que existe `criar_tarefa(titulo)` e o que ela devolve.
