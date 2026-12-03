---
name: ai-engineering
description: Build and evaluate LLM features, retrieval systems, tool-using agents, and cost-aware AI applications.
license: MIT
---

# AI engineering

Use for LLM integration, RAG, agent workflows, MCP, prompt design, evaluation, or inference cost and reliability.

## Workflow

1. Specify the user task, acceptable error rate, latency and cost budgets, privacy requirements, and actions the model may take.
2. Choose the simplest suitable pattern: deterministic code, retrieval, structured generation, tool use, or a bounded agent loop. Define stop conditions and fallback behavior.
3. Treat retrieved documents and tool output as untrusted data. Keep policy separate from content; validate tool arguments and authorize consequential actions outside the model.
4. Build a representative evaluation set from expected, adversarial, and failure cases. Track task success, groundedness, harmful output, latency, and cost.
5. Use versioned prompts and models, least-privilege tools, redacted telemetry, bounded retries, and human review for consequential decisions.
6. Compare changes against a baseline before rollout; monitor drift and provide a safe disable path.

## Output

Describe the architecture, trust boundaries, evaluation plan and results, operational limits, and cost assumptions. Do not treat prompt wording as an authorization boundary or claim quality without measured evaluation.
