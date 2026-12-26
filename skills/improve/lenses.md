# Lenses

Each lens gives a metric, where to hunt, and what the skeptic should protect. Read only the ones in play.

## slop

**Metric**: lines removed with behaviour unchanged.

**Hunt**: wrappers that only forward, comments that repeat the code, commented-out code, "legacy" paths with no users, handling for impossible states, catches that swallow errors, fallbacks that hide failures, options nobody sets, one-implementation abstractions, unused exports and dependencies, the same logic written several times. Search by behaviour as well as by name, since copies are usually renamed. For an exhaustive audit, search the web first for current examples and add them to this list.

**Protect**: anything loaded by name, string or config; public exports; workarounds for platform bugs; validation where untrusted input enters; accessibility.

## bugs

**Metric**: confirmed bugs, each with a failing test or an exact reproduction.

**Hunt**: races and stale state, missing awaits, lost errors, cleanup that never runs, boundary values, time zones, partial failure halfway through a write, retry without idempotency, cache that outlives its data, permission checks on one path but missing on its sibling. When you find one, look for its siblings across the codebase.

**Protect**: odd behaviour that a test, comment or issue shows is intended. No reproduction means it is a suspicion; report it as one.

## speed

**Metric**: what a user waits for: startup, interaction latency, page load, query time. Add memory or bundle size where they matter.

**Hunt**: profile first, then follow the largest cost. Startup work that could wait, requests in sequence that could run together, repeated queries, missing indexes, needless rerenders, main-thread work, oversized payloads and images, background jobs competing with the user.

**Protect**: correctness under bad conditions. Retest with a huge account, a slow network, an old device and a dropped connection. Reject gains inside the measurement noise.

## cost

**Metric**: money per month, or the unit that drives it: queries, tokens, compute time, storage, bandwidth.

**Hunt**: repeated database trips, queries that fetch more than they use, missing caches, huge payloads, noisy logs, jobs that run when nobody needs them, oversized models or prompts for simple work, forgotten resources. Read real bills and usage where you have access. Without them, report units saved and leave out currency.

**Protect**: reliability, backups, and the logs needed to debug an incident.

## tests

**Metric**: suite time, flake rate, and planted bugs caught.

**Hunt**: tests that cannot fail, repeat what types prove, test the framework, mirror the implementation, or check that a removed feature is still gone. Look for slow setup, real sleeps and shared state. Repeat the suspicious tests to expose flakes.

**Protect**: tests that have caught real regressions; check CI and git history for them. Before deleting a test, break the code it covers and see whether anything else fails. If nothing does, keep it or replace it with a better one.

## ci

**Metric**: wall time from push to result, and billed minutes.

**Hunt**: jobs that could run in parallel, work repeated between jobs, cold caches, full runs on changes that cannot affect them, slow runners, flaky steps that force reruns. Improve the workflows that exist. A new workflow, a new runner provider or any run that costs money goes on the user's list.

**Protect**: release, signing and security steps, and required checks.

## agents

Make this project easier for coding agents to work in.

**Metric**: time and tokens lost per session to slow tools, retries and repeated mistakes.

**Hunt**: read past sessions for this project (Claude Code keeps them in `~/.claude/projects`, Codex in `~/.codex/sessions`). Look for slow commands, commands that fail first time, files that get re-read, corrections the user made more than once, and jobs that saturated CPU or RAM. Check that history is kept for at least six months. Fix the cause: a faster script, a narrower check command, clearer output, one line in the instructions.

**Protect**: short instruction files. Prefer fixing a tool to documenting its quirk. Sessions hold secrets and private data, so quote the minimum and keep it on this machine.

## evals

Turn repeated failures into a test you can score against.

**Metric**: pass rate on cases taken from real failures.

**Hunt**: collect failures that recur in session history, then rebuild each with the same instructions, skills and tools in an isolated folder. Confirm it still fails before you change anything. Then improve the prompt, skill or tool and rerun.

**Protect**: against overfitting. Hold back about a third of the cases and score them only at the end. Run each case several times, since one pass proves little. Use the agent and plan the user already has, and ask before spending on a paid API.

## backlog

**Metric**: open items, and how many of those left are worth doing.

**Hunt**: read every open issue and PR in full against the current code, recent commits and closed items. Sort into fixed, duplicate, stale, out of scope, worth doing now, needs a decision. Lean toward closing, since items can be reopened.

**Protect**: anything a maintainer touched in the last seven days, security reports, and unmerged work worth saving. Before closing, show totals, 20 examples including the least certain, and three sample comments. After approval, check each item again for new activity right before you close it.

## ui

**Metric**: steps and time to finish the main task, plus a count of visible defects. Capture before and after at phone and desktop widths, light and dark.

**Hunt**: use the product as a first-time user. Missing loading, empty, error and long-content states; layout shift; unclear hierarchy; inconsistent spacing; several components doing one job; keyboard, focus, contrast and touch-target failures; vague copy.

**Protect**: the product's own visual language and design system. Fix within it. A new direction is a redesign, so it goes on the user's list.

## writing

Documents, pages, READMEs, posts.

**Metric**: whether a fresh reader, given only the text, can say what it is, why it matters and what to do next. Then length.

**Hunt**: a buried main point, claims without support, repetition, filler, jargon, steps that fail when followed, facts that are out of date. Run every command and open every link.

**Protect**: the author's voice, every fact, and deliberate nuance. Leave a claim you cannot verify in place and put it on the user's list; never invent support for it.

## skill

Skills, prompts and agent instructions.

**Metric**: pass rate on realistic tasks, run by a fresh agent with and without the document.

**Hunt**: steps with no clear finish, rules that conflict, lines that change nothing when removed, triggers that fire on the wrong request or miss the right one, stale paths and commands.

**Protect**: rules that came from a real correction. Look for the reason before cutting.

## Any other goal

Write these four lines in the ledger, then run the loop as normal:

- **Metric**: what would the person who asked point at to say it got better? Use a number, or side-by-side examples judged blind by a fresh reviewer.
- **Hunt**: the five to ten places where this kind of thing usually goes wrong. Research them if you do not know the field.
- **Protect**: what must stay true, and who would be upset if it changed.
- **Proof**: the cheapest check that would show a change did not help.
