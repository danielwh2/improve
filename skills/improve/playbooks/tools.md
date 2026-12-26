# Tools

Find where agents wait, retry and stumble on this project, and fix the tool.

1. **Look back**: `python3 <this skill>/scripts/history.py <project>` (`--also old-name` if it was renamed, `--all` for every project). It lists time waited per command, repeats, failures that return in several sessions, and moments the user stepped in. Hardly any sessions means the wrong name or folder: look for a rename or a project with the same first commit, and audit that one.
2. **Open the sessions behind the top rows** before deciding anything. A long call may have waited for a permission prompt. A 2 or 10 minute call is often a timeout around something that never ends. Look at what came just before a hang, since the same error often precedes it every time.
3. **Rank by total time lost**: how often times how long, retries included. Count the agent's own time too: a fast tool called 900 times with nearly the same text is a missing script, and the same test run 40 times in a row can run side by side.
4. **Fix in this order**: make the command fast, make it impossible to get wrong, make its error say what to do, and only then write a line of instructions. Typical wins: a script that runs only what changed, output cut to what matters, a check that ends instead of watching, a missing tool installed by setup, a safe command allowed so it stops asking.
5. **Prove each fix** by running the same command from the history before and after. Aim for 10x on the first one.

Report the hours waited in total and as a share of working time, then one table: problem, time lost now, time after, risk.

Sessions hold private text. Quote the least you can and keep it on this machine.
