# Evaluation

The evaluation suite will include SQL-only, document-only, and hybrid questions.

Initial target: 30–50 curated cases with expected SQL behavior, expected source passages, and answer criteria. Track SQL execution correctness, retrieval relevance, citation precision, routing/tool selection, evidence sufficiency, task completion, latency, and token usage.

Use deterministic fixtures and mocked model responses in CI. Live-provider evaluations should be separately configured and must not be required for every test run.
