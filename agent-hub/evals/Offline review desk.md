# Offline review desk

**Six fewer false labels, six more excerpts queued for review.** The revised rules check whole sentences and hold recommendations while decisions remain open. Human review time is still unknown.

## Local results

Before review, both versions missed seven issues across 30 fictional tickets (34 excerpts).

| Rules | Correct issue labels | False labels | Missed issues | Open excerpts |
|---|---:|---:|---:|---:|
| Original | 20/27 | 6 | 7 | 8 |
| Revised | 20/27 | 0 | 7 | 14 |

A **handwritten** T10 correction raised a separate starter score from 12/13 to 13/13. Both sets informed rule design, so these results are in-sample.

On a clean local copy, `sh desk/check.sh` passed **93 checks** across the hybrid workflow (21), hosted control logic with fixtures (28), Python scorer (11) and desk (33). The brief and HTML reproduced byte for byte. CLI exits were 0 for the supplied correction, 1 for a wrong label and 2 for a changed quote.

Separately, WebKit passed **17/17 at 1280 px and 17/17 at 390 px**, including undo and in-memory checkpoint import. The [public snapshot](https://github.com/Hritikd/agentic-mac-guide/tree/6ff2e7916f5f1182e1a39a407f6e70f2d0254596/agent-hub) lacks `desk/`, `hybrid/` and `hosted-brief/` needed for the full run.

No model ran in this evaluation. Generalization, browser downloads, live inference, isolation, outbound network restrictions, billing controls and time or token savings remain unverified.

## Proposed ten-ticket comparison

1. **Freeze before tuning.** Version both rule sets, the checklist and ten new fictional tickets with fixed excerpt IDs. Include five single complaints, three negatives and two compound complaints.
2. **Label independently.** Two people assign all applicable themes or `none` without seeing predictions or each other’s labels. Reconcile against exact quotes. Stop on unresolved disagreements. Seal the key separately.
3. **Run once per version.** Save predictions on identical inputs. Two other reviewers check opposite versions per ticket, swapping after five tickets. Hide version names and the key. Time active work from first read through corrections and sign-off.
4. **Compare before and after review.** For each excerpt, count extra issue labels as false and missing expected labels as misses, including unresolved issues. Report both counts, open excerpts and total review seconds per version. Stop after ten tickets.

Design references only · Greg Isenberg on [repeatable workflows](https://www.youtube.com/watch?v=UtFo1ZNC2ns&t=1369s) and [agent briefs](https://www.youtube.com/watch?v=UWYktifEeEc) · Tina Huang on [models and harnesses](https://www.youtube.com/watch?v=evmxI4KGqbY&t=659s)
