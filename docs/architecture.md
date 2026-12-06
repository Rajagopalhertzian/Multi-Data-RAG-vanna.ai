# System architecture

**Status:** Proposed logical architecture; implementation details will be validated in later phases.

## 1. High-level view

```mermaid
flowchart TD
    U[User] --> FE[React frontend]
    FE --> API[FastAPI API]
    API --> AUTH[Authentication and workspace authorization]
    API --> APP[Application service / orchestrator]
    APP --> ROUTE[Task routing]
    ROUTE --> SQL[Vanna SQL subsystem]
    ROUTE --> RAG[Document retrieval subsystem]
    ROUTE --> ANA[Deterministic analysis service]
    SQL --> DB[(User SQL database)]
    RAG --> STORE[(PostgreSQL + pgvector)]
    APP --> LLM[Groq provider adapter]
    APP --> VERIFY[Evidence and answer verification]
    VERIFY --> APP
    APP --> API
    API --> FE
```

The diagram is logical. It does not imply every request calls every component. Routing should select only the tools needed for the question.

## 2. Runtime request flow

1. **Authenticate and authorize.** Resolve the user and workspace. Confirm access to the requested data source and documents.
2. **Normalize request.** Validate input, load conversation context, and assign a request/correlation ID.
3. **Plan.** Classify the request as SQL, document retrieval, hybrid, or clarification. The plan is constrained to known tools.
4. **Execute tools.**
   - SQL: retrieve only relevant schema context; generate SQL through Vanna; validate policy; execute through SQLAlchemy.
   - Documents: retrieve relevant chunks from the workspace's indexed documents.
   - Analysis: use deterministic Python for arithmetic, aggregation, and chart-ready transformations.
5. **Verify evidence.** Check tool success, provenance, result shape, and whether evidence supports the intended answer. Do not treat an LLM self-check as a security boundary.
6. **Compose response.** Generate a structured answer containing claims, evidence references, caveats, and optional visualization specifications.
7. **Persist and observe.** Store conversation artifacts and operational metadata according to retention policy.

## 3. Component responsibilities

| Component | Owns | Must not own |
|---|---|---|
| React frontend | User interaction and rendering | Authorization decisions or database credentials |
| FastAPI/API layer | Request validation, authentication integration, response contracts | LLM reasoning or direct ad-hoc SQL generation |
| Application orchestrator | Tool selection, workflow state, sequencing, bounded retries | Direct database driver policy bypass |
| Vanna SQL adapter | SQL-oriented context and generation | Overall app routing or document retrieval |
| SQL execution service | Connection lifecycle, SQL policy, timeout/row limits, execution | Trusting model-generated SQL |
| Document service | Parsing, chunking, indexing, retrieval, provenance | Fabricating citations |
| Analysis service | Deterministic calculations and chart data | Hidden arbitrary code execution |
| Verification service | Evidence sufficiency and response consistency checks | Replacing authorization and SQL validation |
| LLM provider adapter | Model calls, structured output, provider-specific settings | Application policy or persistence ownership |

## 4. Trust boundaries and safety controls

- Treat user prompts, uploaded files, retrieved passages, schema comments, and model output as untrusted input.
- Never execute model-generated SQL without parsing/validation and policy checks.
- Initial connected-database mode is read-only. Block DDL, DML, multiple statements, and disallowed functions; enforce database-level read-only credentials as a second layer.
- Apply allowlists for schemas/tables and deny access to system/catalog data unless explicitly required.
- Enforce statement timeout, result row cap, response size cap, and connection limits.
- Keep connection secrets out of prompts, logs, frontend payloads, and error messages.
- Scope conversations, documents, embeddings, and data-source records to a workspace/user and enforce this in backend queries.
- Consider document prompt injection: retrieved text is evidence, not instructions. It must never change tool permissions or system policy.
- Do not let an LLM-generated plan authorize its own tools; the server validates every requested operation.
- Avoid storing raw query results or document text longer than necessary; define retention and deletion behavior before production use.

## 5. Orchestration strategy

Start with an application-owned orchestrator and explicit tool interfaces. The first version can be a straightforward Python service with typed request/response models and bounded control flow.

Introduce LangGraph only when the workflow requires meaningful persisted state, conditional branches, resumability, or robust human-in-the-loop checkpoints. Do not create separate autonomous agents for every function by default.

A useful tool contract is conceptually:
- `name`: stable tool identifier
- `description`: when it should be selected
- `input_schema`: validated structured input
- `execute(input, context)`: backend implementation
- `output_schema`: structured output with provenance and error state

## 6. Data ownership

- Application metadata, workspace records, conversations, document metadata, chunks, and embeddings belong to the application database.
- Original uploaded files belong to controlled object/file storage; the database stores metadata and a storage key.
- Connected customer databases remain externally owned. The app stores connection configuration securely and should not copy entire source databases.
- SQL result sets are transient by default; persist only what is required for conversation continuity or user-requested reports.

## 7. Deployment shape (later phase)

For local development, a Docker Compose environment may include API, PostgreSQL/pgvector, and Redis. Redis is optional and should be introduced only for a concrete need such as distributed caching, rate limiting, or queue coordination. The frontend can run separately during development.

Production deployment will require TLS, secret management, backups, migrations, resource limits, observability, and a documented data retention policy.
