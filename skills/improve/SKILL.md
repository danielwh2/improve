---
name: improve
description: "Broad improvement pass over something that already exists: a codebase, app, site, document, skill, prompt or workflow. Measure, hunt for wins, attack each one, ship the survivors, repeat. Use for 'improve this repo', 'make it faster', 'cut the slop', 'find bugs', 'trim costs', 'fix our slow CI', 'purge junk tests', 'clean up issues and PRs', 'my machine runs out of memory', 'learn from my agent history', 'turn failures into evals', 'do our skills earn their context'. Not for one known bug, one named tweak, or building something new."
---

# Improve

`improve [target] [lens...] [audit | quick | delusional]`

Target defaults to the current project. With no lens, pick the one or two with the most to gain from [lenses.md](lenses.md) and say why. Read the playbook it links to. Any goal in plain words is a lens too. `audit` reports and changes nothing: no fixes, gains given as estimates, and only checks that write nothing to the project, `quick` does one round, `delusional` adds step 6.

1. **Measure** before changing anything. Take the lens's metric, then run every check the project has, not only the default test command: picture comparisons, examples, type checks, benchmarks. Install what they need. A check that already fails is your first lead. One you cannot run goes in the report.
2. **Hunt** everywhere, reading in full. On a target too big for one sitting, go in order of likely gain and keep a ledger (findings, rejects with reasons, areas covered) at `improve/ledger.md` inside `git rev-parse --git-common-dir`, or `.improve/ledger.md` outside git. Resume from it if it exists.
3. **Attack** each finding: try to prove the thing is needed, or that the gain is noise. Look at dynamic loading, config, scripts, public exports and git history. Settle each by running something that shows it real or not; "suspected" is unfinished work.
4. **Ship** survivors on a new branch, one commit per win, each with before and after. For a bug, that is a test that failed and now passes; for a test, a planted bug it now catches. Revert anything that does not measure better. Outside git, keep the original in `.improve/`.
5. **Repeat** from a different angle until a hunt finds nothing new, with at least two hunts unless `quick`. Then have one fresh subagent try to break the whole diff, wait for it, and fix what it proves. That is the only extra agent by default: agents share the user's usage limit, so send more only when the user asks for depth.
6. **Go delusional**, only when asked: take the lens's absurd goal as the spec and ask what would have to be true to reach it. Chase the best two or three. The goal is delusional, the evidence is not: "aimed for 100x, measured 6x".

A bug is code that breaks what its docs, tests or types promise, or that does something no user could want, written down or not. Ship the fix. A change that some users may rely on the old way goes on the user's list with your recommendation, including new errors where it used to cope. So do public API breaks, charging customers, auth, migrations, deleting data and anything that costs money. Push, open PRs, merge or close issues only when asked. When PRs are asked for, open one per win with the lens, the measured gain and the risk (low, medium, high) at the top, and rank them in your report, big and safe first.

Finish with one report of under 300 words: before and after per metric, wins by size with risk, decisions for the user, and what you did not cover or only estimated. Name every finding you held back, one line each: nothing stays only in the ledger.
