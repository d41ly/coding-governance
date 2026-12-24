# TOOL-dFurnishedOrders-14 — acceptance ledger

**Serves:** journal TOOL-dFurnishedOrders-14
**Caused-by:** TOOL-dFurnishedOrders-14

No merge bar, no self-test suite and no gate leg but the naming lexicon was run in this pass, and `check_roles.py` was not run. The observations are probes over scratch files and over a scratch adopter under `%TEMP%`, scaffolded from this tree's kits, on node d, 2026-12-22, from base `a0d13aadc3`. The body of arm 65 of `tools/roles/adopt-roles.test.sh` ran as a script of its own over that adopter, and the `scan_reads` rows of `tools/hooks/scratch-guard.test.sh` ran as a script of their own; neither suite ran. OWED at the close, none of them run: the gates of the spec's section 7, `check_roles.py`, both raised floors inside their suites, and the RED-first observation of the two arms, arm 65 with `check_answered_range` answering a partial overlap and the `scan_reads` rows with `scanShellReads` reading the first entry of a command of several.

**Evidences:** TOOL-dFurnishedOrders-14
- AC1 — `tools/roles/roles_lib.py#read_excerpt` — lines 2 to 3 of a CRLF file came back with LF endings, keyed by the blob `git hash-object` gives the LF copy; the ranges `0-3`, `3-99` and `3-2` each raised naming the range.
- AC2 — `tools/roles/answered-calls.js#deriveCallRead` — the `Read` of offset 5 and limit 3 and `sed -n '5,7p' a.txt` gave `5-7`, `head -n 4 a.txt` gave `1-4`, and `cat a.txt | grep x` and `sed -i 's/x/y/' a.txt` gave no read; over a handed `10-20`, `checkAnsweredRange` answered `12-15` and none of `15-25`, another blob and `b.txt`.
- AC3 — `tools/roles/roles_lib.py#read_handed_ranges` — it and `readHandedRanges` returned the same entries for the planted order, each with `block` `input:spec` and `section` `Task`, and neither returned the fenced, the `record:` or the carried fact line.
- AC4 — `tools/roles/roles_lib.py#check_answered_range` — it and `checkAnsweredRange` answered every case of the one table alike and as written; with the Python copy of the scratch adopter staged to answer a partial overlap, the table disagreed.
- AC5 — `tools/roles/handoff.py#derive_repair_carry` — the block stood right after `input:spec`, `class=claimed` and keyed by the ask's `read=` key, in two equal renders; after the read source changed its line carried ` stale=` and the blob now there, which `checkFactKeys` admitted and refused after one more change; a live spec advancing the ask kept the block and a `CLOSED` row for the ask ended it.
- AC6 — `tools/hooks/README.md` — the grep for `SHELL_READERS` there and the grep for `repair:` in the roles kit's README each printed a line.
