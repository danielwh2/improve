# Evals

Turn failures that really happened into tests for the agent's own setup: instructions, skills, tools and prompts.

1. **Collect**: `python3 <this skill>/scripts/history.py <project> --days 180`. Read around the returning failures and the user's corrections. Group them by cause and keep those seen at least twice.
2. **Rebuild each one** as a folder that anyone can edit: the project as it was (a small copy with secrets and private text removed), the instructions and skills that were loaded, the user's request in their words, and a check that passes or fails by itself. Judge results, not wording. Use a blind judge only where no script can decide.
3. **Run it with the real agent**, for example `claude -p` or `codex exec`, in a clean folder outside the project, with only the setup under test loaded.
4. **Confirm it still fails** in at least 2 of 3 runs before fixing anything. A case that passes is dropped or rebuilt until it fails the way it did in real use.
5. **Set a third aside** and do not look at them again until the end.
6. **Improve one thing at a time**, tool first, then skill, then instructions. Rerun every case after each change, since a fix for one often breaks another. Keep what raises the score.
7. **Finish** with the set-aside cases, three runs each, before and after. That is the number to report.

Leave the runner in the project with one command to run it. State what the runs cost before a large batch.
