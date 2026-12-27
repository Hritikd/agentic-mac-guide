# Agentic Mac: a practical starting point

This repository records a staged Apple Silicon agent setup, its research and small checks. It is a reference and work in progress, not a claim of autonomous or offline operation. The source apps and models have their own licenses and costs; a local model endpoint alone is not a security or network boundary.

## Start here
1. Define a small task, its input, expected output and stop condition. Work in a dedicated folder with fictional or redacted material first.
2. Choose a model and runtime deliberately. Check the actual provider, model ID, fallback, tool approvals and any billing before every live run. Keep credentials and personal files out of the workspace.
3. Run a simple baseline before adding tools or multiple agents. Inspect the final answer, tool trace and file state separately. Repeat with a missing-information case and record failures.
4. Add complexity only when a comparable evaluation shows an improvement. Keep consequential actions under human review.

## Practical use cases
- Compare two supplied excerpts: ask for a recommendation, cite A or B for each claim, flag conflicts and name the missing fact that would change the answer. Check every citation against the excerpts.
- Prepare a meeting brief: use fictional notes first; ask for a short agenda, owners, deadlines and unresolved questions. Compare the output to the notes and keep unknowns explicit.
- Check a local text model: use the fictional Project Cedar prompt in the detailed reference. The expected answer is owner Maya, deadline Tuesday and budget not specified. This tests a short answer only, not tool use or privacy.
- Test an evaluation harness: use known positive and intentionally failing controls. A passing assertion checks the harness wiring, not the factual accuracy of an agent.

## Verified and still open
On one M3 Mac with 24 GB unified memory, Qwen3.5-2B-MLX produced the expected answer to one short fictional chat at 4K context. Hermes was installed and reconnected, and two local endpoint entries were saved. The endpoints and live agent tool use remain untested. A fictional citation-format positive/negative pair and a Promptfoo Echo fixture exercised their respective checks; neither is a live-agent benchmark.
Speech, OCR, image and reranking weights were downloaded separately. Kokoro initialization failed in a bounded trial; Whisper, OCR, image generation and retrieval have not been functionally verified. Downloaded weights are not automatically connected to an orchestrator. See the current-status appendix in agentic-mac-guide-draft.md for the precise results and known limits.

## Reference and sources
The detailed reference records the setup history, commands used for bounded checks, model constraints, repository research and next tests. Time-specific historical notes may be superseded by its current-status appendix.
- Anthropic, Building effective agents: https://www.anthropic.com/research/building-effective-agents
- OpenAI, A practical guide to building agents: https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf
- Hermes documentation: https://hermesagent.com/docs/
- LM Studio tool use: https://lmstudio.ai/docs/developer/openai-compat/tools

Review upstream licenses, provider pricing and current documentation before use. No credentials, model weights or personal files are included here.

## Supporting workspace
- [Agent Hub starting guide](agent-hub/START-HERE.md) contains bounded examples and links to the fictional offline evaluation.
- [Agent Hub research notes](agent-hub/Agent%20skills%20research.md) are a historical reading map. Time-specific status there is superseded by the current-status appendix in the detailed reference.
- [Offline evaluation](agent-hub/evals/README.md) includes the fictional brief, answer key, scorer and tests. It tests scoring logic, not live-model or multi-agent reliability.