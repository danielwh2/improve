# Lenses

| Lens | Measure | Delusional goal |
|---|---|---|
| `slop` | lines removed, behaviour unchanged | delete half the codebase without breaking anything |
| `bugs` | bugs reproduced, then fixed | turn every bug ever fixed here into a property test; prove every implicit invariant or find a counterexample |
| `speed` | what a user waits for, median of 3+ runs | make it 100x faster |
| `cost` | queries, tokens, compute, storage; money only from real bills | run it for nothing |
| `tests` | suite time, flakes, planted bugs caught | the whole suite in one second, catching more |
| `ci` | wall time and billed minutes | a result before the developer switches tabs |
| `agents` | time lost in past sessions to slow tools, retries, repeated corrections | a new agent ships a correct change with no instructions |
| `evals` | pass rate on failures rebuilt from real sessions | no past failure can happen again |
| `backlog` | open items, and how many are worth doing | zero open, nothing of value lost |
| `ui` | steps to finish the main task, visible defects | one screen, nothing to explain |
| `writing` | can a fresh reader say what it is and what to do next; then length | one sentence does the job of the page |
| `skill` | score with and without the text, see [ablation.md](ablation.md) | delete every word because code enforces it all |

For any other goal, write down the measure, what must stay true, and the absurd version before you start.

## Easy to get wrong

- **bugs**: hunt once by promise and once by input. By promise: list every default, unit, size, limit and rule in the docs, types and comments, and compare each with what the code computes. By input: run thousands of random and extreme cases (scaled, mirrored, rotated, empty, exactly at a limit, split in two, several calls before one update) through each core function, and compare the result with a second path that should agree: another backend, an inverse, or a slow obvious version you write. "Proved" means an exhaustive check or a real proof. Random tests give "no counterexample in N cases".
- **tests**: before deleting one, break the code it covers. If nothing else fails, keep it or replace it. Tests that touch no code just go.
- **ci**: improve existing workflows. New workflows, runners or providers go on the user's list.
- **agents**, **evals**: sessions live in `~/.claude/projects` and `~/.codex/sessions`. They hold secrets, so quote the minimum and keep it on this machine. Fix the tool before documenting its quirk.
- **evals**: confirm each case still fails before fixing it, and hold back a third to score at the end.
- **backlog**: skip anything a maintainer touched in the last 7 days. Before closing, show totals, 20 examples with the least certain, and 3 sample comments, then wait for approval.
- **ui**: work inside the product's design system. A new direction is the user's call.
- **writing**: keep the author's voice. Leave a claim you cannot verify in place and list it for the user.
