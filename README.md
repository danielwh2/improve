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

![Twelve lenses: slop, bugs, speed, cost, tests, ci, agents, evals, backlog, ui, writing, skill](assets/lenses.svg)

It never pushes, merges or closes anything unless you ask.

## Tested

`improve bugs` against simply asking for a bug fix, on Opus 5.6, runs of the shipped version:

| | improve | just asking |
|---|---|---|
| 10 planted bugs | 10 found | 10 found |
| Untouched library, own counts | 24 and 49 fixed | about 30 to 50 fixed |
| Cost per run | $8 to $11 | $4 to $8 |
| Time per run | 20 to 31 min | 6 to 13 min |

It does not find more bugs. You pay for one commit per fix, a second agent attacking the result, and a list of the calls it left to you. For a quick sweep, just ask.

## Install

Copy `skills/improve` into `~/.claude/skills` or `~/.agents/skills`.

Any other agent: `Read skills/improve/SKILL.md and follow it: improve <target>`

Inspired by [Theo's prompts](https://x.com/theo/status/2136193752117252340).
