# Cost

Find what costs money or makes users wait on the server: queries in loops, queries that fetch more than they use, missing indexes, missing or never-expiring caches, large payloads, chatty logs, jobs that run when nobody needs them, retries without a limit, model calls that are larger or more frequent than the job needs, storage nobody reads.

1. **Get the bill.** Check the providers you can reach, read only. If a bill is out of reach, ask for it at once and carry on with what can be counted: queries per request, rows and bytes read, tokens, invocations, minutes. Money appears in the report only when it comes from a real bill or a published price you name.
2. **Count per user action**, not per function. Log every trip for the main actions and put the count beside each.
3. **Try to prove each idea wrong** before building it. Who reads the stale value? What happens on a cache miss for everyone at once? Does the index slow the writes?
4. **One small change per win**, with counts before and after and a test that fails if the count climbs again.
5. **Go again** from the largest number left: "how else can this action make fewer trips?" Stop when two rounds find nothing worth shipping.

Billing, auth, migrations, deleting data and changing a paid plan wait for the user, however easy they look.
