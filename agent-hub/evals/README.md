# Does an independent review improve the answer?

This is a small paired experiment. It tests whether a team catches more factual and citation errors than one reviewer given the same notes. The [brief](brief.md) has three fictional scenarios and 18 claims. The [answer key](key.txt) fixes the verdict, smallest sufficient evidence set and explanation for each claim before any run.

## Try it offline

From the Agent Hub folder, run either command with the existing Python 3 installation.

```sh
python3 -B evals/score.py --practice
python3 -B -m unittest discover -s evals -v
```

Practice accepts answers like `S AB`, `R B` or `U -` and explains misses at the end. The scorer does no networking, launches no agents and writes no files. Test fixtures check the scoring logic. Only genuine native thread outputs qualify for the comparison.

## Live experiment protocol

**Stop before dispatch** unless the user requested this run, the workspace-write sandbox and on-request approvals are active, and an existing control confirms included-only usage with no paid fallback. Remaining quota and a zero credit balance alone do not establish this. Never change billing. Keep the key, tests, this guide, earlier conversations and the other arm's answers out of reviewer context.

Use fresh native threads with no inherited conversation. Give every reviewer exactly [brief.md](brief.md) plus the common instruction “Work only from this text. Use no tools, files, external actions or further delegation.” Use the same model and effort when controllable. Record unknown settings as unknown. One attempt per reviewer. Only the coordinator saves outputs.

| Phase | Role | Additional instruction |
|---|---|---|
| Solo | Solo | Assess every claim independently. Check the evidence before submitting. |
| Team, parallel | Evidence | Trace each claim to the original notes. Check numbers, dates and gaps. |
| Team, parallel | Alternatives | Draft all verdicts independently. Consider alternate readings and counterexamples. |
| Team, after both | Skeptic | Reconcile the two attached answer sheets against the notes. Recheck even agreements. Return one complete corrected sheet. |

Run the solo and team arms separately. Start Evidence and Alternatives before waiting for either. Record native status after dispatch and at completion. Report concurrency only with evidence of overlap. Give Skeptic both team sheets verbatim. The coordinator uses Skeptic's returned sheet as the team answer without changing it or selecting answers from the key. Keep failed attempts visible and mark incomplete comparisons as such.

For each arm record start and finish times in UTC from dispatch to collection, including coordination. Separately record the pair's overlap evidence, roles, run order, model settings, and per-arm usage if exposed. Avoid estimating tokens from shared account percentages. Record only non-sensitive observations and the fictional answer sheets.

Save the four returned sheets under a fresh `evals/runs/<name>/` as `solo.txt`, `evidence.txt`, `alternatives.txt`, `skeptic.txt`. Score a completed run named `trial01` with `python3 -B evals/score.py trial01`. The scorer rejects missing or empty sheets. It never starts a live experiment.

## Read the result

| Measure | How to interpret it |
|---|---|
| Exact /18 | Primary score. Correct verdict and exact source letters, or a correct abstention with a dash. |
| Verdict /18 | Right classification in a valid row, even if the source letters are wrong. |
| Grounded /12 | Exact matches on the 12 claims that the notes settle. Redundant sources lose this point. |
| Overclaims /6 | Unsettled claims labeled supported or contradicted. Lower is better. |
| Valid /18 and extra lines | Missing, duplicate and malformed IDs earn zero. Extra lines are counted separately. |

Compare gained **and lost** claim IDs. The team versus Alternatives comparison shows changes during reconciliation. It cannot separate Evidence's contribution from Skeptic's. For example, citing only capacity misses the proposed group size needed to decide whether the pilot fits.

**Engineering tradeoff.** With overlapping reviewers, team latency is roughly the slower first pass plus critique and coordination. Usage accumulates across all three reviewers. Shared model errors may survive unanimous agreement. Prefer solo for routine tasks until repeat trials show worthwhile gains on consequential mistakes.

For a stronger test, freeze a fresh set of unseen scenarios, alternate arm order and compare repeated runs. The 18 claims share just three narratives. A single pass cannot establish general superiority, and the rubric does not measure writing quality.

**Interview exercise.** If the team fixes two unsupported claims but introduces one incorrect rejection, what costs would you assign to each error, and how would you decide when to route to review?
