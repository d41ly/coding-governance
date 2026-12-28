# TOOL-aHonedEdge-10 — acceptance ledger

**Serves:** log TOOL-aHonedEdge-10
**Caused-by:** TOOL-aHonedEdge-10

One builder pass, committed as `924ee6b6be` and merged at `715ad72c52` on 2026-12-28, node a. "Builder" marks what the
pass observed by direct calls; "main loop" marks what was observed over the pass's tree before the merge. No held suite
was run: they wait for the owner's typed opt-in.

**Evidences:** TOOL-aHonedEdge-10
- AC1 — `run_plant` over the seven plants — builder and main loop: each `behaviour-changed`, with the words of the table.
- AC2 — `run_plant` over `a status and a clock` — builder and main loop: `proven-smaller`, nothing in `passed_over`.
- AC3 — `run_plant` with `broken='scan_difference'` — builder and main loop: `proven` is true for each of the seven.
- AC4 — `prove.run_command` over direct arms 1 and 2 — builder and main loop, inside `check_runs`: equal `left` lists that name both files, the old bytes back, each pair of arm 2 reported.
- AC5 — `prove.run_command` over direct arms 3 and 4 — builder and main loop, inside `check_runs`: `[]` for the first, `.git/index` with two lines for the second, the index's bytes unmoved.
- AC6 — `prove.derive_clocks` — builder and main loop, inside `check_runs`: one place; `scan_difference` passes the clock and reports the changed limit.
- AC7 — `bench["runs"]` and `scan_copy` — builder: 12 runs for the control on a fresh bench; over a copy of this repository a median of 0.100 s with the code of `8f3fbd1e36` and 0.101 s with the built one, PINNED on 2026-12-28, taken before the check for a link to a folder was added.
- AC8 — the two `git grep` calls — builder: the first prints nothing, the second begins in the module head; the README and the page name `.git/objects` and the clock.
- seen-red — `improve selftest` — red `924ee6b6be` — green `924ee6b6be` — by the main loop, `prove.py` of `8f3fbd1e36` in place of the built one: the seven plants read as proven and `check_runs` fails; the built one grades all eight as wanted
