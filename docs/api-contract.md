# API boundaries

**Status:** Initial REST contract proposal. Exact schemas and authentication mechanism will be implemented and versioned with the API.

Base path: `/api/v1`

## Design rules

- JSON request/response bodies unless an endpoint explicitly handles file upload.
- Workspace authorization is enforced by the server; a workspace ID in a URL is not proof of access.
- Use stable opaque IDs rather than exposing database credentials or internal storage paths.
- Return consistent error envelopes with a request ID.
- Long-running ingestion may return a job ID and expose job status.
- Never expose raw secrets in create/list/get responses.

## Initial endpoints

| Method | Path | Purpose |
|---|---|---|
| POST | `/workspaces` | Create a workspace |
| GET | `/workspaces` | List workspaces visible to caller |
| POST | `/workspaces/{workspace_id}/data-sources` | Register and validate a SQL connection |
| GET | `/workspaces/{workspace_id}/data-sources` | List authorized data sources (redacted) |
| GET | `/workspaces/{workspace_id}/data-sources/{source_id}/schema` | Discover permitted schema metadata |
| POST | `/workspaces/{workspace_id}/documents` | Upload a document |
| GET | `/workspaces/{workspace_id}/documents` | List documents and ingestion status |
| GET | `/workspaces/{workspace_id}/documents/{document_id}` | Get document metadata/status |
| POST | `/workspaces/{workspace_id}/chat` | Submit a question |
| GET | `/workspaces/{workspace_id}/conversations` | List conversations |
| GET | `/workspaces/{workspace_id}/conversations/{conversation_id}` | Get conversation messages |
| GET | `/health` | Liveness/readiness (separated in implementation) |

## Chat request (illustrative)

```json
{
  "conversation_id": null,
  "data_source_id": "opaque-source-id",
  "message": "Compare monthly sales with the reasons discussed in the uploaded reports.",
  "document_ids": ["opaque-document-id"]
}
```

The server must verify that all referenced resources belong to a workspace the caller can access.

## Chat response (illustrative)

```json
{
  "conversation_id": "opaque-conversation-id",
  "answer": "Sales increased in the first quarter ...",
  "claims": [
    {
      "text": "Sales increased in the first quarter.",
      "evidence_ids": ["evidence-sql-1"],
      "claim_type": "computed"
    },
    {
      "text": "The report attributes the increase to ...",
      "evidence_ids": ["evidence-doc-1"],
      "claim_type": "document_supported"
    }
  ],
  "evidence": [
    {
      "id": "evidence-sql-1",
      "kind": "sql_result",
      "label": "Monthly sales aggregation",
      "query_id": "opaque-query-id"
    },
    {
      "id": "evidence-doc-1",
      "kind": "document_chunk",
      "document_id": "opaque-document-id",
      "page": 4,
      "excerpt": "..."
    }
  ],
  "visualization": null,
  "warnings": []
}
```

This is a contract sketch, not a final response schema. In particular, excerpts should be length-limited and access-checked.

## Error envelope

```json
{
  "error": {
    "code": "QUERY_REJECTED",
    "message": "The requested query is not permitted.",
    "request_id": "opaque-request-id"
  }
}
```

Do not return stack traces, provider credentials, raw connection strings, or sensitive SQL parameters to clients.

## Initial error codes

- `VALIDATION_ERROR`
- `UNAUTHENTICATED`
- `FORBIDDEN`
- `RESOURCE_NOT_FOUND`
- `DATA_SOURCE_CONNECTION_FAILED`
- `QUERY_REJECTED`
- `QUERY_TIMEOUT`
- `DOCUMENT_PARSE_FAILED`
- `INGESTION_FAILED`
- `MODEL_PROVIDER_ERROR`
- `INSUFFICIENT_EVIDENCE`
- `RATE_LIMITED`
- `INTERNAL_ERROR`

## API implementation notes

- Use Pydantic models for request and response validation.
- Keep provider-specific payloads behind service adapters.
- Use multipart upload with explicit file size/type limits.
- Add pagination to list endpoints before data volume grows.
- Authentication provider and token/session strategy remain an implementation decision for the security phase.
