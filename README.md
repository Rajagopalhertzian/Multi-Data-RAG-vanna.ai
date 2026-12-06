# InsightFlow AI — AI Analyst & Knowledge Agent Platform

Ask questions across a SQL database and uploaded documents. InsightFlow routes questions to structured-data analysis, document retrieval, or both, then synthesizes evidence into an answer.

## Implemented foundation

- FastAPI backend and React/Vite starter interface.
- Groq inference through its OpenAI-compatible API.
- SQLAlchemy models, SQLite learning database and sample-data seeder.
- Groq Text-to-SQL baseline with SQLGlot read-only validation and SQLAlchemy execution.
- Vanna 2.x + Groq standalone SQL-agent learning runner (port 8001).
- PDF/TXT/MD ingestion, chunking, Sentence Transformers embeddings and persistent Chroma retrieval.
- SQL / documents / hybrid routing and evidence-aware answer synthesis.
- Docker, GitHub Actions test workflow and starter automated tests.

## Quick start

Requirements: Python 3.11+, Node.js 18+ (frontend), and a Groq API key.

```bash
cp .env.example .env
# Add GROQ_API_KEY to .env
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python scripts/seed_db.py
uvicorn backend.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the API and `http://127.0.0.1:8000` for the health/root response.

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Open the Vite URL (usually `http://localhost:5173`).

## Learn Vanna 2.x + Groq

With `GROQ_API_KEY` configured and the SQLite sample DB seeded:

```bash
python scripts/run_vanna_agent.py
```

This starts the standalone Vanna learning server on port 8001. See [Vanna + Groq guide](docs/vanna-groq.md). The runner currently expects SQLite. The main application uses its own SQLAlchemy/SQLGlot baseline so its hybrid SQL+RAG orchestrator remains explicit; Vanna is isolated as the SQL-agent subsystem to avoid competing orchestrators.

## API

- `GET /api/v1/health`
- `POST /api/v1/chat` — JSON body: `{"question":"What are the top products by revenue?"}`
- `POST /api/v1/documents` — multipart file upload; PDF, TXT and Markdown accepted.

## Architecture and design

Read [requirements](docs/requirements.md), [architecture](docs/architecture.md), [API contract](docs/api-contract.md), [data model](docs/data-model.md), and [architecture decisions](docs/decisions/).

## Validation

```bash
pytest
ruff check backend tests scripts
```

The CI workflow runs tests. Install frontend dependencies and run `npm run build` from `frontend/` to validate the UI bundle.

## Known limitations — do not treat this as production-ready

- The Vanna runner uses Vanna's demo memory and cookie/email resolver; replace them with durable, authenticated, user-scoped implementations before deployment.
- Chroma and the local embedding model are for learning; use managed PostgreSQL + pgvector/object storage for shared deployments.
- The SQL baseline is read-only and AST-validated, but production systems also need per-user database credentials, strict table/column allowlists, query timeouts, row-level controls and audit logs.
- The API currently has no authentication or tenant isolation. Do not connect sensitive production databases.
- The current answer flow returns document snippets as evidence; formal page/section citation extraction and hybrid evaluation need additional work.

## Project phases

| Phase | Focus | Status |
|---|---|---|
| 1 | Product requirements, architecture, API and data model | Documented |
| 2 | SQLAlchemy database, Groq SQL, Vanna learning runner, SQL safety | Starter implemented |
| 3 | Document ingestion, embeddings and vector retrieval | Starter implemented |
| 4 | SQL / RAG / hybrid orchestration | Starter implemented |
| 5 | Evidence synthesis and answer verification | Basic synthesis implemented; formal verifier/evals pending |
| 6 | React chat and document upload UI | Starter implemented |
| 7 | Auth, tenant isolation, observability and hardened evaluation | Pending |
| 8 | Production deployment, monitoring and portfolio demo | Starter Docker/CI; deployment pending |

This is an actively developed portfolio learning project. Verify dependency compatibility and run the tests in your environment before relying on it.
