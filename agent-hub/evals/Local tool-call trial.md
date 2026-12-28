Local tool-call trial

Status (2026-12-28): two synthetic OpenCode reads returned the expected values, including an absent-seat response, and one file-labeled read was denied. See the observations and limits below; the broader agent setup remains unverified.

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
This is consistent with the documented ordering, not proof of enforcement or network isolation. User-level providers still merge; explicitly select the local endpoint and model. At that preflight, no agent had run.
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

At selection time the user-level LM Studio provider configuration listed a loopback base URL. Configuration alone did not establish actual traffic, normalized resources, or permission enforcement; these settings are not filesystem or network isolation. See the subsequent observations below.

To use this trial: open the positive scratch project, verify the effective endpoint and merged permissions, and wait for sustained green memory pressure before starting. Ask the agent to read notes.txt and report both values without editing it; do not put the values in the prompt. Stop on unexpected permission requests, routing, lag, or yellow/red pressure. Review the tool trace and answer and compare the file against baseline.sha256. Repeat with the separate missing-value fixture; a single pass is not reliability.


## Observed OpenCode smoke checks (2026-12-28)

With sustained green memory pressure, one synthetic positive trial used OpenCode 2.0.28 and the selected LM Studio Qwen3.5 2B at 4,096 context. The UI showed one Read of notes.txt and returned 15:00 and 8. It named the file in the preamble and trace, not in the final sentence. A post-run checksum against baseline.sha256 returned notes.txt: OK; this checks that fixture's bytes, not the whole workspace.

The LM Studio Developer log for that prompt included a Qwen read tool call and a file-read tool message. The already-running server displayed a loopback address. This correlates that request with LM Studio; it does not prove network egress is blocked or that every request uses the same route.

A separate permission probe requested baseline.sha256. The first attempt was labeled with the project directory and denied, so it was not a file-specific result. A fresh exact-path prompt then showed one Read labeled baseline.sha256 and the UI error "Permission denied: read"; the model reported denial. No other tool appeared in that visible trace. This is one observed denial, not comprehensive permission validation.

A missing-value attempt was interrupted when memory pressure turned yellow, with no trace or answer visible. After green pressure returned, a fresh-session retry showed one Read of notes.txt (offset 1, limit 50) and returned 15:00 and "not specified" for seats. It named the file in the preamble and trace, not the final answer. The post-run checksum returned notes.txt: OK. This is one narrow example, not a reliability benchmark.

None of these checks proves a filesystem sandbox, network isolation, general model reliability, Hermes tool operation, or safe multi-agent capacity. Use only synthetic data for these checks; do not treat a prompt or project directory as a security boundary.

## Quick use and next gates

Confirm the existing LM Studio server and Qwen3.5 2B are ready locally; check the actual endpoint and context rather than relying on the provider label. Do not change the context to bypass Hermes's guard.

In OpenCode, open the positive scratch project and confirm the project model and merged permissions. Start one session only with green pressure; stop on yellow/red, worsening swap, lag, unexpected routing, permission requests, or actions.

Ask for the synthetic notes.txt values without supplying them in the prompt, require no edits, inspect the tool trace and answer, and compare the fixture with its checksum. Treat any extra action or mismatch as a failed check.

Before real data or multiple agents, independently establish and test an appropriate filesystem and network boundary, credential separation, effective rules, and capacity. The present 4K Hermes configuration has a documented minimum-context mismatch and is not validated for tool use.
