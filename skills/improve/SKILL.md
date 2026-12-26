---
name: improve
description: "Relentless improvement pass over something that already exists: measure it, hunt for wins, have a skeptic attack each one, ship the survivors, repeat until dry. Use for a broad pass on a codebase, app, site, UI, document, skill, prompt or workflow: 'improve this repo', 'make it faster', 'cut the slop', 'slim the tests', 'find bugs', 'trim costs', 'learn from my agent history', 'clear the backlog'. Not for one known bug, one named tweak, or building something new."
---

# Improve

`improve [target] [lens...] [audit | quick]`

| Part | Default | Meaning |
|---|---|---|
| target | current project | a repo, folder, page, document, skill or process |
| lens | you pick, see step 1 | what kind of better: `slop` `bugs` `speed` `cost` `tests` `ci` `agents` `evals` `backlog` `ui` `writing` `skill`, or any goal in plain words |
| `audit` | off | find and rank only, change nothing |
| `quick` | off | one round only |

Four words carry this skill:

- **Baseline**: the target's state before you touched it, as a number or a captured example.
- **Win**: a change with evidence that it beat the baseline and broke nothing. Without evidence it is an idea.
- **Skeptic**: a reviewer with fresh context whose only job is to prove a finding wrong.
- **Dry**: two hunts in a row, from different angles, that produced no new win. A 10x hunt counts as one. For a target you can read in one sitting, one is enough.

## 1. Frame

Read the project's own instructions; they outrank this file. Then open the matching section of [lenses.md](lenses.md) for each lens. Read only those sections. For a goal with no section, fill in "Any other goal" at the end of that file.

If no lens was given, scan the target briefly, pick the one or two lenses with the most to gain from the list above, and say why in one line. State your assumptions and start. Ask only when a wrong guess would waste the whole run.

Open the **ledger**, the run's memory. In a git repo it is `improve/ledger.md` inside the folder printed by `git rev-parse --git-common-dir`, which keeps it out of commits and shared between worktrees. Elsewhere, it is `.improve/ledger.md` beside the target. If a ledger exists, resume from it: skip covered areas and rejected ideas unless the code under them has changed.

Done when the ledger names the target, lenses, metric, commit and the list of areas to cover.

## 2. Baseline

Measure with the lens's metric. Run the project's checks and record what already fails, so old failures are never blamed on you or hidden by you. For timings, take at least three runs and keep the median and the spread.

When a metric needs a fresh reader or reviewer and you have no subagents, judge it yourself and label the result as your own judgement.

If something cannot be measured here, write down why and what evidence will stand in for it.

Done when every lens has a baseline in the ledger.

## 3. Hunt

Cover the areas one by one, reading in full what the lens needs. Record each finding with its location, evidence, expected gain and risk (low, medium, high). Mark each area covered only once it has been read.

- **Large target**: order areas by likely gain (hot paths, most-changed files, biggest files) and finish one before opening the next. Report what stayed unread.
- **Subagents available**: give each its own area and the lens section. Ask for findings, not summaries. Without subagents, work through the areas yourself in the same order.
- **Local load**: readers can run in parallel; builds, full test suites and benchmarks run one at a time. Follow any limits the machine's instructions set.

Merge findings that share a cause into one. Fix the cause, count it once.

Done when every area in this round is marked covered and each finding has evidence.

## 4. Skeptic

Give every finding to a skeptic: a fresh subagent if you have them, otherwise a separate pass where you argue the opposite side from the source itself. Batch related findings.

The skeptic looks for the reason it exists or the reason it will not help: callers beyond imports (config, entry points, build scripts, dynamic loading, string lookups, reflection), outside users of a public API, git history and linked issues, platform quirks, and gains smaller than the noise.

Verdicts: **keep**, **reject**, or **unsure**. Unsure findings go to the user's list, and so do gaps only the user can fill, such as a missing fact. Log every reject with its reason.

Done when every finding has a verdict.

## 5. Ship

In `audit` mode skip to step 7.

Work on a branch named `improve/<lens>`, in its own worktree if the current one is dirty or shared. Outside git, save the original in `.improve/` first, and record each change in the ledger where this file says commit.

Take survivors in order of gain against risk. For each one:

1. Make the smallest change that captures it. Delete what it replaces.
2. Run the relevant checks and measure again.
3. Better and nothing newly broken: commit it alone, with before and after in the message. Otherwise revert it and log why.

Every commit must be revertable without the others. Parallel editors each need their own worktree and separate files.

**Leave these for the user**, ready to approve: billing, auth, permissions, migrations, deleting data, breaking a public API, new paid services, and visible changes to product behaviour. Pushing, opening PRs, merging, publishing, and closing issues also wait until the user asks for them.

Done when every survivor is committed, reverted with a reason, or on the user's list.

## 6. Again

Skip in `quick` mode. Otherwise return to step 3 from a new angle: another area, another entry point, the worst-case user, the thing everyone assumes is fine. Shipped wins often expose new ones.

When a hunt finds nothing, make the next one a **10x hunt**: suppose an expert looked at this and found a win ten times bigger than anything in the ledger. Work out where it would have to be, then go and measure there. It is a way of looking, so report only what you measured.

Stop when dry, or when time or usage runs out. If you run out, leave the ledger ready for the next agent to resume.

## 7. Report

Run the full checks once more on the final state. Then report, briefly:

1. **Result**: baseline to final for each metric, and the branch name.
2. **Wins**: a table of change, before, after, risk, commit. Biggest first.
3. **Needs you**: decisions waiting, each with your recommendation.
4. **Real bugs** found along the way and not fixed.
5. **Not covered**: areas unread, checks that could not run, numbers that are estimates.

Remove your temp files and finished worktrees. Keep the branch, the ledger and any saved original.
