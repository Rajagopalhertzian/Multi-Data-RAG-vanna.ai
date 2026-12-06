# ADR-002: Use Vanna with SQLAlchemy for the SQL subsystem

- **Status:** Accepted for initial implementation
- **Date:** 2026-12-06

## Context

The application needs natural-language-to-SQL capability while retaining explicit control over database connections and execution safety.

## Decision

Use Vanna 2.x as the Text-to-SQL subsystem and SQLAlchemy as the application database connectivity/execution layer. Keep them behind an application-owned SQL service interface.

Vanna is not the overall application agent or orchestrator. The backend owns connection authorization, SQL validation, execution policy, timeouts, and result limits.

## Consequences

- Vanna version-specific APIs are isolated in an adapter and verified with a small integration test before broad use.
- SQLAlchemy provides a consistent connection/execution boundary for supported SQL dialects.
- The backend validates generated SQL and uses read-only database permissions where possible.
- No model-generated statement is executed merely because Vanna returned it.
- Initial development can use SQLite fixtures; broader dialect support requires dedicated tests.
