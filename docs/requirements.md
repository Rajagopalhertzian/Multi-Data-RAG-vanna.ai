# Product requirements

**Product:** InsightFlow AI  
**Status:** Draft baseline for Phase 1

## 1. Problem and goal

People often need to investigate a question using both relational data and written material. Those sources live in separate tools, so users manually switch between SQL clients, spreadsheets, document search, and reporting tools.

InsightFlow AI aims to provide one workspace where a user can ask a question in natural language and receive an answer grounded in authorized database results and uploaded document evidence.

## 2. Target users and scope

The initial product is a general-purpose workspace for an individual or small team exploring their own connected data. It is not designed around one industry or a fixed business schema.

**In scope**
- Connect a supported SQL database using user-provided connection details.
- Inspect and select permitted schemas/tables for question answering.
- Upload documents and make their contents searchable.
- Ask questions requiring SQL, document retrieval, or both.
- Show relevant result tables, source citations, and concise explanations.
- Perform deterministic calculations and generate basic charts.
- Preserve conversation context within a user-owned workspace.
- Communicate limitations, failures, and insufficient evidence.

**Out of scope for the first release**
- Autonomous writes or mutations to connected customer databases.
- Arbitrary shell/code execution initiated by the model.
- Training or fine-tuning foundation models.
- Real-time streaming ingestion from every possible source.
- Complex enterprise administration, SSO, and multi-region deployment.
- Treating model output as authoritative without source evidence or validation.

## 3. Core user journeys

### Journey A — SQL question
1. User creates a workspace and configures a read-only SQL connection.
2. System validates connectivity and discovers permitted schema metadata.
3. User asks a natural-language question.
4. SQL subsystem proposes a query; backend validates and executes it under policy.
5. User sees an answer with result data and query provenance.

**Acceptance criteria**
- Invalid or disallowed SQL is rejected before execution.
- Query execution uses a read-only database identity where supported.
- Query timeouts and row limits are enforced by the backend.
- The answer reflects returned rows; it does not invent missing values.
- The user can inspect the executed SQL and tabular result.

### Journey B — Document question
1. User uploads a supported document.
2. System extracts text, records document metadata, chunks content, and indexes it.
3. User asks a question about the uploaded material.
4. System retrieves relevant passages and composes an answer.
5. User can open the cited document and locate the supporting passage.

**Acceptance criteria**
- Unsupported or unreadable files fail with a useful error.
- Each indexed chunk retains document and page/section provenance when available.
- Citations resolve to the source document and supporting location.
- The system says when retrieved evidence is insufficient.

### Journey C — Hybrid investigation
1. User asks a question requiring structured metrics and explanatory document context.
2. Orchestrator identifies the SQL and retrieval tasks.
3. SQL and document tools return separately attributable evidence.
4. Analysis combines the evidence without conflating their provenance.
5. Final response includes relevant metrics, document citations, and caveats.

**Acceptance criteria**
- SQL and retrieval can both be invoked for a single user request.
- Each claim can be traced to database output, a document citation, or an explicitly labeled inference.
- Conflicting or missing evidence is surfaced rather than silently reconciled.
- Numerical calculations are performed in deterministic code and tested.

## 4. Functional requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-01 | Workspace-scoped user sessions and conversations | Must |
| FR-02 | Register, validate, and manage SQL data-source connections | Must |
| FR-03 | Discover and expose only permitted database metadata | Must |
| FR-04 | Generate, validate, and execute read-only SQL | Must |
| FR-05 | Upload, parse, chunk, and index documents | Must |
| FR-06 | Retrieve relevant document passages with provenance | Must |
| FR-07 | Route requests to SQL, retrieval, or both | Must |
| FR-08 | Combine evidence and produce cited answers | Must |
| FR-09 | Display tabular results and basic charts | Should |
| FR-10 | Persist conversation and source references | Should |
| FR-11 | Export a report of an investigation | Could |
| FR-12 | Allow user feedback on answer quality | Could |

## 5. Non-functional requirements

- **Security:** secrets are not logged; workspace boundaries are enforced server-side; database execution is constrained.
- **Reliability:** external provider errors, timeouts, malformed model responses, and partial tool failures are handled explicitly.
- **Performance:** apply configurable limits to model calls, SQL runtime, result size, document size, and retrieval count.
- **Observability:** record request IDs, tool decisions, latency, failures, and token usage without logging sensitive content by default.
- **Maintainability:** provider, database, retrieval, and orchestration concerns have explicit interfaces.
- **Testability:** business logic and safety controls are testable without live LLM calls.
- **Portability:** local development should be possible with documented dependencies and Docker support.

## 6. Initial constraints and assumptions

- Initial SQL support will target a small set of SQLAlchemy-supported relational databases; SQLite is suitable for local learning and tests.
- PostgreSQL with pgvector is the planned shared persistence/vector store. It is not required to be fully deployed in Phase 1.
- Groq is the initial inference provider, behind an application-owned adapter.
- Vanna is used for the SQL generation subsystem, not as the overall application orchestrator.
- LangGraph is optional until workflow state, branching, retries, or resumability warrant it.
- Initial document formats should be deliberately limited (for example PDF, DOCX, and TXT) and expanded only with tests.

## 7. Definition of done for Phase 1

- Product scope and primary user journeys are documented.
- Functional and non-functional requirements have stable identifiers.
- Component responsibilities and trust boundaries are documented.
- Initial API boundaries and data entities are documented.
- Major technology choices and trade-offs have ADRs.
- Repository has an understandable structure and contribution/development notes.
