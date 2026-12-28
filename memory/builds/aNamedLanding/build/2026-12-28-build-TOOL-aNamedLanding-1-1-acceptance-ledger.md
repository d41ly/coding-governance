# TOOL-aNamedLanding-1 — acceptance ledger

**Serves:** journal TOOL-aNamedLanding-1
**Caused-by:** TOOL-aNamedLanding-1

No merge bar, no self-test suite and no gate leg but the naming lexicon ran in this pass. Each new arm was cut out of its
suite and run alone. The unit was laid again over main at `b917efc76f`, and every line below is what was observed there:
each arm red over that base's files, or over a staged break where one is named, and green over this change. The commands of
AC4 to AC10 ran in one scratch clone whose remote is named `proj`, its `main` declaring `land`. The gate of AC12 ran in
scratch repositories only.

**Evidences:** TOOL-aNamedLanding-1
- AC1 — `2d: 58 assertions, st=0` — the 25 rows (PINNED, 2026-12-28), each through both canonicals, `resolve_remote` and `resolve_remote_sh`. Red over the base: the rows 13, 14 and 16 to 24 do not follow the file.
- AC2 — `land|` — both parsers over the three commits, from a subdirectory. Red with `--full-tree` dropped (row 18 and the first commit), and red with a failed `ls-tree` read as no file (the commit the clone lacks).
- AC3 — `sh 12 copies 0 differ` — and `py 15 copies 0 differ`, by a byte compare of every copy with its canonical; `tools/check-wiring.sh` is among the 12 and `tools/improve/prove.py` among the 15. The parity loop of the resolver suite, run over these two rows alone, holds too.
- AC4 — `proj/land, the landed revision` — and the shim prints land's tip. Over the base the first names `proj/main` and the second prints main's tip.
- AC5 — `on 'land', which IS 'land'` — and the hook prints `refusing a raw push to land`. Over the base the hook lets that push through, exit 0.
- AC6 — `the hooks of refs/remotes/proj/land` — said in the arm's own repository, and in the scratch clone the copy is land's hook. Over the base, in the clone: `refs/remotes/proj/main tracks no file under .githooks/`.
- AC7 — `refs/remotes/proj/land` — over the base `refs/remotes/proj/main`.
- AC8 — `('witnessed', 0)` — no lander started. Over the base the lander starts.
- AC9 — `proj/other` — named with `1 shared: shared.txt (diff)`, against five shared paths over the base, which measures from main; the straggler guard answers `0 refs/remotes/proj/land` and land's tip, against `1` over the base.
- AC10 — `.governance/landing-branch at refs/remotes/proj/main does not hold one line` — the commit is refused, `read_refs` raises it, and `derive_default_branch` answers an empty string. Over the base the commit lands and both name main.
- AC11 — `keep (the default branch)` — what `branch_reconcile.py` prints for `main` and `land`, local and remote. Red with the pointer's own target left out of the kept names: `delete branch` and `delete remote branch (--remote)`.
- AC12 — `12 passed, 0 failed` — a new read, a live read, a TOML row and a line over the count are named, and a missing line is a stale row. Red over the base's gate, 7 of 12. The main loop then ran `check-remote-literals.sh` over the built tree at `a2ec29926f`: `remote-literals: clean`, exit 0. With the count of `tools/improve/prove.py` set one too high it fails, naming that row.
- AC13 — `help/landing.md` — listed with the other three pages of S7, and its section says who can change the file.
- AC14 — `F0 diff rc 0 · 107 lines` — output and exit codes of the commands of AC4 to AC10 with no declaration, base against built, in one directory with one tracked hook, the landing ticket's expiry time left out.

The arm of deviation 1 was run from its own lines over a scratch clone: held, and red with the `main` fallback kept.

The arm of deviation 5, `check_declared_branch` of the improve self-test, was called alone: `1 9` before the change, one held
and nine failed, and `10 0` after it. Red as well with the clone's own case taken out. `check_defaults` and `check_openings`,
which read the same functions, were called beside it and held.

`print_overlaps` now hands the design index the same ref the probe stands on, or none after a refusal; read in the merge and
seen in the clone with a declaration, the one without and the one with a declaration of two lines. `resolve_overlap_anchor`
was driven through `--overlaps` alone. The lease acquire calls the same function, and no arm drives it under a declaration.
