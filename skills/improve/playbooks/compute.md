# Compute

Find where work on this project ran out of CPU, memory or disk, and make it need less. This one goes first: everything else then runs faster and more agents fit on the machine.

1. **Look back**: `python3 <this skill>/scripts/history.py <project>` (`--also old-name` if it was renamed). The section on the machine getting in the way shows memory, disk and timeout failures. The waiting table shows the heavy commands. Open the sessions it names and see what else was running at the time.
2. **Measure the heavy ones** alone: time, peak memory and CPU with `/usr/bin/time -l` (macOS) or `-v` (Linux), then two at once the way agents run them, unless the machine is hot, swapping or its owner's rules say one at a time. Check free memory, swap, disk and long-running processes first.
3. **Hunt**: whole-project builds for a one-file change, no incremental or shared cache, a type check that reads generated files, test runners that start a worker per core in every worktree, watchers and servers left running, one full dependency folder per worktree, tools that load the whole project to answer one question.
4. **Fix the default**, so nobody has to remember: the script in the project, its config, its worker limit. A written rule is the last resort.
5. **Measure again** alone and in parallel. Results must be the same as before, and a full run must stay possible.

Leave caches and processes you did not start alone. List them with their size and let the user decide.
