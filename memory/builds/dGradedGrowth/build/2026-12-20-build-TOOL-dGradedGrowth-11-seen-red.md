# TOOL-dGradedGrowth-11 — the roles suite's arms of units 1, 2, 5 and 11 seen red on their breaks and green restored

**Serves:** log TOOL-dGradedGrowth-11 TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-5
**Made-by:** lease-dGradedGrowth
**Caused-by:** TOOL-dGradedGrowth-11

`T` is `bf8b7d87b46fd642d053a4eead07a6268868b416`, the branch at VERIFYING. Its product files equal those of `4bac29a8bd9fc44929734d6be4055892c2f50ae0`, where the green run was made. Every
run below was the whole suite, `bash tools/roles/adopt-roles.test.sh`, made on 2026-12-20 by the main loop with the
run at VERIFYING, each in its own detached worktree of `T` outside this one. A batch of breaks was written by a
script that refused an edit matching other than one place. The code of an older commit was checked out over the
roles kit's three Python files, the suite file kept at `T`.

The green run read 294 of 298 ok. Its four reds, three in arm 31 and one in arm 36, read the same on `origin/main`
at `5de5f342fef17ab851b9e309c4eb4b304af725ad`, so no unit of this build caused them. Arm 31's are
`TOOL-dFreeFlow-20`'s, and arm 36's is filed as `TOOL-dGradedGrowth-18`. Every break below failed those same four
and the cases named, and no other, unless a line says so.

What this record does not show. A batch staged several breaks at once, each in its own function or line. A case red
under a batch is put down to the break its arm names. A control line says where another break of the batch could
fail it too.

**Evidences:** TOOL-dGradedGrowth-1
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — `origin/main`'s roles code: the `body-key`, `update`, `update-crlf`, `no-receipt`, `no-row`, `lost`, `install` and `install-owned` cases
  - Red: all eight failed.
  - Green: all eight read ok.
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the `BUDGET_KEY_RE` substitution cut from `measure_source_bytes`: the budget row lowered
  - Red: `...and with only its budget lowered below its block, a BUDGET WARN note and exit 0` failed, and `crlf` with it.
  - Green: both read ok.
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the carriage-return removal cut from `measure_source_bytes`: the `crlf` case
  - Red: `crlf` failed.
  - Green: it read ok.
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — every hashed receipt row read as kit-owned: the `edited` case
  - Red: `edited` failed.
  - Green: it read ok.
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — an absent file in a base holding the kit read as a base with no kit: the `new-role` case
  - Red: `new-role` failed.
  - Green: it read ok.
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the reason left off the `BUDGET WARN` line: the `outside` and `no-remote` cases
  - Red: both failed. So did every other case whose warn line names its reason.
  - Green: all read ok.

**Evidences:** TOOL-dGradedGrowth-2
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — `origin/main`'s roles code: the `wrapped`, `overlay` and `excluded` cases
  - Red: all three failed.
  - Green: all three read ok.
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — R17's catalogue branch never taken: the `uncited` tuple with `no.such-key` added
  - Red: `roles.no-spawn and no.such-key added to the tuple, two R17 lines name roles_lib.py` failed.
  - Green: it read ok.
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the R17 unarmed note's append cut: the `unarmed` case
  - Red: `unarmed` failed.
  - Green: it read ok.

**Evidences:** TOOL-dGradedGrowth-5
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the four breaks O1 to O4 of this unit's AC1, staged together as `stage.py` writes them
  - Red: arm 51's two `FF14` rows (O1), arm 53's `hand-back` row (O2), arm 54's AC5, AC6 and AC7 rows and `wrapped` (O3), and arm 55's growth defect row (O4) failed. Arm 55's other growth rows failed with O4.
  - Green: all read ok.

**Evidences:** TOOL-dGradedGrowth-11
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the roles code before this unit, from `f536f2b250`'s parent: the `owned`, `unattributed` and `git-dir` cases
  - Red: all three failed.
  - Green: all three read ok.
  - Control: `pinned` read ok on that code, as its arm says it does.
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the `adopter-owned` test cut from `check_source_owned`: the `owned` case
  - Red: `owned` failed.
  - Green: it read ok.
  - Control: the warn-line reason break staged with it cannot fail `owned`, which prints no warn line.
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the `unattributed` test cut from `check_source_owned`: the `unattributed` case
  - Red: `unattributed` failed.
  - Green: it read ok.
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — a `gov_oid` against `oid` test added to the ownership line: the `pinned` case
  - Red: `pinned` failed, alone of the arm's cases.
  - Green: it read ok.
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the inherited `GIT_` variables kept in `read_base_source`'s git calls: the `git-dir` case
  - Red: `git-dir` failed.
  - Green: it read ok.
- seen-red — `roles adopter self-test` — red `bf8b7d87b46fd642d053a4eead07a6268868b416` — green `4bac29a8bd9fc44929734d6be4055892c2f50ae0` — the compare base read without `run_without_git_env`: the `git-dir` case
  - Red: `git-dir` failed.
  - Green: it read ok.
