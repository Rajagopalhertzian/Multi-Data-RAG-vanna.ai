# InsightFlow AI

**InsightFlow AI** is a general-purpose AI analyst and knowledge workspace. Users connect an authorized SQL database, upload documents, and ask questions that may require structured-data analysis, document retrieval, or both.

The goal is to produce useful, evidence-backed answers—not simply generate SQL or retrieve chunks. Answers should expose relevant data, cite document evidence, explain uncertainty, and optionally present charts or reports.

> **Project status:** Phase 1 — product definition and architecture. This repository is being built incrementally; the current documentation describes the intended design, not a claim that all components are implemented.

## Example

A user asks: *“What were the main trends in product sales, and what do the uploaded reports say about the reasons behind those trends?”*

The platform should:
1. Identify which parts require database analysis and which require document evidence.
2. Query only the connected data the user is authorized to access.
3. Retrieve relevant passages from the user's documents.
4. Calculate and compare results using deterministic code where appropriate.
5. Present a concise answer with SQL/data provenance, document citations, and a chart when useful.
6. State clearly when evidence is missing, conflicting, or insufficient.

## Product principles

- **Evidence over confidence:** distinguish retrieved facts, computed results, and model-generated interpretation.
- **Least privilege:** database credentials and user data are isolated; generated SQL is validated and constrained before execution.
- **Explicit boundaries:** the LLM proposes and explains; backend code enforces authorization, executes SQL, and performs deterministic calculations.
- **Useful orchestration:** use a small orchestrator and specialized tools. Do not add agents solely to claim a multi-agent architecture.
- **Evaluated behavior:** test SQL correctness, retrieval quality, citations, routing, safety, and end-to-end task completion.

## Intended architecture

- **Frontend:** React application for chat, data-source setup, document upload, result inspection, citations, and visualizations.
- **API:** Python + FastAPI for authentication boundaries, request validation, and application services.
- **SQL subsystem:** SQLAlchemy for database connectivity and controlled execution; Vanna 2.x as the Text-to-SQL subsystem.
- **Knowledge subsystem:** document parsing, chunking, embeddings, and vector retrieval (PostgreSQL + pgvector as the planned shared persistence layer).
- **Orchestration:** an application-level orchestrator coordinating SQL, retrieval, analysis, and verification. LangGraph may be introduced when stateful multi-step workflows justify it.
- **Inference:** Groq API, accessed through a provider adapter so model/provider changes do not leak across the application.
- **Quality and operations:** automated evaluation, tests, structured logs, tracing, Docker, and CI.

See [Architecture](docs/architecture.md), [Requirements](docs/requirements.md), [API boundaries](docs/api-contract.md), [Initial data model](docs/data-model.md), and [Architecture decisions](docs/decisions/).

## Repository map

```text
backend/          API, application services, SQL and knowledge subsystems
frontend/         React client (planned)
docs/             requirements, architecture, API contracts, decisions
evaluation/       evaluation datasets, metrics, and harness (planned)
infrastructure/   local development and deployment assets (planned)
tests/            automated tests
```

## Development status

| Phase | Scope | Status |
|---|---|---|
| 1 | Requirements, architecture, contracts, initial data model | In progress |
| 2 | SQLAlchemy connectivity, sample database, Vanna + Groq, safe SQL | Not started |
| 3 | Document ingestion, embeddings, vector retrieval, citations | Not started |
| 4 | Orchestration and multi-step workflows | Not started |
| 5 | Evidence fusion, analysis, verification, charts/reports | Not started |
| 6 | React user experience | Not started |
| 7 | Security hardening, evaluation, observability | Not started |
| 8 | Deployment and portfolio demo | Not started |

## Local setup

Implementation-specific setup instructions will be added with Phase 2. Do not put API keys or database passwords in source control. A future `.env.example` will document required configuration without containing secrets.

## Security note

This is a portfolio project under active development, not a production-ready service. Do not connect sensitive or production databases until authentication, tenant isolation, credential handling, query controls, and audit logging have been implemented and reviewed.
