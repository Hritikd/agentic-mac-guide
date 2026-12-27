> Status: evolving reference, not a finished autonomous setup. The current-status appendix supersedes older time-specific trial notes. Verify local routing, permissions, memory and costs before running a live agent.

# An Agentic Mac: a practical starting point

> Draft for review. Setup and publication are not complete. Do not treat the local agent paths below as verified until their tests pass.

This guide describes a small, inspectable agent workspace on Apple silicon: a human-led coding/research workflow, an offline evaluation, and a planned local-model tool-use trial. It is not a claim of autonomous, system-wide access. Use fictional or redacted material first, verify results, and keep external actions under human review.

## 1. Choose the job before the tool

- For a scoped development or research task, define the desired outcome, relevant files, constraints and a check. Ask for a plan first when the task is ambiguous.
- For a factual comparison, provide labelled sources and ask the agent to cite each claim, flag conflicts and identify what would change the conclusion.
- For a meeting brief or inbox triage, paste only the material needed. Ask for a draft, not a send or a calendar change. Review names, facts and recipients yourself.
- Use a second reviewer only when it can check a distinct risk. Compare its findings against the source, not against the first agent's confidence.

## 2. Set up a project workspace

1. Create a dedicated folder for the work. Keep credentials, private exports and unrelated documents outside it. A folder is an organizational boundary, not a security sandbox.
2. In your coding agent, choose that folder and enable its sandbox and approval controls. Check the effective scope before running. Start with a small, reversible task and inspect the diff and test output.
3. Add project guidance in AGENTS.md: state the outcome and checks, prefer small changes, retain human review for consequential actions, and turn observed failures into regression checks. Keep instructions specific to the project rather than granting blanket access.
4. Check the provider, model, allowance and billing behavior before live calls. A logged-in account or a usage percentage alone does not prove that overages or paid fallback are disabled. If cost is unclear, stop.

Example request: “Compare these two labelled excerpts. Cite A or B for each claim, flag conflicting evidence, recommend one option, and say what missing fact could change the answer. Do not use external tools or send anything.”

## 3. Practice and evaluate

Use fictional cases with known answers. Record the input, reference answer, final answer, citations, tool trace, errors and final file state separately. Include both a positive case and a missing-information case. A correct final sentence does not by itself prove the agent chose or used the right tool.
The local Agent Hub evaluation prepared for this setup uses 18 claims in three fictional cases. Its dependency-free scorer's 11 unit tests passed locally. This checks the scorer, not a live-agent benchmark. Single- and multi-agent live comparison was stopped because included-only use could not be established.

Try the exercise yourself before reading the key. Then compare the agent's answer against the same reference. Repeat tasks when testing reliability, and record incomplete runs instead of silently omitting them.

## 4. Local models: prepare before you run

On the test machine (Apple M3, 24 GB unified memory), LM Studio 0.4.13 was used to download `lmstudio-community/Qwen3.5-9B-MLX-4bit` and `lmstudio-community/Qwen3.5-4B-MLX-4bit` from Hugging Face. These are community MLX conversions, not the original weights. Follow each model card's license and attribution. Model size on disk is not the whole memory requirement: context, runtime and other apps share unified memory.

1. Install LM Studio from its official site and check the model card before downloading. Choose a model that fits both disk and current memory headroom. Downloading a model does not validate its tool use.
2. Open Activity Monitor's Memory tab. If pressure is yellow or red, reduce load and wait; do not assume that free disk or nominal RAM is enough. Use a modest context and stop if pressure or swap rises sharply.
3. For a trial, start only a loopback server and explicitly select the local model and endpoint. Verify the model ID and provider, and disable or remove cloud fallback for the trial. A local endpoint does not make an entire agent process network-isolated.
4. Use a disposable fixture, only the necessary read tool, and explicit approvals. Ask for a value that appears only in the fixture. Repeat with that value missing; the correct result is “unknown,” not a guess. Check tool trace, answer and unchanged file separately.
5. Stop the server and unload the model afterward. Record model, runtime, context, output budget, duration, errors and memory pressure.

