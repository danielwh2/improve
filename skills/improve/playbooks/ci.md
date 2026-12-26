# CI

Aim for 4x faster on the time from push to all checks green, and keep hunting until the wins together reach it or you can say what stops them (`quick` stops after one round).

1. **Baseline from real runs**, at least the last 20 successful ones: `gh run list --json databaseId,conclusion,createdAt,updatedAt,workflowName`, then `gh run view <id> --json jobs`. Take medians and the slowest tenth per workflow, job and step, the queue time (`created_at` to `started_at` per job, from `gh api repos/{owner}/{repo}/actions/runs/<id>/jobs`), and total billed minutes, cancelled runs included. Compare only runs of the workflow version in this checkout. A copy without runs: find the repo that holds its commits (GitHub does not always mark it as a fork), use its runs from before and after its own CI fixes, and list those fixes first. Real runs beat a replay.
2. **Find the critical path.** Only the longest chain of jobs that wait for each other decides the wall time. Work on that chain first. Speeding up anything else saves money, not waiting. Queueing is part of the path: when jobs wait longer than they run, starting fewer jobs beats making each one faster.
3. **Hunt**: installs without a cache or with a key that never hits, jobs that wait for no reason, the same build done in several jobs, everything running for a change to the docs, old runs that are not cancelled by a new push, one slow test file holding a shard, images and browsers downloaded each time, full git history, steps nobody reads, test workers that take longer to start than to test.
4. **Change the existing workflow** in small steps. Compare the plan's job limit, larger runners and faster platforms such as Blacksmith and Depot at today's prices; those go on the user's list with price and expected saving.
5. **Prove it on real runs.** CI cannot be measured on a laptop. If you may push a branch, compare at least 3 runs, cold and warm cache. If not, replay the recorded job times with your changes applied, check that the replay gives today's real time first, and call the result an estimate.

Every check that ran before must still run and still be able to fail the build. Prove it for a job you changed by breaking something on purpose.

Open the report with push to green now and after everything. Then one table with every win, also the small ones, large and safe first: `2m31s -> 1m54s (25% less)`, hours and money over 30 days at the current number of runs, and the risk. Standard runners are free for public repos: say $0 and report the hours. The table does not count towards the report's word limit.
