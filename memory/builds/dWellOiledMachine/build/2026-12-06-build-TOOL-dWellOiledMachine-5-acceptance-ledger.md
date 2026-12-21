# TOOL-dWellOiledMachine-5 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-5
**Caused-by:** TOOL-dWellOiledMachine-5

No merge bar and no self-test suite ran in this pass. Each criterion was observed through the unit's own CLIs over
scratch fixtures, on node a (win32), with this pass's change applied.
The base was `7ed982d9`, on 2026-12-14. <!-- PINNED 2026-12-14 -->

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- S3: the loop kit's verb is called as `loop_lib.py disposition --hold item.plan.exit --build <slug>`. The spec
  names `--hold <decision row>` and no build, and TOOL-dDeclaredLoop-122 asks for a verb that reads a build
  folder, so the build is named. The verb does not exist at this base: it exits 2 with its usage line. Fail
  closed: a verb that exits non-zero or prints no path finds no commit C, and `check` prints `none`, exit 1. No
  disposition record is parsed in the runtime kit (F3 option b stays refused).
- S2: `runtime.owner-harness` defaults to `auto`, which names no one adapter. A witness read under `auto` is
  judged against every registered adapter's drain, and refused where any drain precedes it. Refusing `auto`
  outright would re-read every fallback witness of a default-policy repository as unratified, which is DA-M15's
  defect. Taking one adapter for it would widen the fallback.
- S1: the default branch is the remote ladder's `refs/remotes/<remote>/<branch>` where that ref resolves, else
  HEAD, as `claim.py`'s `derive_origin_sha` reads it. A scratch repository has no remote.
- S4: the spec cites the plan gate as reading `check_owner_disposition`. At HEAD the plan gate's release is
  `authorization`, which the driver's `check_authorization` verifies, so S4 re-points that release. The
  request key is the `content-key` of the build's claim, read by `claim.py`'s `read_claim_body` in the same kit.
  A build with no claim keeps `authorization`, as a tree with no runtime kit does. An intake witness releases
  the gate as `ratified intake · <origin>`. An accepted fallback keeps `authorization`. A refused fallback,
  `none` or an unread answer holds it, and `list` prints `breakpoints: held at item.plan.exit · <line>`.
- S5: a claim commit carries no `playbook` line, so a disposition read from one prints `playbook: none`; its
  `build` is the claim's slug. A claim whose `content-key` is not the request's answers nothing. `placement.py
  record` refuses, exit 1, where the verb answers none or does not answer within its bound. With no runtime kit
  it prints the block's own lines.
- S5: `read_intake` returns a third element, the placement blocks. `intake.py show` of a key that holds only a
  placement now prints `0 receipt(s)` where it printed `none`.
- S5 names "S8's route" as a second reader. `claim.py`'s `read_claim_lines`, which calls `print_claim_lines`
  directly, is outside the declared files, so it was not re-pointed.
- AC1: the case runs over the shipped loop definition, which still carries the `item.plan.exit` stand-in row.
  S4 reads the witness whether or not that row stands, so a planted definition without it changes no reading.
- AC2: the builds are `tEarly` and `tLate`, because the record door refuses a one-letter slug.
- The fixture prints a fallback's own `check` command as `owed` while the loop kit's verb answers with its usage
  line. An owed line is never counted as a pass, and it becomes a real check once the verb lands.

**Evidences:** TOOL-dWellOiledMachine-5
- AC1: `--case codex` derived claude-code's drain at its landing commit, and no drain for a codex table with no
  `prompt-submit` row. The rule, `check_fallback_witness`, over the disposition committed after the drain
  returned `fallback · codex undrained`, exit 0. Its own `python ratify.py check` command is unobserved: it
  printed `none` and the plan gate read `held`, because the disposition verb is absent. Both lines read `owed`,
  naming TOOL-dDeclaredLoop-122.
- AC2: `--case crossing` built §4's three commits. Its own `check --build` commands are unobserved: they wait
  on TOOL-dDeclaredLoop-122, and both lines read `owed`. The rule, `check_fallback_witness`, returned
  `fallback · before drain` with the drain's short sha (exit 0) for the disposition before the drain, and
  `fallback refused · claude-code drained at` with it (exit 1) for the one after.
- AC3: `python ratify.py fixture --case intake` planted an `origin=hook` receipt, a claim and no disposition
  record. `check` printed `intake · hook` (exit 0). The loop kit's real `breakpoints.py list` printed the plan
  gate as `ratified intake · hook`.
- AC4: `python ratify.py fixture --case act-proposes` planted only an act's mailbox receipt with `proof=none`.
  `check` printed `none` (exit 1). `breakpoints.py list` printed the plan gate `held`, then
  `breakpoints: held at item.plan.exit · none`.
- AC5: `python ratify.py fixture --case dispositions` read the intake-placed build's newest passed block, and
  the claim-only build's `disposition: patch` from its claim commit. A request neither source holds printed
  `disposition — tClaimed · none` (exit 1). The real `placement.py record --request <key>` printed
  `disposition: continue` and `build: tPlaced` first, read through the `disposition` verb's subprocess.
- AC6: `grep -n "drained at" runtime.md`, run in `help/`, prints the per-harness drain sentence and the three
  verdict lines of the new section's text block.
- The whole `python ratify.py fixture` printed `ratify: PASS — 0 failed, 4 owed`, exit 0.
  The owed count was 4. <!-- DERIVED -->
  The arm's bound is 600 s. <!-- PINNED 2026-12-14 -->
- `breakpoints.py list --build tFoo` in a scratch repository with no claim still printed `authorization`.
  Over this repository, `--build dWellOiledMachine` printed `passed before placement`, as at the base.
- The planted breaks were probed once each as a check of the fixture: `drain-global` (codex),
  `ancestry-inverted` (crossing), `skip-intake` (intake) and `admit-receipt` (act-proposes) each printed
  `ratify: FAIL`. The arm's formal RED-first observation is still owed at the close.

Owed at the close:
- New arm `tools/runtime/selftest.py` (AC1-AC4): `test_ratify` runs `codex`, `crossing`, `intake` and
  `act-proposes` under `drain-global`, `ancestry-inverted`, `skip-intake` and `admit-receipt`. Each must be
  observed RED, then GREEN.
- The legs in §7: `memory hygiene`, `runtime selftest` and `runtime points registry`. Also the loop kit's legs
  over `breakpoints.py` and `placement.py`, whose `record` and plan gate this pass changed.
- AC1's and AC2's own `check` commands, owed to TOOL-dDeclaredLoop-122.