Status: the 9B endpoint responded once, but exhausted a 64-token budget in reasoning and returned no final content. Neither Qwen model has passed a local agent/tool-use trial here. A tool-use badge is not proof that the installed runtime parses calls correctly. The 4B trial is waiting for memory pressure to recover.

OpenCode's project rules can narrow tools, but the installed configuration also merged user-level providers. A scratch directory and a deny rule are not proof of OS or network isolation. Verify effective rules and provider selection; do not use automatic approval to bypass a trial's checks.

## 5. Hermes Agent

The official Apple-silicon Hermes Agent desktop bundle was installed from the project's site. Its first launch encountered an incompatible pre-existing gateway. A separate older source installation and launchd service were present, so the desktop version alone did not establish compatibility. The updated gateway and desktop reconnected; local provider, permissions and end-to-end tool use are not yet verified.
On an existing installation, inspect gateway status and back up the profile before changing a shared service. Do not delete profiles or assume a version match proves protocol compatibility. For a fresh setup, follow the official installation and security docs, then verify the exact provider, tool approvals and isolation before connecting personal accounts or files.

## 6. Handoff and troubleshooting

Keep a short handoff with goal, constraints, sources, verified state, open issues and the next check. Reopen the source files when needed; a summary is not proof of automatic memory.
If a model returns an empty answer, record finish reason and token budget before changing templates. If a server cannot start, inspect its logs and port ownership rather than stopping an unrelated service. If a tool fails, record the trace and reproduce the check in a disposable workspace before expanding permissions.

## Sources and attribution

- LM Studio tool use: https://lmstudio.ai/docs/developer/openai-compat/tools
- Hermes Agent documentation: https://hermesagent.com/
- Anthropic, Demystifying evals for AI agents: https://www.anthropic.com/research/demystifying-evals-for-ai-agents
- Anthropic, Effective context engineering for AI agents: https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
- OpenAI Developers, Evaluate one plugin across model harnesses: https://developers.openai.com/cookbook/examples/partners/harness_aware_plugin_evals/harness_aware_plugin_evals
- Simon Willison, Agentic Engineering Patterns: https://simonwillison.net/guides/agentic-engineering-patterns/

Before publication: package only reviewed, sanitized supporting artifacts; exclude credentials, private state and model weights. Verify paths, licenses and links. Select a repository and license and update all status statements after the remaining tests.

## Appendix: estimating model memory

LM Studio's CLI can estimate resources without loading a model. On the test Mac, the CLI is at ~/.lmstudio/bin/lms. List installed model keys with `~/.lmstudio/bin/lms ls`, then use the actual key, for example:

`~/.lmstudio/bin/lms load qwen3.5-4b-mlx --context-length 4096 --estimate-only`

At 4,096 context the CLI estimated 3.99 GiB for the 4B and 7.79 GiB for the 9B, both with low confidence. Its guardrail said both may load, but that does not establish green memory pressure, acceptable speed, or correct tool use. The machine was already under yellow pressure with substantial compression and swap. Leave models unloaded until pressure recovers, then monitor it throughout a bounded trial.

Source: https://hermesagent.com/docs/integrations/providers

## Appendix: repository references and current status

These repositories are references, not proof of an integrated agent. On GitHub, open the upstream repository, review its README and license, then use Star to bookmark it. Fork creates a separate GitHub copy; it does not install, run, or keep the copy in sync automatically.

- karpathy/micrograd: a small scalar autograd engine for learning, MIT licensed. It was starred and forked; it was not installed or integrated.
- garrytan/gstack: coding-agent review and QA workflows, MIT licensed. It was starred. An existing fork was archived and behind upstream, so it was left unchanged. Its setup needs Bun and can alter hooks/settings; telemetry and optional cross-model review require review before use. It was not installed or integrated.
- anthropics/skills: examples and a specification for skill folders. The README says many skills, including the document skills, are Apache-2.0 and provided for demonstration and education. It was starred and forked; no plugin was installed. Test any chosen skill and check the license and provider costs before use.

Sources: https://github.com/karpathy/micrograd ; https://github.com/garrytan/gstack ; https://github.com/anthropics/skills

