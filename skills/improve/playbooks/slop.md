# Slop

Slop is code nobody would miss. Measure lines removed with behaviour unchanged.

1. **Catalogue.** Learn the project's own style from its oldest good files, then list what breaks it: tests that cannot fail, wrappers that only forward, comments that repeat the line below, support for versions nobody runs, handling for states the types rule out, options with one caller and one value, the same logic written several times, files left by an earlier attempt.
2. **Read every source and test file in full** against that list. No sampling. With too many files for one context, go folder by folder and keep the ledger, so every file gets read.
3. **Defend each find** before cutting it. Imports are not the only callers: look in config, entry points, build scripts, dynamic loading, string lookups, public exports, templates, and anything others install or fork. Git history says why odd code is there. An odd line that fixes a real browser, a locale or a race stays, with a comment if it had none.
4. **Count each line once** when finds overlap.
5. **Cut in groups by risk**, safest first, running all checks after each group.

A helper is worth deleting only when the code gets shorter for its callers too. Bugs found on the way are reported or fixed separately, never inside a cleanup commit.

Report the kinds of slop, lines removed per kind, risk per group, and what looked dead but was needed.
