# Tests

Planned test layers:

- Unit tests for SQL policy, routing, chunking, citation construction, and deterministic analysis.
- Integration tests for SQLAlchemy against disposable SQLite/PostgreSQL fixtures.
- Contract tests for API request/response schemas.
- End-to-end tests for SQL-only, document-only, and hybrid user journeys.
- Security tests for workspace isolation, unsafe SQL rejection, prompt-injection resistance, and secret redaction.

Tests should run without a live Groq API key by using fakes/mocks.