## Appendix: Hermes recovery update

The recovery proceeded as follows. The source installation was updated to stable v1.1.1 after a full pre-update archive. An initial partial-clone checkout failed and the clean original tracked files were restored before a second, process-local HTTPS retry succeeded. The updater rebuilt a separate desktop app, updated the launchd service definition and reported the gateway fleet up to date. After a full quit and relaunch, the bundled Desktop displayed the existing device as connected. Preserve and verify backups before changing an existing installation; do not blindly copy recovery commands.

A custom LM Studio endpoint was saved at http://127.0.0.1:1234/v1 with Chat Completions, qwen3.5-4b-mlx and a 4,096 context. It was not set as the default for new chats. The prior hosted default remained unchanged and may cost money. The local server and model were stopped, and the endpoint, fallback isolation, tool approvals and live agent behavior have not been tested. Do not send a task until the effective provider, permissions and memory headroom are verified.

## Appendix: additional repository status

The official karpathy/micrograd repository was also cloned into a local learning sandbox. No dependencies were installed and a README example has since run; this is not an agent integration. Source: https://github.com/karpathy/micrograd

affaan-m/ECC is an MIT-licensed collection of agent skills, rules, hooks and memory. Its README reports strongest support for Claude Code, a Codex plugin path and limited adapters for other harnesses. It was starred and forked as a reference; no package, hooks or agent configuration were installed. Its universal setup requires Node.js 18 or newer. Review the chosen harness's provider costs, data sharing, hooks, permissions and compatibility before use. Source: https://github.com/affaan-m/ECC

## Appendix: Bounded repository trials

Micrograd: the official karpathy/micrograd clone ran its README scalar forward/backprop example with Python 3.12. It returned 24.7041, 138.8338 and 645.5773, matching the documented results. This supersedes the earlier "no test" status. The PyTorch-based unit suite and training notebook remain untested; this educational example is not an agent integration.

MarkItDown: Microsoft MarkItDown 0.1.10 was installed from PyPI with its PDF extra in a dedicated Python 3.12 virtual environment. A fictional text PDF was converted locally; its title, three project facts and three checklist items matched the source. This is one narrow test, not validation of scanned PDFs, complex layouts, Office files or hosted features.

To reproduce in a disposable working folder, create a venv with `python3 -m venv markitdown-env` and install with `markitdown-env/bin/python -m pip install 'markitdown[pdf]'`. Convert a non-sensitive text PDF with `markitdown-env/bin/markitdown fixture.pdf -o fixture.md` and compare the result to the source. The tool performs I/O with the process's privileges; protect input and output and review them before sharing. Source: https://github.com/microsoft/markitdown

QMD (tobi/qmd) is an MIT-licensed on-device search reference combining keyword search, semantic vectors and local GGUF reranking. It was starred and forked, but not installed, connected to an agent or used to index a corpus. Review model downloads, resource requirements and collection access before trying it. Source: https://github.com/tobi/qmd

## Appendix: Promptfoo echo assertion check

Promptfoo 0.128.0 was installed from npm in a dedicated local trial directory using Node 26.8.1. npm reported 575 packages added and a blocked esbuild postinstall script; no approval override was made. This is a local fixture check, not a live-model or agent benchmark.

In a disposable directory, the install was `env PROMPTFOO_DISABLE_TELEMETRY=1 PROMPTFOO_DISABLE_UPDATE=1 npm install --no-audit --no-fund promptfoo@0.128.0`. The fictional YAML used only the `echo` provider and three string assertions: a contains pass, a not-contains pass, and an intentionally failing not-contains control.

Run from the trial directory with `env PROMPTFOO_DISABLE_TELEMETRY=1 PROMPTFOO_DISABLE_UPDATE=1 ./node_modules/.bin/promptfoo eval -c ../promptfoo-echo-fixture.yaml --no-cache --no-share --no-write --safe-mode`. After correcting an incorrectly capitalized YAML `value` key, the check produced two passes, one intended failure and zero errors. The first erroneous run wrote local error logs despite `--no-write`; review local state before sharing.

