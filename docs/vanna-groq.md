# Vanna 2.x + Groq learning runner

Vanna 2.x is a user-aware agent framework with an LLM service, tool registry, SQL runner, user resolver and agent memory. It is not the same API as Vanna 0.x. This repository includes a separate Vanna playground so you can learn its agent/tool model without making it a second orchestrator inside the main InsightFlow workflow.

## Run it

1. Set `GROQ_API_KEY` in `.env`.
2. Keep the local SQLite URL in `DATABASE_URL` for this learning runner.
3. Seed the database: `python scripts/seed_db.py`.
4. Start Vanna: `python scripts/run_vanna_agent.py`.
5. Open the server at `http://127.0.0.1:8001` (the Vanna server's routes/UI depend on the installed Vanna release).

The script uses Vanna's OpenAI-compatible LLM integration pointed at Groq, Vanna's `RunSqlTool`, `SqliteRunner`, local demo agent memory and a cookie/email user resolver. Check the Vanna docs if a future SDK release changes constructor signatures.

## Why a separate runner?

- Vanna is the SQL-agent subsystem and demonstrates tool registration, user resolution and tool memory.
- InsightFlow's application orchestrator remains responsible for deciding whether a question needs SQL, document retrieval or both.
- The main API uses its own SQLGlot validation + SQLAlchemy execution path as a transparent, testable baseline.
- Do not let two independent orchestrators both own the same hybrid workflow. A later integration can call Vanna behind the SQL service interface once its permissions and database runner are configured for the target deployment.

Reference: [Vanna 2.0 documentation](https://vanna.ai/docs) and [configuration guide](https://vanna.ai/docs/configure).
