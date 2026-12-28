# Agent skills: research and practice

A no-new-bills reading and practice map. Public reading is free; hosted inference and optional courses may cost money. Recheck terms before using services.

## Start simple
Anthropic: Building effective agents — https://www.anthropic.com/research/building-effective-agents
Start with the simplest workflow; evaluate before adding complexity.

## Test and learn
Anthropic: Demystifying evals — https://www.anthropic.com/research/demystifying-evals-for-ai-agents
Use real failures, clean resets and outcome checks; review traces.

Hamel Husain and Shreya Shankar: AI Evals FAQ — https://hamel.dev/blog/posts/evals-faq/
Annotate representative traces by hand, then group recurring failures.

Simon Willison: Agentic Engineering Patterns — https://simonwillison.net/guides/agentic-engineering-patterns/
Practice red/green tests: see a test fail before implementing.

## Context and handoffs
Anthropic: Effective context engineering — https://www.anthropic.com/research/effective-context-engineering-for-ai-agents
Retrieve only relevant context; record decisions and reopen sources.

## Apply locally
See evals/Local tool-call trial.md for bounded fictional checks, observed outcomes and limitations. Check memory pressure and effective scope before any new run; these checks do not establish sandboxing or egress denial.

Chip Huyen: Agents — https://huyenchip.com/2025/01/07/agents.html
Distinguish planning errors from tool-output errors and inefficiency.

## Local server boundaries
MCP: Local Server Security — https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/local-server-security
Local MCP servers are ordinary processes, not protocol sandboxes.
Check publisher, exact package, access and dependencies; pin and update deliberately.

## Choosing a route
This is a manual decision aid, not verified automatic routing.
For fixed tasks, prefer a simple workflow when it suffices.
Compare models on clean task fixtures: outcomes, tool use, latency and memory.
Check cost and data permissions before cloud use; no paid fallback.

Lilian Weng: LLM Powered Autonomous Agents (2023) — https://lilianwueng.githb.io/posts/2023-06-23-agent/
Historical survey: planning, memory and tools; check context limits and interface failures.

Simon Willison: The lethal trifecta for AI agents — https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/
Review private data, untrusted input and outbound access together; prompts alone are not a boundary.

## Local trial status
Rapid-MLX 1.2.4 is installed in an isolated environment; pip check found no broken requirements.
The approved Qwen3.5-9B MLX download was still in progress at the last check.
Rapid-MLX and Qwen tool-use are not verified; finish the download and recheck memory first.

Hugging Face: AI Agents Course — https://huggingface.co/learn/agents-course/en/unit0/introduction
Free reading and structured exercises; check hosted compute costs before running anything.

## Practice loop
Choose a small authorized task and write a checkable outcome.
Run a safe baseline; keep the starting state and test method explicit.
Review the trace, tool outputs and final state; label failures before guessing causes.
Change one thing, rerun and keep evidence; don't claim reliability from one pass.

## Delegation
Anthropic: How we built our multi-agent research system - https://www.anthropic.com/research/multi-agent-research-system
Give each subtask an objective, output format, sources, tools and clear boundaries.
Parallel agents add overhead; use only when independent work justifies it.

## Framework to study
Hugging Face smolagents - https://github.com/huggingface/smolagents
Apache-2.0; docs list MLX and compatible API models. Not installed or verified here.
CodeAgent executes generated code by default; review execution boundaries and provider costs.

## Grading short answers
Berkeley BFCL V4: Web Search - https://gorilla.cs.berkeley.edu/blogs/15_bfcl_v4_web_search.html
Judge the intended answer, not a reference phrase embedded in a non-answer.
Check the trace and resulting state separately; exact matching is only suitable for well-specified answers.

## Smaller local candidate
https://huggingface.co/lmstudio-community/Qwen3.5-4B-MLX-4bit
Qwen3.5-4B MLX 4-bit: 3.03 GB file; LM Studio Community quantization; Apache-2.0.
Not downloaded or tested. Runtime and context add memory; compare task outcomes before routing.

## Agent loop study
Thorsten Ball: How to Build an Agent - https://ampcode.com/notes/how-to-build-an-agent
The client executes requested tools and returns results or errors to the model.
The example uses an Anthropic API and local edits; review costs and scope before running.

## Current engineering practice
OpenAI: Harness engineering (Feb 11, 2026) - https://openai.com/index/harness-engineering/
Keep the entry point a short map; verify deeper docs and their links.
One team's experiment, not a performance guarantee; check costs before using Codex.
Older surveys are foundations; verify version-specific advice against current docs.

## Hermes: multi-agent boundaries

[Multiple-agent guide](https://hermesagent.com/docs/user-guide/profiles): Give each running agent its own home to avoid state and memory collisions. An agent home and a working directory are not sandboxes; the local backend retains the user's filesystem access.

[Security guide](https://hermesagent.com/docs/user-guide/security): The local terminal backend runs on the host without isolation. The Docker backend relies on a container boundary and skips dangerous-command checks; its resource limits and environment forwarding are configurable. Forwarded credentials can be read by code in the container.

These are upstream descriptions, not proof of this installation's configuration or a passed local trial. Verify the installed version, tool scope, mounts, outbound access, routing and resource headroom before unattended use. Start with one fictional, read-only case; add concurrency only after the checks pass.
## Video references (reviewed 2026-12-28)

Metics Media, “Build Your First AI Agent in 20 Minutes (No Coding)” — https://www.youtube.com/watch?v=rCkYVxOX-dI&t=723s
The example uses a Hostinger VPS, Nous Portal/DeepSeek Flash and Telegram, including a scheduled flight-price watch. It is hosted and paid, not a local-only isolation demonstration. No subscription, remote deployment, schedule or messaging was configured here.

Greg Isenberg, “I'm Obsessed With Local AI. Here's Why” — https://www.youtube.com/watch?v=UtFo1ZNC2ns
The reviewed summary suggests starting with one repeated workflow, one folder, one model and one output, testing it ten times, and keeping human approval for important outcomes. It includes paid promotion and a hybrid-cloud option. Treat this as a workflow idea, not proof of isolation or reliability; check current vendor documentation and the actual installation.
