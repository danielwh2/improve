# Speed

Work as if someone you trust measured a 10x win in here and you have not found it yet. No number, no theory.

1. **Pick what a person waits for**: first load, opening the biggest item, saving, searching, the slowest page. Build a repeatable timing of each at real size, and at 10 to 100 times that. Small sample data hides the wins worth having.
2. **Profile before guessing.** Follow the time through startup, rendering, network, database, memory and background work. Write down where every large share goes until most of the wait is explained.
3. **Go for the shape of the work first**: work done per item that could be done once, work repeated with the same input, waiting in sequence for things that do not depend on each other, loading what is never shown, blocking what could come after. Tuning a hot line comes last.
4. **Build one win at a time**, each measured alone, median of at least 3 runs, against the same baseline. When the change is within the noise, drop it.
5. **Break it on purpose**: a huge account, an empty one, a slow or dropped connection, an old device, two actions at once, stale data after an edit. A cache needs a test showing it is refreshed.
6. **Not the one yet.** When ideas run out, look again at the largest remaining share of the wait and ask what would have to be true for it to be zero. Stop when what is left cannot be avoided, and say why.

Report what the person waits for, before and after, at which size, and the risk of each win.
