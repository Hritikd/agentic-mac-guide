# Agentic Mac session handoff

Snapshot: December 2026. Goal: a useful, local-first agentic Mac with bounded tools and optional cloud inference. This is a progress handoff, not proof of a safe unattended system.

## Local inference
LM Studio serves Qwen3.5 2B locally with a 65,536-token context; Hermes was aligned to that context. One fresh tool-free prompt returned OK. The response took over 47 seconds, with yellow memory pressure and swap observed. A terminal smoke test showed no verifiable tool call or stdout, so tool execution remains unproven.

## Safety and routing
Hermes is configured for local host tools without isolation. Manual approvals and redaction are not a sandbox. No workspace was set in the inspected UI; do not enable unattended work on this basis.

## Together connection
The GUI and CLI custom-endpoint validation failed with a model-list parsing error. A documented named provider entry was prepared, but the connection and key environment are unverified. Local LM Studio remains primary; do not enable paid fallback or automatic routing. Auto-recharge was unchecked when inspected; metering lag can still matter.

## Agent Hub prototypes
Codex reported local retrieval and CLI tests passing 14/14, simulated adapter contracts 9/9, and project citations matching 5/5. Live Qwen inference and Hermes orchestration were not verified. A separate complaint-review fixture passed 49 checks; a mock research swarm passed 53/53 offline tests. These are Codex reports, not independent validation or a deployed multi-agent system.

## Next steps
Review the focused offline Hermes parser fix and tests before applying or claiming success. Prove local tool execution, then integrate one Hub and run a bounded end-to-end job with citations and recovery checks. Establish workspace isolation, approvals, resource and spending limits before any scheduled pilot. Compare providers on task quality, latency and cost; free tiers are capped.
## Observability and setup checks
LangSmith is on the Developer Free plan with a $0/month trace limit and 5,000 free traces. No API key was created and tracing was not configured. Cloud traces can include prompts, outputs and metadata; scope and authorize them before enabling.

Current Hermes documentation describes NVIDIA NeMo Relay for local traces and optional OpenTelemetry export. Installed capability and exporter configuration remain unverified.

hermes doctor automatically started API connectivity checks and was interrupted. It was not an offline-only check and did not establish Relay status.

Codex reproduced the Together model-list parser error with offline fixtures, but stopped before a final report and successful post-change tests. Inspect the filesystem and verify tests before applying or claiming a fix.
## Sandbox runtime smoke checks

Anthropic Sandbox Runtime 0.0.84 was installed from the official npm package. With a temporary fictional fixture policy, allowed file reads and writes succeeded, a denied read and an outside write were blocked, and a curl request to a domain outside the empty allowlist received a proxy 403. These bounded checks are not proof of complete isolation. No Hermes integration or production sandbox policy has been verified or enabled.
