# Lenses

Read the playbook for the lens you run. Those without one are covered below.

| Lens | Measure | Delusional goal |
|---|---|---|
| [`slop`](playbooks/slop.md) | lines removed, behaviour unchanged | delete half the codebase without breaking anything |
| [`bugs`](playbooks/bugs.md) | bugs reproduced, then fixed | turn every bug ever fixed here into a property test; prove every implicit invariant or find a counterexample |
| [`speed`](playbooks/speed.md) | what a user waits for, median of 3+ runs | make it 100x faster |
| [`cost`](playbooks/cost.md) | queries, tokens, compute, storage; money only from real bills | run it for nothing |
| [`tests`](playbooks/tests.md) | suite time, flakes, planted bugs caught | the whole suite in one second, catching more |
| [`ci`](playbooks/ci.md) | wall time and billed minutes | a result before the developer switches tabs |
| [`compute`](playbooks/compute.md) | CPU, memory and disk the project needs to work on it | ten agents at once on a laptop that stays cool |
| [`tools`](playbooks/tools.md) | time agents lost to slow tools, retries and corrections | a new agent ships a correct change with no instructions |
| [`evals`](playbooks/evals.md) | pass rate on failures rebuilt from real sessions | no past failure can happen again |
| [`backlog`](playbooks/backlog.md) | open items, and how many are worth doing | zero open, nothing of value lost |
| [`skill`](ablation.md) | score with and without the text | delete every word because code enforces it all |
| `history` | days of agent sessions kept | every session ever, searchable |
| `ui` | steps to finish the main task, visible defects | one screen, nothing to explain |
| `writing` | can a fresh reader say what it is and what to do next; then length | one sentence does the job of the page |

For any other goal, write down the measure, what must stay true, and the absurd version before you start.

- **history**: for every coding agent on this machine, find how long it keeps sessions and raise that to at least 6 months, checking the setting's current name in its documentation. `scripts/history.py --all` shows the oldest session and Claude Code's limit. Say how much disk a year will take. Other machines go on the user's list with the exact line to add. `compute`, `tools`, `tests` and `evals` all depend on this.
- **ui**: work inside the product's design system. A new direction is the user's call.
- **writing**: keep the author's voice. Leave a claim you cannot verify in place and list it for the user.
