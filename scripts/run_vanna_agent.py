"""Standalone Vanna 2.x SQL-agent learning server.

Run after scripts/seed_db.py:
    python scripts/run_vanna_agent.py

The Vanna playground is intentionally isolated on port 8001. The main InsightFlow
API keeps its own orchestrator and SQL policy boundary on port 8000.
"""
from pathlib import Path
from urllib.parse import unquote, urlparse

from vanna import Agent
from vanna.core.registry import ToolRegistry
from vanna.core.user import CookieEmailUserResolver
from vanna.integrations.local.agent_memory import DemoAgentMemory
from vanna.integrations.openai import OpenAILlmService
from vanna.integrations.sqlite import SqliteRunner
from vanna.servers.fastapi import VannaFastAPIServer
from vanna.tools import RunSqlTool

from backend.core.config import settings


def sqlite_path() -> str:
    parsed = urlparse(settings.database_url)
    if parsed.scheme != "sqlite":
        raise RuntimeError("The Vanna learning runner currently expects a SQLite DATABASE_URL.")
    path = unquote(parsed.path)
    return str(Path(path.lstrip("/") if path.startswith("/") and not path.startswith("///") else path))


def build_agent() -> Agent:
    if not settings.groq_api_key:
        raise RuntimeError("Set GROQ_API_KEY in .env before starting Vanna.")
    llm = OpenAILlmService(
        api_key=settings.groq_api_key,
        model=settings.groq_model,
        base_url="https://api.groq.com/openai/v1",
    )
    tools = ToolRegistry()
    tools.register_local_tool(
        RunSqlTool(sql_runner=SqliteRunner(database_path=sqlite_path())),
        access_groups=["admin", "user"],
    )
    return Agent(
        llm_service=llm,
        tool_registry=tools,
        user_resolver=CookieEmailUserResolver(),
        agent_memory=DemoAgentMemory(),
    )


if __name__ == "__main__":
    server = VannaFastAPIServer(build_agent())
    server.run(host="127.0.0.1", port=8001)
