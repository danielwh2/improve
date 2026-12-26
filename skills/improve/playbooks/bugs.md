# Bugs

One hunter finds about 60% of what is there, whatever its instructions. So hunt three times yourself, one after another, each with fresh eyes, and write down what each hunt finds before starting the next:
- **Reading**: every source file top to bottom, scripts and adapters included. What would a user see go wrong?
- **Promise**: list every default, unit, size, limit and rule in the docs, types and comments, and compare each with what the code computes.
- **Input**: thousands of random and extreme cases (scaled, mirrored, rotated, empty, exactly at a limit, split in two, several calls before one update) through each core function, compared with a second path that should agree: another backend, an inverse, or a slow obvious version you write.

Then settle every finding: fixed with a test, disproved, or on the user's list. With `quick`, do only the reading hunt. "Proved" means an exhaustive check or a real proof. Random tests give "no counterexample in N cases".