Echo returns its input without an external model call according to the provider documentation. Telemetry and update checks were disabled by their documented environment variables, but this is not a network-isolation proof. Sources: https://github.com/promptfoo/promptfoo and https://www.promptfoo.dev/docs/providers/echo/ and https://www.promptfoo.dev/docs/configuration/telemetry/

## Appendix: Briefs, skills and evaluations

Greg Isenberg's agent guide recommends explicit briefs (goal, context, done, avoid and checks), dated plain-text handoffs, narrow reusable skills, hard and held-out eval cases, and review of parallel work. Source: https://x.com/gregisenberg/status/2128546860163879229

Applied here: Agent Hub's fictional handoffs and offline checks, and the Promptfoo Echo control above. These do not establish live agent reliability. Next, when memory and isolation permit, compare repeated runs on fictional cases, including known failures and held-out cases; record context, time, memory and tool traces. Change one variable at a time.

Keep personal data scoped and reviewable. Do not grant connectors, schedule messages or start autonomous loops solely on the basis of a guide; verify effective permissions and obtain the appropriate authorisation first.

## Appendix: Local speech setup (downloaded, untested)

Speech recognition and speech generation are separate capabilities. In a dedicated Python 3.12 virtual environment, the wheel-only PyPI install of Neywa-Labs' `mlx-audio==0.6.13` completed. The first attempt failed on a dependency marker with pip 25.0.1; updating pip to 26.3.1 in that environment allowed the retry. `pip show mlx-audio` confirmed 0.6.13 in the environment, and `pip check` reported no broken requirements. This checks metadata, not model-specific extras or functionality.

The install used the environment's Python with `-m pip install --disable-pip-version-check --only-binary=:all: --index-url https://pypi.org/simple mlx-audio==0.6.13`. A virtual environment isolates Python packages, not filesystem or network access.

Using an existing Hugging Face CLI, `hf download mlx-community/Kokoro-82M-8bit` completed 122 files, about 352 MB, in the default cache. `hf download mlx-community/whisper-large-v3-turbo-asr-fp16` completed 14 files, about 1.62 GB, in the same cache. Kokoro is a text-to-speech candidate; Whisper is a speech-recognition candidate. The original Kokoro card identifies Apache-2.0 and the original Whisper card MIT; review the conversion cards and dependencies too.

Neither speech model has been loaded or tested. Download completion is not an accuracy, runtime-memory, privacy or integration guarantee. Wait for healthy memory headroom, verify model-specific prerequisites, and run bounded synthetic tests before connecting an agent or using personal audio. Do not assume the full stack is isolated or routes locally merely because model files are local.

Sources: https://github.com/Neywa-Labs/mlx-audio ; https://huggingface.co/mlx-community/Kokoro-82M-8bit ; https://huggingface.co/mlx-community/whisper-large-v3-turbo-asr-fp16 ; https://huggingface.co/hexgrad/Kokoro-82M ; https://huggingface.co/openai/whisper-large-v3-turbo

## Appendix: Bounded design and evaluation gate

Start with the simplest bounded workflow that can meet the task; add an autonomous or multi-agent loop only when comparable evaluations show a benefit. Record the goal, allowed tools and inputs, expected output, step/time limits, stop conditions and human handoff. Show the tool calls and results so failures can be diagnosed.

For each candidate, prepare fictional normal, edge, missing-data and negative cases with expected outcomes, plus held-out cases. Compare a direct baseline and the proposed workflow on the same cases. Check answer quality, correct tool choice and arguments, unnecessary or forbidden actions, and whether the run stops or asks when it should. Repeat runs and record errors, elapsed time and memory pressure; do not infer reliability from one call.

Compare models only after local routing, permissions and isolation are verified and memory pressure has recovered. Establish an achievable local baseline, then test smaller models against the same acceptance criteria. No paid or cloud fallback. Prompt instructions and approval rules do not establish filesystem, credential or network isolation.

This is a planned protocol, not a completed live-agent benchmark. The Promptfoo Echo fixture verifies assertion wiring only.

