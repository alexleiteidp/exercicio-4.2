"""Cliente de teste do MCP server (Exercício 4.2).

Sobe o servidor_mcp.py via stdio, lista as tools, chama criar_tarefa e
listar_tarefas e imprime no stdout UM único envelope JSON (e nada mais).
"""
import asyncio
import json
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

SERVIDOR = Path(__file__).with_name("servidor_mcp.py")


def _conteudo(resultado):
    """Extrai o valor devolvido pela tool, qualquer que seja a versão do SDK."""
    estruturado = getattr(resultado, "structuredContent", None)
    if isinstance(estruturado, dict):
        # FastMCP embrulha retornos que não são objeto em {"result": ...}
        if set(estruturado) == {"result"}:
            return estruturado["result"]
        return estruturado
    textos = [c.text for c in resultado.content if getattr(c, "type", "") == "text"]
    valores = [json.loads(t) for t in textos]
    if len(valores) == 1:
        return valores[0]
    return valores


async def main() -> dict:
    # sys.executable garante que o servidor rode no mesmo Python do cliente.
    params = StdioServerParameters(command=sys.executable, args=[str(SERVIDOR)])
    # Logs do servidor vão para o nulo: o autograder lê stdout e stderr juntos.
    with open(os.devnull, "w") as nulo:
        return await _executar(params, nulo)


async def _executar(params, nulo) -> dict:
    async with stdio_client(params, errlog=nulo) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            nomes = [t.name for t in tools.tools]

            criar = await session.call_tool("criar_tarefa", {"titulo": "tarefa via mcp"})
            listar = await session.call_tool("listar_tarefas", {})

            listar_resultado = _conteudo(listar)
            if isinstance(listar_resultado, dict):
                listar_resultado = [listar_resultado]

            return {
                "tools": nomes,
                "criar_resultado": _conteudo(criar),
                "listar_resultado": listar_resultado,
            }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(main()), ensure_ascii=False))
