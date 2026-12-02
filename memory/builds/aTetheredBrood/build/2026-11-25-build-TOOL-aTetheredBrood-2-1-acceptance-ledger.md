# TOOL-aTetheredBrood-2 — acceptance ledger

**Serves:** journal TOOL-aTetheredBrood-2
**Caused-by:** TOOL-aTetheredBrood-2

No merge bar, no self-test suite and no gate leg ran in this pass. Every observation below is a scratch
probe on node a, 2026-11-25, of `tools/process-monitor/owner.py` as committed: the arms' own bodies run
by a scratch driver outside the suite, a live run of eight leak shapes, and the module's own CLI. Every
fixture sat in a kill-on-close job of the probe's own, and nothing else was ended. The three `New arm:`
lines of the spec's section 7 owe their RED-first observation to the main loop, at the close.

**Evidences:** TOOL-aTetheredBrood-2
- AC1 — `owner.py --print --all` — run in a scratch repository, it printed the fixture child's row with the same integer `read_start` answered through the probe's own handle.
- AC2 — `read_process_table` — with `scan_snapshot` replaced by one answering no row, then by one answering pid 4 alone, each raised `OwnerRefused`.
- AC3 — `read_identities` — three `tail` survivors each carried the fixture's session, its owner pid, a `cwd` and a dead `sid`; with the shell reader stubbed to answer nothing the same assertion was false.
- AC4 — `read_identities` — the native python row carried both names with `source` `windows` and the Git Bash stub above it neither; with the parameters reader stubbed the native half was false.
- AC5 — `read_identities` — run through the CLI over `GOV_BASH` naming an absent path, and over a real Git Bash whose `BASH_ENV` printed no `end` line, a count one too high, or slept past a 3 s bound: each exited 3 with a `git-bash` blind line, the control carried none, and the bounded one left nothing (PINNED).
- AC6 — `read_identities` — a planted random value of a fixture child was in neither the pickled return nor what `--print --all` wrote, while its session was read.
- AC7 — `read_registry` — one good, one cut and one short record answered one session and two `blind` lines naming `cut.json` and `short.json`; an absent directory answered one line.
- AC8 — `derive_ownership` — every fixture row answered the table's verdict, owner and rule number, the set of rule numbers equal to the tags the module carries; each of the 18 tagged lines removed in turn turned it red, 17 as a mismatch and 8a, the last answer, as a refusal to unpack. The archived-record rows are 128 and 129 of the fixture.
- AC9 — `LEFTOVER` — with the owner's start off by one the three rows were leftovers of the session; with an equal start, live by ancestry, live by its leader and a leftover of the call; with a start of None, all unsure.
- AC10 — `derive_ownership` — the kept editor's console child was kept; the leftover shell's no-evidence, keep-list and `denied` children were `LEFTOVER`, `KEPT` and `UNSURE`; without closing step 2 the first was `LEFTOVER`, and without the keep test of step 3 the keep-list child was.
- AC11 — `derive_ownership` — the detached record's own row and child were `LIVE` with the session gone (rows 400 and 107); with that record gone and the session alive the child was `LEFTOVER` of the launcher under either mask; with the innermost element alive and in no record it was unsure. With the record and the session both gone, rule 6a is the first match and names the session.
- AC12 — `derive_ownership` — with one blind entry no verdict was `LEFTOVER` and the unsure count rose by exactly those rows; without closing step 4 the counts stayed.
- AC13 — `owner.py --print` — in a scratch repository with no registry it exited 3 naming the absent registry, its five counts added up to its row count and no row was `LEFTOVER`.
- AC14 — `python tools/run-gates/leg_factory.py --write` — the second run left `tools/gate-legs.json` byte-identical to the first, and `grep -c "process-monitor/owner.py" tools/gate-legs.json` answered 1.
- seen-red — `process-monitor census selftest` — red `8efcea315` — green `43085f262` — `check_fresh` taken out of `check_watch_held`, so a hung older watcher keeps its slot: `test_hook_and_watcher_read_a_heartbeat_alike` fails; restored, 111 of 111
