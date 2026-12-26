# improve

An agent skill that makes something you already have measurably better.

![Measure, hunt, attack, ship, then repeat until a hunt finds nothing new](assets/loop.svg)

## Use

```
improve                      picks what to work on
improve slop bugs            fixes, on its own branch
improve speed audit          report only
improve speed quick          one round
improve speed delusional     aims for 100x, reports what it measured
improve onboarding emails    any goal in plain words
```

![Fourteen lenses: slop, bugs, speed, cost, tests, ci, compute, tools, evals, backlog, history, skill, ui, writing](assets/lenses.svg)

Most lenses have their own short playbook, and only the one you run is loaded. `tools`, `compute`, `evals`, `tests` and `history` read your past Claude Code and Codex sessions to see where agents wait, retry and fail. The script runs locally and hides common secrets, but the agent does read parts of those sessions.

It uses one agent plus one reviewer, unless you ask for more. It never pushes, merges or closes anything unless you ask.

## Tested

Mostly one run each on Opus 5.6, so treat these as signs, not proof. Some playbooks were edited after their run.

**Bugs**, against simply asking for a bug fix:

| | improve | just asking |
|---|---|---|
| ply2d, 124 known bugs | 67 fixed, $16, 38 min | 40 fixed, $6, 9 min |
| css3d, 41 known bugs | 16 fixed, $10, 28 min | 16 fixed, $4, 6 min |
| css3d, 10 planted bugs | 7 fixed | 10 fixed |

It can dig deeper, but it costs more and does not always win. For a quick sweep, just ask.

**The rest:**

| Lens | Result |
|---|---|
| `slop` | a third of a sample app's source removed, same behaviour, $1 |
| `cost` | dashboard from 2,284 database trips to 2, $1.50. Theo's prompt got the same for $4, before its last round was cut off |
| `speed` | dashboard from 2,284 database trips to 3, $1.50 |
| `tests` | suite from 3.1 s to 0.2 s, 10 of 10 planted bugs caught. Theo's prompt: 0.08 s, 8 of 10 |
| `backlog` | about level with Theo's prompt, for more money |
| `ci` | lost to Theo's prompt, then rewritten. Only a small audit since |
| `tools` | no fair comparison: the test pointed it at the wrong project. Rewritten, only a small audit since |
| `compute`, `history` | audits only |
| `evals`, `ui`, `writing` | not tested yet |

## Install

Copy the whole `skills/improve` folder into `~/.claude/skills` or `~/.agents/skills`. The history script needs Python 3, and `zstd` to read compressed Codex sessions.

Any other agent: `Read skills/improve/SKILL.md and follow it: improve <target>`

Inspired by [Theo's prompts](https://x.com/theo/status/2136193752117252340).
