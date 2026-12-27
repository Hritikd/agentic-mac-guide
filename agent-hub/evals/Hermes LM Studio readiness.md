# Hermes + LM Studio readiness checks

This is a preflight guide, not evidence that a particular machine has passed a Hermes tool-use or isolation test. A successful LM Studio chat or retrieval smoke test does not establish Hermes routing, tool execution, network isolation, or safe multi-agent capacity.

## Context is an actual capacity, not a label

The Hermes provider guide says agent use with tools requires at least 64,000 tokens and that smaller windows are rejected at startup. The system prompt, tool schemas, and working conversation all consume that budget. Verify the context actually served by the endpoint; do not merely advertise a larger value to bypass a guard.

For LM Studio, the guide says Hermes preserves the context of an already-loaded instance and uses the context LM Studio reports after loading. A changed model context requires a reload. Estimate-only can provide a resource estimate without loading a model, but a low-confidence estimate is not proof that a larger context will fit or remain responsive under load.

## Bound the execution environment

Hermes documents the local terminal backend as host execution without isolation. A separate agent profile or working directory is not a filesystem sandbox. Review the effective actions, backend, workspace mounts, credentials, fallback routes, and network policy for the actual session before any tool trial. A container alone is not proof of egress denial.

Use a disposable synthetic fixture and a narrow tool allowlist for the first test. Preserve active work, observe memory pressure before and during the trial, and stop on yellow or red pressure, worsening swap activity, unexpected loads, remote routing, or scope changes. Do not infer safe parallelism from a single successful request.

## Evidence to record

Record the model and actual served context, endpoint and fallback configuration, enabled tools and execution boundary, memory-pressure conditions, fixture and expected result, observed tool call and output, and any failure or stop condition. Keep private prompts, credentials, personal paths, and raw logs out of a public report. Distinguish vendor guidance, configuration evidence, and observed results.

Sources: [Hermes providers](https://hermesagent.com/docs/integrations/providers), [Hermes security](https://hermesagent.com/docs/user-guide/security), [Hermes profiles](https://hermesagent.com/docs/user-guide/profiles), and [LM Studio offline operation](https://lmstudio.ai/docs/app/offline).
