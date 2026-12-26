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

## Results

One run of each on a small sample shop app with planted problems:

| Lens | What changed | Before | After |
|---|---|---|---|
| `speed` | Exporting 10,000 orders | 8.3 s | 0.07 s |
| `speed` | Opening the dashboard, 10,000 orders | 2.84 s | 0.11 s |
| `cost` | Database trips to load the dashboard | 2,284 | 2 |
| `cost` | Log written per order list | 419 KB | 70 bytes |
| `tests` | Test suite time | 3.1 s | 0.2 s |
| `tests` | Planted bugs caught | 7 of 10 | 10 of 10 |
| `slop` | Lines of source | 241 | 164 |

A separate check the agent never saw compared each app before and after: same output in every case it tried, and nothing removed that was still needed. The export, dashboard and log figures are the agent's own measurements. Your gains depend on what is there to find.

## Install

Copy the whole `skills/improve` folder into `~/.claude/skills` or `~/.agents/skills`. The history script needs Python 3, and `zstd` to read compressed Codex sessions.

Any other agent: `Read skills/improve/SKILL.md and follow it: improve <target>`

Inspired by [Theo's prompts](https://x.com/theo/status/2136193752117252340).
