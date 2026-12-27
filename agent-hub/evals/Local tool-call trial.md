Local tool-call trial

Status: planned; no local agent trial has run yet.

Before running: finish the approved model download.
Check memory pressure and verify the local provider.
Use a modest context. Stop if cost or scope is unclear.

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