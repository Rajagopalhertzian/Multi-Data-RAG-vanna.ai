# ADR-003: Start with an application orchestrator; add graph orchestration when justified

- **Status:** Accepted
- **Date:** 2026-12-06

## Context

The product needs to coordinate SQL, document retrieval, deterministic analysis, and answer verification. A framework can help with stateful branching workflows, but introducing one too early adds concepts and duplicates responsibilities.

## Decision

Start with a small application-owned orchestrator and typed tool interfaces. Introduce LangGraph when persisted state, conditional branches, resumability, retries, or human approval checkpoints make it valuable.

## Consequences

- The initial system is easier to test and explain.
- Tool interfaces remain independent of the orchestration implementation.
- Vanna remains confined to SQL generation.
- A later LangGraph integration can coordinate existing services without moving database security policy into the graph.
- The project will not add separate agents solely to increase the agent count.
