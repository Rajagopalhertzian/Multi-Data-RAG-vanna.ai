# ADR-001: Use Groq as the initial inference provider

- **Status:** Accepted for initial implementation
- **Date:** 2026-12-06

## Context

The project needs an LLM provider for planning/classification, SQL generation support, and answer composition. The initial portfolio implementation should have a low-friction provider integration while avoiding provider lock-in.

## Decision

Use Groq for initial inference. All application code calls an application-owned provider interface rather than importing provider SDK calls throughout the codebase.

## Consequences

- Provider-specific configuration and response handling stay in one adapter.
- Model names are configuration, not constants scattered across services.
- Tests can substitute a fake provider without network access.
- Rate limits, context windows, structured-output support, and model availability must be checked against the chosen model at implementation time.
- Changing provider later should require adapter/configuration changes, not redesigning the application.
