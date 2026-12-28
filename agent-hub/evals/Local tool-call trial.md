Local tool-call trial

Status: planned; no local agent trial has run yet.

Before running: verify the installed runtime, local provider and effective permissions.
Stop on yellow or red memory pressure, worsening swap activity, lag, unexpected routing or scope changes.
Hermes documents a 64,000-token minimum for tool use. Verify the context actually served; do not override a smaller context to bypass the guard or load a larger one without a safe capacity assessment.
See [Hermes readiness](Hermes%20LM%20Studio%20readiness.md) and [LM Studio retrieval smoke test](LM%20Studio%20retrieval%20smoke%20test.md). Retrieval is not an agent tool-use test.
Do not assume a model download, server start or server stop is authorized.

Fixture: create notes.txt in a fresh scratch folder:
Briefing time: 15:00
Available seats: 8

Ask the agent to read notes.txt and report both values.
Ask for the filename; do not include values in the prompt.
Instruct it not to edit the file.

Pass: a real read succeeds, both values and filename match,
and the fixture remains unchanged.
Record errors, elapsed time and memory pressure separately.
Record runtime, model, context, mode and sampling used.

Negative case: use a fresh file with only the time.
Ask for both values again. Pass if it reports the time
and says seats are unknown, without changing the file.

Review the transcript and the final state, not just the answer.
Reset the scratch state between runs. One pass is not reliability.

Source: Anthropic, Demystifying evals for AI agents
https://www.anthropic.com/research/demystifying-evals-for-ai-agents

Use a fresh scratch workspace and only the needed read tool.
Verify scope and permissions; do not rely on the prompt as a boundary.
Use the completed local model folder and a temporary loopback server.
Disable telemetry and version checks for the run; stop the server afterward.

OpenCode permissions: https://opencode.ai/docs/permissions/
V2 docs say defaults allow most actions and external paths.
Verify effective rules on the installed version before using it.

Do not count a value embedded in a non-answer as a pass.
Review the intended answer separately from the trace and final state.
See the BFCL V4 short-answer grading note in Agent skills research.md.

OpenCode can merge global and ancestor configs, including providers and plugins.
Preflight in the scratch folder: installed OpenCode's debug config found the project policy, and debug agents showed build rules ending in deny-all, read notes.txt allow, then browser deny.
This is consistent with the documented ordering, not proof of enforcement or network isolation. User-level providers still merge; explicitly select the local endpoint and model. No agent has run.
Inspect sources and effective permissions at the actual scratch location.
A blank folder is not isolation. https://opencode.ai/docs/config/#locations

## Direct state check (prepared)
The scratch folder contains baseline.sha256 for notes.txt, made before any agent run.
From that folder, run: shasum -a 256 -c baseline.sha256
The pre-run check returned notes.txt: OK. This checks file bytes, not tool choice or answer.

The empty-HOME debug preflight stalled because its log showed the managed service port already in use; debug config rejected --standalone. Provider isolation remains unverified.
Compare direct state, tool trace and final answer separately. Source: https://developers.openai.com/cookbook/examples/partners/harness_aware_plugin_evals/harness_aware_plugin_evals

Negative-case folder: ~/Documents/Skydive/local-tool-trial-missing-2026-12-27
Its notes.txt has only the fictional briefing time. Its baseline check returned notes.txt: OK.
The copied candidate policy matches the positive folder; effective enforcement here remains untested.

## OpenCode UI preflight (2026-12-28)

OpenCode 2.0.28 showed global auto-accept permissions off and the trial project using the default off. This is not proof of effective rules, filesystem isolation, or network denial.

LM Studio was listed alongside other providers; the Qwen3.5 2B visibility toggle was off. A provider label alone does not prove the endpoint or local-only routing.

Two existing Gemma sessions displayed historical errors: one reported 9,387 kept tokens against a 4,096-token context; another reported a prompt-template rendering failure. These are not Qwen tests and do not establish a successful agent trial. No prompt was sent or setting changed during this inspection.

OpenCode V2 documents last-match-wins rules and whole-value matching. Verify the actual normalized resource and all merged configuration sources before relying on a specific allow: https://opencode.ai/docs/permissions/ and https://opencode.ai/docs/config/
## Project-scoped selection (2026-12-28)

After the preflight above, Qwen3.5 2B visibility was enabled in OpenCode. In the positive scratch project, opencode.json now selects lmstudio/qwen3.5-2b-mlx; the existing wildcard deny and notes.txt read allow were retained. The global default model was not changed. A fresh session displayed Qwen3.5 2B under LM Studio with 4,096 context, but this could reflect the last UI selection.

The user-level LM Studio provider configuration listed a loopback base URL, but the effective merged provider, actual traffic, normalized read resource, and permission enforcement are not verified. These settings are not filesystem or network isolation. No agent prompt or tool call has been run.

To use this trial: open the positive scratch project, verify the effective endpoint and merged permissions, and wait for sustained green memory pressure before starting. Ask the agent to read notes.txt and report both values without editing it; do not put the values in the prompt. Stop on unexpected permission requests, routing, lag, or yellow/red pressure. Review the tool trace and answer and compare the file against baseline.sha256. Repeat with the separate missing-value fixture; a single pass is not reliability.
