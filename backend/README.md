# Backend

Python/FastAPI application. Planned boundaries:

- `api/`: HTTP routers and dependency wiring.
- `core/`: settings, logging, and cross-cutting concerns.
- `services/`: application use cases and orchestration.
- `sql/`: Vanna adapter, SQLAlchemy connections, and SQL policy.
- `knowledge/`: document parsing, chunking, embeddings, and retrieval.
- `schemas/`: Pydantic API contracts.

Keep provider SDK calls and database-specific logic behind adapters. Security policy belongs in backend services, not in prompts.
