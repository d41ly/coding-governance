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
- seen-red — `python resolver (behaviour + inline parity + idiom ban)` — red `b917efc76f` — green `dc24bb1bde` — the ladder with no hop, `--full-tree` dropped, and a failed read taken as no file, by the builder's direct run of the arm
- seen-red — `python resolver (behaviour + inline parity + idiom ban)` — red `2569c1d0bf` — green `2274bab2a3` — the shell parser that dropped a NUL byte, by the builder's direct run of the arm
- seen-red — `remote literals self-test` — red `b917efc76f` — green `dc24bb1bde` — the base's gate, which passes over the four new shapes, by the builder's direct run of the arm
- seen-red — `pre-push self-test` — red `b917efc76f` — green `dc24bb1bde` — the base's hook, which takes the pointer's branch, by the builder's direct run of the arm
- seen-red — `branch-guard self-test` — red `b917efc76f` — green `dc24bb1bde` — the base's hook, which falls back to the local main, by the builder's direct run of the arm
- seen-red — `straggler-guard arms` — red `b917efc76f` — green `dc24bb1bde` — the base's guard, which reads the pointer, by the builder's direct run of the arm
- seen-red — `check-wiring self-test` — red `b917efc76f` — green `dc24bb1bde` — the remote's HEAD read by itself; the skill-line arm was not seen red, by the builder's direct run of the arm
- seen-red — `runlog selftest` — red `b917efc76f` — green `dc24bb1bde` — the base's `read_refs`, by the builder's direct run of the arm
- seen-red — `branch-reconcile selftest` — red `b917efc76f` — green `dc24bb1bde` — the pointer's own target left out of the kept names, by the builder's direct run of the arm
- seen-red — `routed-commits selftest` — red `b917efc76f` — green `dc24bb1bde` — the fallback to the local main kept, by the builder's direct run of the arm
- seen-red — `improve selftest` — red `b917efc76f` — green `dc24bb1bde` — the base's `read_defaults`, which copies the pointer alone, by the builder's direct run of the arm
- seen-red — `push-main self-test` — red `2569c1d0bf` — green `2274bab2a3` — the lander that asks the ladder once, before its fetch, by the builder's direct run of the arm
- seen-red — `push-main self-test` — red `3308df2e81` — green `4736efa3db` — the stop that says nothing was merged after an earlier attempt merged, by the builder's direct run of the arm
- seen-red — `annotations-read self-test` — red `2569c1d0bf` — green `2274bab2a3` — the cache key without the declared branch's ref, by the builder's direct run of the arm
- seen-red — `loop claim fixtures` — red `2569c1d0bf` — green `2274bab2a3` — the refusal dropped and HEAD read in its place, by the builder's direct run of the arm
- seen-red — `loop parent routes` — red `2569c1d0bf` — green `2274bab2a3` — the refusal read as no remote, by the builder's direct run of the arm
- seen-red — `loop transition record` — red `2569c1d0bf` — green `2274bab2a3` — the refusal read as no remote, by the builder's direct run of the arm
- seen-red — `runtime selftest` — red `2569c1d0bf` — green `2274bab2a3` — the refusal read as no remote in both readers, by the builder's direct run of the arm
- seen-red — `runtime selftest` — red `3308df2e81` — green `4736efa3db` — the two callers that dropped the reason, by the builder's direct run of the arm
- seen-red — `govkit selftest` — red `2569c1d0bf` — green `2274bab2a3` — the renderer's refusal branch removed, by the builder's direct run of the arm
- seen-red — `pre-push run-log line` — red `2569c1d0bf` — green `2274bab2a3` — the table without the `default-branch` row, by the builder's direct run of the arm

The arm of deviation 1 was run from its own lines over a scratch clone: held, and red with the `main` fallback kept.

The arm of deviation 5, `check_declared_branch` of the improve self-test, was called alone: `1 9` before the change, one held
and nine failed, and `10 0` after it. Red as well with the clone's own case taken out. `check_defaults` and `check_openings`,
which read the same functions, were called beside it and held.

`print_overlaps` now hands the design index the same ref the probe stands on, or none after a refusal; read in the merge and
seen in the clone with a declaration, the one without and the one with a declaration of two lines. `resolve_overlap_anchor`
was driven through `--overlaps` alone. The lease acquire calls the same function, and no arm drives it under a declaration.

**The fix pass after the closing review, 2026-12-29.** It repairs H1, M1, M2, M4, M6, M7 and M8 of the round 1 report and adds the
missing exit to the table of the push hook's run-log suite; deviations 6 to 10 of this unit hold what the spec says otherwise. No bar,
no suite and no gate but the naming lexicon ran. Each arm was run from its own lines, green over this change, and red as follows.
H1: rows 117 to 121 of `tools/push-main.test.sh`, red over the lander of 2569c1d0bf, which landed or prepared each; 122, 123 and 123b
are controls, green on both. M1: the last row of the declared-branch block of `tools/hooks/annotations-read.test.sh`, red over the hook
of 2569c1d0bf, the kept answer standing after `land` moved. M2: one arm a reader, red with that reader's body put back to 2569c1d0bf's:
`claim.py` recorded the unlanded commit as `origin-sha`, `loop_parents.py` answered `withdrawn · none`, `loop_transition.py` said
`fetched or not`, `bindings.py` a bare `not-local`, `unit_holder.py` listed the clone's own register, and the driver answered `finished`
from the local `main`; the arm with two remotes and no declaration is green on both sides for each. M4: the rows `nul-inside` and
`nul-end` of `tools/lib/resolve-python.test.sh`, red in the shell half over 2569c1d0bf, which answered `land` for both. M6: three rows of
`.githooks/pre-push.test.sh`: the build-first one red with `_ld_at=0` and with the guard ending after the first branch, the one whose
source holds a space red with the line split from the left; the one with `main` first has no break of its own. M7: the `--overlaps` and
`--lease acquire` blocks of `tools/unattended/unattended.test.sh`, red with the anchor read from the remote's HEAD: `src/landed.sh`
shared, no refusal said, and the lease refused. M8: `check_declared_default` of `tools/govkit/selftest.py`, red with the refusal branch
taken out of the renderer, which answered `main`. The exits row: `write_refusal default-branch "$why"; exit 1 ;;` is in the unknown list
without it and gone with it; the two other unknown exits predate this build. With no declaration the lander's five landing forms print
what they print at 2569c1d0bf, `diff` empty over the two outputs with shas and scratch names taken out.

**The fix pass after the closing review's second round, 2026-12-29.** It repairs M1 and L1 of the round 2 report; deviations 11 and 12
of this unit hold what the spec says otherwise. No bar, no suite and no gate but the naming lexicon ran. Each arm was run from its own
lines, green over this change, and red as follows. M1: `test_declaration_refused` of `tools/runtime/selftest.py`, called alone over the
three callers of 3308df2e81, answered `('unresolved', None)` for an act no record names, `('not-local', 'unknown')` for one a tracked
record names, and `stale epoch: the act's binding reads not-local` for the guard's denial, each with no reason; the check with two
remotes, none chosen and no declaration was green on both sides. L1: row 124 of `tools/push-main.test.sh`, over the lander of
3308df2e81, whose second attempt printed `Nothing was merged or pushed; run again.` with the first attempt's merge at HEAD. Rows 117
to 121 now refuse those words as well, so they were red over that lander too and cover each of the three messages; 122, 123 and 123b
stayed green on both.