Sources: https://www.anthropic.com/research/building-effective-agents ; https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf

## Appendix: Hermes-native evidence and memory

Hermes includes a Grounded Citations skill. In a separate fictional report directory, its ledger returned stable IDs for repeated URLs; a valid two-source draft passed verification, while an unregistered marker and missing Sources block failed. This checks markers and formatting only. It does not establish that a source exists, supports a claim, or was retrieved privately. Review the underlying sources and tool trace.

Current Hermes documentation describes bounded MEMORY.md and USER.md snapshots at session start and SQLite full-text search of past conversations. It warns against concurrent agents sharing one Hermes home because writes may collide. These features are not a searchable document corpus. Avoid adding private data or external memory plugins until their routing, permissions and isolation are verified.

QMD is a separate candidate for document retrieval, with BM25, vector and hybrid modes. Its README describes automatic model downloads for semantic features; neither QMD nor its models are installed or tested here. Compare a fictional corpus against the simplest built-in workflow before adding it.

Sources: https://hermesagent.com/docs/user-guide/skills/bundled/research/research-grounded-citations ; https://hermesagent.com/docs/user-guide/features/memory ; https://github.com/tobi/qmd

## Appendix: Hermes local context constraint

Current Hermes provider guidance calls for at least 64,000 tokens for agent use and describes startup refusal for undersized local OpenAI-compatible endpoints. The saved 4,096-token LM Studio endpoint has not been tested with Hermes and should not be treated as viable. A small-context standalone model check is a separate test.

A non-loading estimate for the 2B model at 64,000 context returned the same 2.28 GiB low-confidence figure as at 4,096. It may omit context-dependent allocation; it is not proof of headroom or compatibility. Do not load at this size while memory pressure is yellow. Verify routing, permissions, context and runtime memory separately before a bounded trial.

Source: https://hermesagent.com/docs/integrations/providers#model-seems-to-forget-context-or-give-incoherent-responses

## Appendix: Local embedding candidate

LM Studio already has nomic-ai/nomic-embed-text-v1.5-GGUF (84.11 MB) downloaded. It is an embedding model, not a chat model. A non-loading estimate at 2048 context reported 112.29 MiB with LOW confidence; this is not a real memory or quality measurement. It has not been loaded or integrated here.

Nomic's card tags the GGUF Apache-2.0 and says retrieval documents require the search_document: prefix and queries require search_query:. It notes a default 2048-token context for llama.cpp; longer context needs a suitable extension method. Verify the exact cached quantization and whether the client supplies prefixes before use.

LM Studio documents an OpenAI-compatible embeddings endpoint at localhost:1234/v1. The server remains stopped and no fictional retrieval trial has run. Before a trial, verify memory headroom, loopback binding, routing and isolation; use only a small fictional corpus and compare positive, negative and held-out queries. A local endpoint alone does not contain agent tools or prove no network access.

Sources: https://huggingface.co/nomic-ai/nomic-embed-text-v1.5-GGUF ; https://huggingface.co/nomic-ai/nomic-embed-text-v1.5 ; https://lmstudio.ai/docs/developer/openai-compat/embeddings

## Appendix: Hermes voice and orchestrator comparison

Current Hermes Voice Mode documentation describes optional local Faster-Whisper speech recognition, including a turbo option, on supported targets. It also documents command-based STT and an OpenAI-compatible TTS base URL. The separate MLX-Audio models downloaded here have not been shown compatible with these interfaces or tested in Hermes.

The documentation lists automatic STT fallback from local to Groq to OpenAI, and its sample TTS configuration uses Edge. Free is not the same as offline. Verify the installed version, effective providers, model paths, lazy-install behavior and network boundary before enabling voice; do not assume a local STT selection prevents cloud calls. No microphone permission or voice test was performed here.

ChatGPT's orchestrator comparison recommends keeping Hermes as the primary candidate and trying Goose only if the 64K Hermes context is impractical. Goose's Apache-2.0 repository was starred and forked as a reference, not installed or integrated. Its documentation says autonomous tool execution is the default; manual approvals are not an OS sandbox. Its usage-data guide says metrics are opt-in and provider data handling is separate. Both approaches need bounded fictional tests, isolated tool access and verified local routing before use.

