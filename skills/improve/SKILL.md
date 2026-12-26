---
name: improve
description: "Broad improvement pass over something that already exists: a codebase, app, site, document, skill, prompt or workflow. Measure, hunt for wins, attack each one, ship the survivors, repeat. Use for 'improve this repo', 'make it faster', 'cut the slop', 'find bugs', 'trim costs', 'learn from my agent history', 'do our skills earn their context'. Not for one known bug, one named tweak, or building something new."
---

# Improve

`improve [target] [lens...] [audit | quick | delusional]`

Target defaults to the current project. With no lens, pick the one or two with the most to gain from [lenses.md](lenses.md) and say why. Any goal in plain words is a lens too. `audit` reports and changes nothing, `quick` does one round, `delusional` starts at step 5.

1. **Measure** before changing anything: the lens's metric, and which checks already fail.
2. **Hunt** everywhere, reading in full. On a target too big for one sitting, go in order of likely gain and keep a ledger (findings, rejects with reasons, areas covered) at `improve/ledger.md` inside `git rev-parse --git-common-dir`, or `.improve/ledger.md` outside git. Resume from it if it exists.
3. **Attack** each finding: try to prove the thing is needed, or that the gain is noise. Look at dynamic loading, config, scripts, public exports and git history. Use a fresh subagent when you can.
4. **Ship** survivors on a new branch, one commit per win, each with before and after. For a bug, that is a test that failed and now passes; for a test, a planted bug it now catches. Revert anything that does not measure better. Outside git, keep the original in `.improve/`.
5. **Go delusional** once ideas run out, on every run except `quick`: take the lens's absurd goal as the spec and ask what would have to be true to reach it. Chase the best two or three. The goal is delusional, the evidence is not: "aimed for 100x, measured 6x".
6. **Repeat** until two hunts in a row, from different angles, find nothing new. One is enough for something you can read in one sitting.

Bringing code back to what its docs, tests or types promise is a bug fix: ship it. Everything else that changes behaviour goes on the user's list with your recommendation, including new errors where it used to cope. So do public API breaks, charging customers, auth, migrations, deleting data and anything that costs money. Push, open PRs, merge or close issues only when asked.

Finish with: before and after per metric, wins by size with risk, decisions for the user, and what you did not cover or only estimated.
