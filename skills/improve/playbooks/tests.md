# Tests

A test earns its place by catching mistakes. Measure suite time, flakes and planted bugs caught.

1. **Baseline.** Time the whole suite and each file. Run it 10 times, or 3 when it takes over 5 minutes, and once in random order, to find the flakes. Where CI exists, add its wall time and how often it failed and then passed on the same commit (`gh run list`, `gh run view --log-failed`).
2. **Find the good tests first.** Look through failed CI runs, agent history (`scripts/history.py`) and commits that fixed a bug along with a test, over the last 30 days or more. A test that caught a real mistake is protected.
3. **Plant bugs.** Make a list of 10 to 20 small realistic breaks across the code that matters, and note which tests catch each. This is the score to hold.
4. **Mark every other test** keep, trim or delete. Delete tests that cannot fail, repeat what the types prove, test the framework or a mock, pin wording or snapshots nobody reads, or check that a removed feature is still gone. Before deleting one that runs real code, break that code: if nothing else fails, keep it or replace it with a better one.
5. **Fix flakes at the cause**: shared state, real time, order, network, ports. A retry or a longer sleep hides it.
6. **Then speed**: slow setup done per test, real waits, files that could run side by side. If CI time did not drop, find what is holding it and fix that.

Finish with time before and after, tests before and after, and planted bugs caught before and after. The last number must not fall.
