# DEPL-dBlankedReceipt-6 acceptance ledger

**Serves:** log DEPL-dBlankedReceipt-6
**Made-by:** owner
**Caused-by:** DEPL-dBlankedReceipt-6
**Origin:** written

The gov-builder pass over base `c7a7a81d8`. The §6 harness ran from the worktree root with its root
spelled as a POSIX path, as the record of deviation 13 states; `K` is the unit's engine and `B` is the engine of
`f651fbfca`. Each probe cuts the arm out of the suite. The suite itself did not run: its run, and the
arm's RED-first observation, are the main loop's at the close.

**Evidences:** DEPL-dBlankedReceipt-6
- AC1 — `grep -c 'run_dated_commit[0-9]' "$T"` printed `0` and `grep -c 'run_dated_commit 2026-' "$T"` printed `6`
- AC2 — `lk "$K" merge` printed `lookup fixture merge: setup ok`, then the build-index line naming `2026-09-02-spec-tFixture-64.md is staged as A`, and no `tFixture-64.md (§10 Reuse audit` line
- AC3 — `lk "$B" merge` printed `lookup fixture merge: setup ok`, then one line holding `tFixture-64.md (§10 Reuse audit` and `(a reuse_lookup citation`
- AC4 — `lk "$K" held`, `lk "$K" indel`, `lk "$K" shallow` and `lk "$K" deleting` each printed its case's `setup ok` line first; held named `tFixture-65.md (§10 Reuse audit` with `(a reuse_lookup citation`, indel named `tFixture-67.md (§10 Reuse audit` with `stopped counting at its deletion, 2026-09-01)` and not `tFixture-68.md (§10 Reuse audit`, shallow printed `the §10 lookup cutoff is SKIPPED — this is a shallow repository` and no `tFixture-69.md (§10 Reuse audit`, and deleting printed `2026-09-02-spec-tFixture-66.md is staged as A` and no `tFixture-66.md (§10 Reuse audit`
- AC5 — `lk "$K" held fails` printed nothing; the suite's `hit`, cut out and run over an empty output, printed `FAIL missing: lookup fixture held: setup ok` and set `st=1`
- AC6 — `lk "$K" held noop` printed `lookup fixture held: setup FAIL — HEAD is not born` and no engine line
- AC7 — `lk "$K" merge merged` printed `lookup fixture merge: setup FAIL — no MERGE_HEAD, so no merge is in progress`; `lk "$K" indel undeleted` printed `lookup fixture indel: setup FAIL — no commit deleting` with the lookup's path and `HEAD's history`
- AC8 — `lk "$K" deleting kept` printed `lookup fixture deleting: setup FAIL — the index still holds` with the lookup's path
- AC9 — the setup `hit` count printed `5`, and `grep -A1 '^out=\$(run_lookup_case' "$T"` printed each call followed by its own case's setup `hit`
- seen-red — `memory-hygiene self-test` — red `5513ab01a` — green `5513ab01a` — `run_lookup_case` with its own hit and miss lines, by direct check: over the engine of f651fbfca the merge case failed on the section 10 verdict of tFixture-64 and the other cases passed; over this tree's engine every case passed
