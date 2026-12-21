# TOOL-dSettledFork-5 — acceptance ledger

**Serves:** log TOOL-dSettledFork-5
**Caused-by:** TOOL-dSettledFork-5

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon, which answered OK for
`run_leg_payment`, `read_paid_leg`, `write_ledger_row`, `read_red_fixes_seen`, `print_call_refused`,
`resolvePaidLeg`, `readSuiteRefusal`, `writeSuiteRefusal` and `readHeadRef`. Every observation below is
the builder's pass-time probe on 2026-12-20, node d, from base `32a4d857e25a`, whose driver and hooks
answer as those at `21816741` do for this unit's verb and phrases. Two scratch scripts ran:
`PAY`, the pay probe, builds one repository a case under `%TEMP%` (a `.memory-tree.conf` naming
`kits/gate-legs.json`, a held leg running `kits/ka/ka-suite.sh` whose mode a file in the git dir sets, a
`records` leg, one fix commit per leg with its red-fix record) and runs the driver there; `HOOK`, the
hook probe, builds one repository with a stub driver at `kits/unattended/unattended.sh` and feeds both
hooks JSON payloads through `node`, `CLAUDE_PROJECT_DIR` unset. The red readings ran the same scripts
over a `git archive` of the base's `tools/` after the edits, not before the first edit. The three
`New arm:` lines of section 7 are owed a RED-first observation at the close, and
`unattended.test.sh`, `gate-guard.test.sh` and `scratch-guard.test.sh` are suites owed whole.

**Evidences:** TOOL-dSettledFork-5
- AC1 — `run_leg_payment` — `PAY`: the base driver answered `unknown argument` and `seen red-fix` kept `held-leg · OWED · held`; after, a green suite exited 0 and the record read `SEEN` with `ledger run pay-…`, and a failing suite exited 1 and the record read `RED`.
- AC2 — `print_call_refused` — `PAY`: at BUILDING, for `bar-leg`, for `nobody-leg` and with `fix-1.txt` changed, each call exited 1 printing `--pay-leg refuses this call and writes no record`, with the ledger's digest unchanged and no `pay-ran` marker; a leg already `SEEN` exited 0, printed that nothing is owed, and ran nothing.
- AC3 — `run_leg_payment` — `PAY`: a suite exiting 77 left `gate-ledger.tsv` byte-identical, exited 77 and printed `the leg stays OWED, and the close lands it named`; a suite committing during its run left it byte-identical and exited 1 naming `a tree HEAD does not hold`.
- AC4 — `write_ledger_row` — `PAY`: over a ledger holding an `other-leg` row that row stayed byte-identical and the leg had one row; `read_ledger_row` returned `fail` and HEAD; `readOpenReds` returned `["held-leg"]` after the failing run and `[]` after a green one; the row's `awk -F'\t'` field count was 9, equal to the `%s` count of the runner's ledger `printf` read from `run-gates.sh`'s text.
- AC5 — `print_red_fixes_seen` — `PAY`: `--phase tFix VERIFYING` with two records naming the leg printed `held-leg is payable here: bash … --pay-leg tFix --leg "held-leg"` once; with an `ok` row at HEAD it printed `SEEN` and no paying command; the base driver printed none. `bash -n tools/unattended/unattended.sh` exited 0, and the driver's `fail N "` sites stayed 348 and its `exit 1`/`status=1` lines 28.
- AC6 — `resolvePaidLeg` — `HOOK`: the verb's command at VERIFYING exited 0 and wrote `s1.tsv` naming `ka-suite.sh`; at BUILDING it exited 0 and wrote nothing; with a tracked `ka-suite.sh` in another kit it wrote nothing. The base hook wrote nothing at VERIFYING.
- AC7 — `writeSuiteRefusal` — `HOOK`: `slow suites: all` then `please, no slow suites now` left `s1.tsv` empty and a `refuse` row naming `s1` and `refs/heads/b`; `gate-guard.js` then wrote no grant for `s1` (`for this session`) nor for `s2` (`for this branch`), each printing `gate-guard: no grant`; `slow suites: ka-suite.sh` restored both grants. The base hooks kept the `all` line and recorded nothing.
- AC8 — `readSuiteRefusal` — `HOOK`: fifteen wordings each recorded a row, `> no slow suites` none; a refusal then a phrase line granted, the other order refused; a plain phrase with no log created none; a Bash append to `refusals.log` exited 2; a directory in the log's place made `gate-guard.js` grant nothing.
- AC9 — `bash tools/unattended/adopt-unattended.sh` — rendered `memory/guides/UNATTENDED-VERBS.md` and `.claude/skills/unattended/SKILL.md`; the criterion's first grep listed all six files, the second both files, and `grep -n 'never revokes' help/slow-suites.md` printed nothing.
