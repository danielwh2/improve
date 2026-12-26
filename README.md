# improve

An agent skill that makes a codebase you already have measurably better.

![Measure, hunt, attack, ship, then repeat until a hunt finds nothing new](assets/loop.svg)

## Use

```
improve                      picks what to work on
improve slop tests           fixes, on its own branch
improve speed audit          report only
improve speed quick          one round
improve speed delusional     aims for 100x, reports what it measured
```

![Four lenses: slop, cost, speed, tests](assets/lenses.svg)

- `slop` removes code nobody needs
- `cost` cuts database trips, payloads and logs
- `speed` cuts what a user waits for
- `tests` makes the suite faster and better at catching bugs

Only the playbook you run is loaded. `tests` also reads your past Claude Code and Codex sessions to find tests that caught real mistakes. The script runs locally and hides common secrets, but the agent does read parts of those sessions.

It uses one agent plus one reviewer, unless you ask for more. It never pushes, merges or closes anything unless you ask.

## Tested

One run each on Opus 5.6, on a small sample app with planted waste. A hidden check compared the app before and after: same output in every case it tried, and nothing removed that was still needed. Small wording edits to the skill came after these runs.

| Lens | Before | After | Cost |
|---|---|---|---|
| `slop` | 241 lines of source | 164 | $0.99 |
| `cost` | 2,284 database trips for the dashboard | 2 | $1.53 |
| `speed` | 2,284 database trips for the dashboard | 3 | $1.49 |
| `tests` | 3.1 s, 7 of 10 planted bugs caught | 0.2 s, 10 of 10 | $1.16 |

Theo's own prompts on the same app: `tests` reached 0.08 s and 8 of 10 for $1.03. `cost` reached the same 2 trips for $4.12, before its last round was cut off. `slop` and `speed` have no fair comparison yet.

## Install

Copy the whole `skills/improve` folder into `~/.claude/skills` or `~/.agents/skills`. The history script needs Python 3, and `zstd` to read compressed Codex sessions.

Any other agent: `Read skills/improve/SKILL.md and follow it: improve <target>`

Inspired by [Theo's prompts](https://x.com/theo/status/2136193752117252340).
