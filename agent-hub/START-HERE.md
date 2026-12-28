# Agent Hub

Open the existing Codex desktop app, select the `agent-hub` folder, and start a **new local chat** so Codex loads [AGENTS.md](AGENTS.md). Keep sandboxing and approvals enabled beneath the composer. No server or terminal command is needed.

Paste a request with redacted excerpts or name specific files in this folder. Codex drafts in chat. No inbox or calendar connection is needed. For screen or browser work, switch to Skydive yourself and bring back only the relevant text.

## Choose how much review you need

Work solo by default. For one check, ask **Evidence** to verify facts, **Alternatives** to compare plans, or **Skeptic** to challenge a draft. For a decision that merits all three, paste this request above your labeled sources. You can reuse just the fictional [A] and [B] notes below.

```text
Run a native team review. Should we proceed with the proposed pilot?
Start Evidence and Alternatives in parallel. Give their findings and
the notes to Skeptic. Keep all reviewers text-only. Return one brief
with a recommendation, citations, assumptions, and the next decision.
Explain any unresolved conflict and what would settle it. Tell me
which threads ran and whether you observed them overlap.
```

Change the question for research or planning. The coordinator checks disagreements against the original sources and handles any requested edits. To save usage, ask for one check when a single fact would settle the decision.

## Compare research

```text
Help me choose between two approaches using only the excerpts below.
Compare the evidence, flag conflicting claims, and recommend one option.
Cite [A] or [B] per claim. What missing fact could change your answer?
[A] Paste the first excerpt.
[B] Paste the second excerpt.
```

## Prepare a meeting brief

Try this fictional example as written, or replace the notes with your own.

```text
Write a one-page brief for our pilot decision meeting. Use one native
subagent to independently check capacity and timing using only these notes.
Wait for it. Give me one recommendation, a short agenda, owners, deadlines,
and one question to settle. Cite [A] and [B]. Use no tools or files for
the review beyond native delegation.

[A] Monday planning notes. The team proposed a Thursday pilot for 12
volunteers. Jo will draft a go/no-go brief by Wednesday at 10:00.
No launch decision was recorded.
[B] Tuesday operations update. We can support eight volunteers this week.
Accessibility review is still open. Sam will post its outcome by Wednesday
at 15:00. No extra seats have been approved.
```

Open the subagent entry in the main chat’s activity to inspect its result. To stop it, type “Stop the running subagent.” [Native subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents) inherit the parent sandbox and use extra tokens. For a solo run, replace the delegation instructions with “Work alone.”

## Triage a pasted inbox

```text
Sort these messages into reply today, waiting on someone, and FYI.
For each, cite its ID, explain the priority, and give the next step.
Flag unclear deadlines. Draft the most urgent reply for my review.
Do not send anything or change my inbox.
[M1] Paste date, sender role, subject, and excerpt.
[M2] Paste date, sender role, subject, and excerpt.
```

## Check whether the team earns its extra work

Try the [fictional brief](evals/brief.md) yourself before reading the answer key. From the project folder, run `python3 -B evals/score.py --practice`. This local exercise launches no agents and saves no answers. The [evaluation guide](evals/README.md) explains how to compare solo and team reviews.

## Local tool-call trial (bounded smoke checks)

As of 2026-12-28, one synthetic OpenCode read with LM Studio Qwen3.5 2B succeeded and one file-labeled permission probe was denied. See the [local tool-call trial](evals/Local%20tool-call%20trial.md) for steps and limits. This is not proof of isolation, network denial, reliability, or swarm capacity. One synthetic missing-value retry returned the time and identified seats as not specified; Hermes tool use remains unverified.

In LM Studio, one fictional [retrieval smoke test](evals/LM%20Studio%20retrieval%20smoke%20test.md) returned the target values and answered an absent-city follow-up. A separate [vision smoke test](evals/LM%20Studio%20vision%20smoke%20test.md) recovered three visible fields but omitted the requested absent-city answer.

These narrow GUI examples do not verify agent routing, tool use, isolation, network denial, or reliability. Check [Hermes readiness](evals/Hermes%20LM%20Studio%20readiness.md) and the trial preflight before proceeding. Stop on yellow or red memory pressure, worsening swap, or lag; do not force a context limit or assume a download is authorized.

## Hand off longer work

Keep a short handoff: goal, constraints, sources and verified state.
Include open issues and the next check. Reopen source files
when needed; a summary is not proof or automatic memory.

Source: https://www.anthropic.com/research/effective-context-engineering-for-ai-agents

## Local notes workbench (single-agent demo)

On this Mac, ~/Documents/Skydive/Local Agent Workbench contains notes.txt, opencode.json, and a local START HERE.txt. It is separate from the Codex Agent Hub above. Use fictional or non-sensitive material only until isolation and network boundaries are independently verified.

Keep LM Studio running with qwen3.5-2b-mlx loaded and its local server available. In OpenCode, open the Local Agent Workbench project and start a new session with LM Studio Qwen3.5 2B selected.

Edit and save notes.txt yourself. Ask to read that file only, summarize it and list actions, marking missing owners or deadlines as not specified. Do not request edits or other tools.

Review the tool trace and verify the answer against the source. Stop on unexpected tool use, yellow or red memory pressure, worsening swap or lag. Project settings are not an OS sandbox or proof of egress denial.

One fictional workshop example produced the correct time, seat count, agenda deadline and venue question in a single visible read; it inferred a venue action without explicitly marking its owner and deadline unknown. This is a narrow demonstration, not a reliability benchmark. It does not establish private-data safety, autonomous swarm capacity or Hermes readiness. See [local trial details](evals/Local%20tool-call%20trial.md).


## Hermes cloud smoke check (2026-12-28)

A separate cloud-manual agent was selected with GPT-4o-mini and an existing shared OpenAI API entry. One synthetic prompt, “Reply OK. Do not use tools.”, returned “OK.” Hermes reported one API call with about 8.7k input tokens and 4 output tokens; the actual charge was not shown. No new key was created or added.

This is only a basic response check, not a tool-use, privacy, isolation, egress or swarm-readiness test. Cloud requests send context to the provider and can consume credits or incur charges. Review enabled tools, provider access and costs before use; keep private data and unattended actions out until boundaries are verified. No recurring job was configured.