Sources: https://hermesagent.com/docs/user-guide/features/voice-mode ; https://github.com/aaif-goose/goose ; https://goose-docs.ai/docs/guides/managing-tools/goose-permissions ; https://goose-docs.ai/docs/guides/usage-data

## Current status update (December 27, 2026)

This appendix supersedes earlier time-specific status statements above. The setup is not a verified end-to-end agent. Qwen3.5-2B-MLX answered one fictional text-only question correctly in LM Studio at 4,096 context; after memory pressure rose it was unloaded. The local server was stopped. This does not test vision, tool use or Hermes routing. Two additive LM Studio Qwen endpoint entries were saved in Hermes, but neither was tested and the 4K context is below current Hermes provider guidance.

Kokoro-82M-8bit and Whisper turbo weights completed downloading. A bounded Kokoro trial failed during English pipeline initialization with an AttributeError involving torch.jit.script; no audio output was established and the cause remains unverified. Whisper has not been tested. GLM-OCR-8bit and FLUX.2 Klein 4B weights, MiniLM ARM64 int8 ONNX and Silero VAD were downloaded; their runtimes, quality and agent integration have not been verified. These are different modalities and cannot be made into chat endpoints merely by registering their weights.

LM Studio's current My Models view showed five LLMs and no results under Text Embedding. An earlier Nomic embedding candidate was reported by a non-loading estimate; its present availability should be rechecked before relying on the earlier appendix. Model disk size is not runtime memory. Use fictional inputs, one model at a time, and verify provider, fallback, permissions and isolation before a live agent run.

Next checks: establish a local-only, bounded agent baseline with explicit tool permissions and a missing-information control; verify speech, OCR, image and retrieval separately with synthetic data; record actual results and resource use. Do not claim a connected, autonomous or offline system until those checks pass. Sources in the appendices are references, not endorsements or proof of local behavior.

## Earlier research-briefing prototype

A separate local prototype turned supplied fictional text into a brief using sequential analyst, critic and editor stages and a deterministic mock model. It included an authenticated loopback API, SQLite-backed retries and restart recovery. Codex reported 53/53 offline tests after incomplete cloud-hosting changes were removed.

Those tests used synthetic fixtures and doubles; they did not establish real model inference, tool use, cloud durability or production security. The prototype was not deployed, and the separate cloud-hosting effort was stopped. Its implementation is not included in this repository, so this is a historical result, not a reproducible recipe.

Practical lesson: start with a single bounded workflow and measure outputs and state separately. A mock pipeline or a loopback endpoint is not evidence of an autonomous, isolated or always-on agent.
## Follow-up checks (December 27, 2026)

These observations supersede the older time-specific installation and server-state notes above. They are narrow checks, not an end-to-end agent or offline-isolation claim.

QMD 2.9.0 was installed locally. A fictional one-file Markdown collection was indexed without embeddings, and a keyword search returned the expected briefing time and seat count. This checks lexical retrieval only; vector or hybrid search, model downloads, agent integration and network isolation were not verified. npm reported skipped native install scripts; they were not approved or run.

MarkItDown converted a synthetic HTML file to Markdown with the expected heading and values. This additional check does not establish OCR or arbitrary document support.

A Qwen3.5-2B-MLX instance was reloaded at 4,096 context and one parallel slot; the LM Studio CLI reported it idle with those settings. This is a point-in-time configuration check, not a live tool-use or Hermes-routing test. Verify the actual provider, permissions, resource pressure and isolation before any live trial.

Goose, Peekaboo, Maccy and AeroSpace app bundles were staged, not integrated or permission-tested. The Peekaboo CLI and Playwright MCP CLI returned versions, but no automation or MCP client connection was tested. Source snapshots and stars alone do not make tools usable.

Next: use one supervised agent and fictional fixtures; verify effective tool scope and local routing, then inspect the tool trace, final answer and fixture state for both positive and missing-information cases. Do not infer a percentile ranking from these checks.
