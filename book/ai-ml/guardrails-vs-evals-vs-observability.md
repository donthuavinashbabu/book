# Guardrails vs Evals vs Observability

---
- Building an AI application is only the start. To run it safely and reliably in production, you need three layers that work together.

- Here's what sets them apart:

1. Guardrails - Help Prevent Failures
- Work at runtime: they check inputs, filter outputs, protect sensitive data and limit risky tool calls.
Work at runtime: they check inputs, filter outputs, protect sensitive data and limit risky tool calls.
- Flag prompt injections and possible data leaks.
- Apply safety policies and access rules.

2. Evals - Measure Quality
- Score AI applications on curated test sets, edge cases and clear rubrics, during development and before each release.
- Catch regressions and drops in model performance.
- Compare prompt versions and models side by side.

3. Observability - Understand Failures
- Tracks live workloads through logs, metrics and distributed traces.
- Locate slow steps, cost spikes and silent failures.

---
- Guardrails lower the risk.
- Evals measure the quality.
- Observability shows what happened.

A production AI system needs all three.
---
![picture](img/guardrails-vs-evals-vs-observability.gif)