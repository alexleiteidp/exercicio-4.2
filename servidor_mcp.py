"""MCP server da TODO list (Exercício 4.2 — IDP-TD 2026).

Expõe tools que um agente de IA pode chamar. Cada tool é implementada
chamando a API REST do Exercício 4.1 em http://localhost:8000.
"""
import logging

import httpx
from mcp.server.fastmcp import FastMCP

API = "http://localhost:8000"
mcp = FastMCP("tarefas-mcp", log_level="WARNING")
# Sem logs de requisição: o stdout/stderr precisa ficar limpo para o envelope JSON.
logging.getLogger("httpx").setLevel(logging.WARNING)


@mcp.tool()
def criar_tarefa(titulo: str) -> dict:
    """Cria uma tarefa na API e devolve o objeto criado."""
    resp = httpx.post(f"{API}/tarefas", json={"titulo": titulo}, timeout=10)
    resp.raise_for_status()
    return resp.json()


@mcp.tool()
def listar_tarefas() -> list:
    """Lista todas as tarefas cadastradas na API."""
    resp = httpx.get(f"{API}/tarefas", timeout=10)
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    mcp.run()  # transporte stdio por padrão
