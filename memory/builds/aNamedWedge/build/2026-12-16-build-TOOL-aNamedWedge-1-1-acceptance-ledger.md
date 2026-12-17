# TOOL-aNamedWedge-1 — acceptance ledger

**Serves:** journal TOOL-aNamedWedge-1
**Caused-by:** TOOL-aNamedWedge-1

Observed by the main session at `7a90e5441`, after the unit's fourth fix pass. Each line is a direct
probe of the changed code or a grep of a changed document. The shell-hygiene selftest is a held suite
and did not run; its rows were each seen red under an in-memory mutant by the builder of the pass
that added them.

**Evidences:** TOOL-aNamedWedge-1
- AC1 — the §4 probe printed `[[True], [False], [False], [True], [False]]`.
- AC2 — `sh_hygiene.py --spawn-idioms memory/project/spawn-idiom-sites.txt . ':!*.test.sh' ':!memory/'` exited 0 with `OK — no BANNED spawn idiom, and 2420 registered site(s) in 310 row(s) match the scan`; `scan_spawn_file` over base `cbfe5ed8`'s blob of `tools/check-dead-paths.sh` printed `awk-listing` at line `[150]`, and over the port printed `[]`. The red half was read in-process, not through the leg's argv over a restored file.
- AC3 — `git hash-object tools/check-dead-paths.sh` printed `0553e9b6c27b3c46f4448b1cd9daf53919c42e02`.
- AC4 — both `grep -n` calls printed nothing, and `grep -c "awk-listing" tools/gate-lint/README.md` printed 1.
- AC5 — `grep -n "pathspec-narrowed" tools/gate-lint/sh_hygiene.py` printed line 1201, inside the `run_spawn_scan` docstring, which lists the documented misses.

## Owed to the close

The shell-hygiene selftest at `FLOOR_ASSERTIONS` 197, held without the owner's `slow suites:`.
