# Initial application data model

**Status:** Logical model only. Physical schema and migrations will be added when persistence is implemented.

## Entities

| Entity | Important fields | Notes |
|---|---|---|
| User | id, email, created_at | Identity supplied by authentication layer |
| Workspace | id, owner_user_id, name, created_at | Primary isolation boundary |
| WorkspaceMember | workspace_id, user_id, role | Enables future collaboration; enforce role checks |
| DataSource | id, workspace_id, name, dialect, encrypted_secret_ref, status | Never store plaintext credentials |
| DataSourceSchema | id, data_source_id, schema_name, table_name, metadata_json | Cache only permitted schema metadata |
| Document | id, workspace_id, filename, media_type, storage_key, status | Original file stored outside relational row |
| DocumentChunk | id, document_id, chunk_index, text, page_number, metadata_json | Chunk text inherits workspace scope through document |
| Embedding | id, chunk_id, embedding, model_id | Vector representation; pgvector planned |
| Conversation | id, workspace_id, created_by, title, created_at | Workspace-scoped |
| Message | id, conversation_id, role, content, created_at | User and assistant messages |
| Evidence | id, message_id, kind, source_ref, metadata_json | Points to SQL result/query or document chunk |
| QueryExecution | id, data_source_id, conversation_id, sql_hash, status, duration_ms, row_count | Avoid storing sensitive parameter values by default |
| IngestionJob | id, document_id, status, error_code, created_at, completed_at | Supports asynchronous parsing/indexing |

## Relationship overview

```mermaid
erDiagram
    USER ||--o{ WORKSPACE : owns
    WORKSPACE ||--o{ WORKSPACE_MEMBER : has
    USER ||--o{ WORKSPACE_MEMBER : joins
    WORKSPACE ||--o{ DATA_SOURCE : configures
    DATA_SOURCE ||--o{ DATA_SOURCE_SCHEMA : describes
    WORKSPACE ||--o{ DOCUMENT : contains
    DOCUMENT ||--o{ DOCUMENT_CHUNK : splits_into
    DOCUMENT_CHUNK ||--o| EMBEDDING : represented_by
    WORKSPACE ||--o{ CONVERSATION : contains
    CONVERSATION ||--o{ MESSAGE : contains
    MESSAGE ||--o{ EVIDENCE : cites
    DATA_SOURCE ||--o{ QUERY_EXECUTION : receives
    DOCUMENT ||--o{ INGESTION_JOB : processed_by
```

## Invariants

1. Every workspace-owned record is access-checked through its workspace relationship.
2. A document chunk cannot be retrieved outside the workspace of its parent document.
3. A conversation cannot cite evidence from a resource the caller cannot access.
4. Data-source secrets are encrypted or held by a dedicated secret manager; only a reference is stored in ordinary application tables.
5. Deleting a document removes or schedules deletion of its chunks, embeddings, and stored original.
6. Deleting a workspace triggers a defined cascade/retention workflow for its owned data.
7. Evidence references are immutable enough to support auditability; if source content changes, re-ingestion creates a new version or invalidates stale evidence.

## Design questions to resolve during implementation

- Whether workspace membership and role-based access are required in the first runnable release or can begin owner-only.
- Secret manager choice for local and hosted environments.
- Whether SQL query results are persisted, and if so, for how long.
- Document versioning and deletion semantics.
- Embedding model dimensions and migration strategy; do not hard-code a vector dimension before selecting the embedding model.
