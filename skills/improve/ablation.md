# Ablation

Find out which instructions earn their context.

1. **Sort every claim** in every agent-facing file (root instructions, skills, editor rules, specs). Restates code or config: delete. Checkable by a machine: write the type, lint or test in the command the project already runs, watch it fail on a violation, delete the prose. Judgement: keep, in its shortest form.
2. **Build the trial.** One or two real tasks with hidden probes that score the result, including traps where the wrong move looks right. The untouched target should score near zero.
3. **Write the prune rule before any run.** Default: the smaller text wins unless the larger one's median beats it by 2 points.
4. **Run** three fresh agents each on *full*, *core* (surviving judgement only) and *none*, in clean copies with neutral names. Same model, same request. Test one kind of text at a time: if *full* has skills installed and *core* has none, you cannot tell which one mattered.
5. **Audit the transcripts.** Which files were opened? Did any run see text it should not have? Subagents can inherit the user's latest message, so check for it.
6. **Score** with the probes. Read every failure by hand first, since a probe can be wrong. Then have a different model rank the diffs with names, branches and messages removed.
7. **Apply the rule**, even to text you like. If everything ties at the maximum, the task was too easy to show the text helps, and it still gets cut. Turn recurring failures into checks. Then rerun with the exact text you installed, in the setup it will really run in.

Report scores per run, files never opened, and cost per condition. Three runs show large effects only.
