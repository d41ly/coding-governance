# DEPL-dBlankedReceipt-1 acceptance ledger

**Serves:** log DEPL-dBlankedReceipt-1
**Made-by:** lease-dBlankedReceipt
**Caused-by:** DEPL-dBlankedReceipt-1

The gov-builder pass over base `7ad1bd013`. Fixtures `F` and `F2` were built under `%TEMP%`
(`D:/tmp/dbr1`, `D:/tmp/dbr2`) on branch `main`. The unit adds no arm, so no seen-red line is owed.

**Evidences:** DEPL-dBlankedReceipt-1
- AC1 — `git grep -n -A1 -F 'include = ["build-readme-slot-limits.txt"]' -- tools/memory-tree/kit.toml` — each of the two include greps printed its `include` line and then `role = "seed"`, and no `[[files]]` rule spells `path`; the `'^path = '` grep still prints the five `[[generated]]` rows S1 keeps, so that clause does not hold as written: deviation 1 (`2026-12-14-build-DEPL-dBlankedReceipt-1-deviation-1`) records it and the spec revision narrowing the grep is owed
- AC2 — `python -c ... resolve_entry(root, desc, canonical_ctx("memory-tree"))` — printed `seed 0` for the ceilings file and `seed 1` for the high-water file; the same call over the base descriptor read from `git show HEAD:tools/memory-tree/kit.toml` printed `engine 2` for both
- AC3 — `python tools/run-gates/check-receipt.py D:/tmp/dbr1` — over fixture `F` both receipt rows read `seed`, the adopter's blank left the `awk` probe printing nothing, and check-receipt exited 0 with `ok  47 engine row(s) match the receipt` and no `DRIFTED` line
- AC4 — `python tools/govkit/govkit.py update --target D:/tmp/dbr2` — over fixture `F2` it printed `role-moved [engine       ] -> seed` for both paths and the summary naming `--accept-role-moves`; `git -C T status --porcelain` printed nothing
- AC5 — `python tools/govkit/govkit.py update --target D:/tmp/dbr2 --write --accept-role-moves` — exited 0 with one `role-recorded` line per path; both rows then read `seed`, `git diff --quiet HEAD` over the two files exited 0, and check-receipt exited 0 with no `DRIFTED` line
