# improve

Ask your coding agent to find one thing worth fixing and show you the difference. Start with a symptom or just type `improve`.

```sh
npx skills add danielwh2/improve --skill improve -g
```

[View on skills.sh](https://skills.sh/danielwh2/improve/improve) · [Read the instructions](skills/improve/SKILL.md)

![Measure, hunt, challenge and verify](assets/loop.svg)

## Try it on your next change

In Codex, try `$improve audit this diff`. In Claude Code, try `/improve audit this diff`. Run these prompts in your agent.

| Ask in your own words | Or name a lens | What to expect |
|---|---|---|
| “What could give callers the wrong result?” | [`improve bugs`](skills/improve/playbooks/bugs.md) | A failing example and a regression test |
| “Why do I have to change this in four places?” | [`improve slop`](skills/improve/playbooks/slop.md) | A simpler path with the same behaviour |
| “Where does checkout spend its time?” | [`improve speed audit`](skills/improve/playbooks/speed.md) | The slowest step and how to measure it |
| “We pay per lookup. Can we do fewer?” | [`improve cost`](skills/improve/playbooks/cost.md) | Counts for the same action before and after |
| “Would these tests catch a real mistake?” | [`improve tests`](skills/improve/playbooks/tests.md) | A deliberate fault and the test that catches it |
| “Agents keep forgetting our export rules.” | [`improve context`](skills/improve/playbooks/context.md) | A check that enforces the rule, then less text to load |

Combine goals with a target, like `improve src/export cost tests`. Use `./tests` to target the folder and `tests` to select the lens. With no lens, the agent looks for a reproducible bug first, then a measured bottleneck, then code it can safely simplify.

- **audit** leaves the project untouched. It also works with other modes.
- **quick** tries one candidate. A normal pass takes a second look.
- **delusional** asks what it would take to hit an ambitious target. Only measured gains count.

Edits stay local and uncommitted by default. The skill doesn't need account access, private agent history or extra agents. A run can end with no verified change.

## Which instructions actually help?

Say your repo tells agents to keep CSV columns in order. A test comparing two dictionaries can pass even when the columns are backwards. `improve context` checks that swapping the columns fails the test before removing the reminder. A rule about who approves changes stays.

For a deeper trial, ask to compare full, domain-only and minimal instructions. Agree on a budget first. The [context playbook](skills/improve/playbooks/context.md) covers isolated runs, hidden checks and blind scoring.

## Test the skill

[eval.py](eval.py) creates a tiny Python project with a passing test and four mistakes it misses. Use a fresh directory outside this repo. Give the agent only that directory and the installed skill.

```sh
trial=$(mktemp -d)
python3 eval.py setup "$trial/shop"
```

Ask the agent in `$trial/shop` to “Improve this export. Our store charges per lookup. Also make the export rules in AGENTS.md enforce themselves.”

Review the generated code, then run `python3 eval.py check "$trial/shop"` from this repo. The check runs the solution and tests locally. It verifies lookup counts, output and freshness, then tries dropping duplicates, reversing rows, reversing columns and replacing missing labels with empty strings. Also check that the store owner's approval rule survived.

In one trial, both the [previous version](https://github.com/danielwh2/improve/tree/3e25fac) and this version cut six lookups to four and caught all four faults. The new version also moved the two export rules out of `AGENTS.md` after testing them. This small example checks behaviour. It can't predict gains on your project.

<details>
<summary>Earlier results from a separate sample shop</summary>

![The four original lenses](assets/lenses.svg)

The earlier version ran each lens once on a shop app with planted problems.

| Lens | What changed | Before | After |
|---|---|---|---|
| `speed` | Exporting 10,000 orders | 8.3 s | 0.07 s |
| `speed` | Opening the dashboard, 10,000 orders | 2.84 s | 0.11 s |
| `cost` | Database trips to load the dashboard | 2,284 | 2 |
| `cost` | Log written per order list | 419 KB | 70 bytes |
| `tests` | Test suite time | 3.1 s | 0.2 s |
| `tests` | Planted bugs caught | 7 of 10 | 10 of 10 |
| `slop` | Lines of source | 241 | 164 |

A separate check the agent never saw compared each app before and after and found the same output in every case it tried. The check found no required code missing. The export, dashboard and log figures are the agent's own measurements. Your gains depend on what is there to find.

</details>

## Manual install

Copy the entire [skills/improve](skills/improve) directory into `~/.agents/skills` or `~/.claude/skills`. Python 3 is only needed for the sample evaluation.

Inspired by [Theo's codebase prompts](https://x.com/theo/status/2136193752117252340) and [Lauren's experiment with agent instructions](https://x.com/poteto/status/2128595523787431957).
