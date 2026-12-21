# TOOL-dWellOiledMachine-51 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-51
**Caused-by:** TOOL-dWellOiledMachine-51

No merge bar and no self-test suite ran in this pass. Each criterion was observed with the unit's own code: the
fixture `python tools/runtime/spend.py --fixture` over one scratch repository under `%TEMP%` (a short `sp-` name),
the runtime, policy, memory-tree and unattended kits run from this tree against it, on node a (win32), with this
pass's change applied, from base `435ed4e43` on 2026-12-16. <!-- PINNED 2026-12-16 -->

Folded by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority:

- §6 names the fixture's builds `fx`, `gy` and `hz`. The slug grammar (`tree_lib.read_slug_class`) admits a build
  folder of three letters at least, so `resolve_build_anchor` found no unit under `fx` and the driver's
  `check_slug` would refuse `hz`. The fixture spells them `tFx`, `tGy` and `tHz`, as the other plants spell `tPos`
  and `tAct`; every figure §6 states is unchanged.
- S2 reads ended acts "through `read_act`" and names no source for a build's acts. The pending record carries no
  build, so the acts are the build's process ledger's `act` rows, the `<slug>.procs` file the supervisor writes in
  the git dir's driver sidecar. `read_act_records` keeps no `Act` field, so each act record is shown once more, and
  only when an ended act needs matching.
- S2 reads through `read_act_records`, whose 30 s `RECORD_BOUND` is the admission estimate's, which falls back to <!-- PINNED 2026-12-15 -->
  its ceiling when passed. A spend has no fallback: a cold tag index's `find` in this tree took 218 s on node a. <!-- PINNED 2026-12-15 -->
  `spend.py` raises `ledgers.RECORD_BOUND` to its own 600 s for the span of its read. <!-- PINNED 2026-12-16 -->
- S4 names no check number for `verb_close`'s refusal. It is `fail 121`, new, in `check_spend_close`, called after
  `check_owner_gates` and before the anchor round-trip.

## Observations

**Evidences:** TOOL-dWellOiledMachine-51
- The fixture printed `spend: PASS — 7 case(s) · 0 failed` and exited 0, in 5m28s. <!-- PINNED 2026-12-16 -->
- AC1 — the fixture's `python spend.py trend`, run in the scratch repository under `measured`, printed exactly
  `spend — tFx · 41200 tokens · 1h12m · 2 act(s)`, `spend — tGy · 88010 tokens · 2h40m · 1 act(s)`,
  `spend — tHz · 4000 tokens · 1m00s · 2 act(s)`, `spend — trend · 2 closed build(s) · p50 41200 · p90 88010` and
  `build.spend-cap — measured · the evidence suggests 88010; the owner sets it`, and exited 0. The open build
  `tHz` has its row and stays out of the trend. <!-- PINNED 2026-12-16 -->
- AC2 — with `tHz` holding an act record whose `Tokens-in` and `Tokens-out` read `withheld`, and an ended pending
  act with no record, `check_spend_recorded` printed two `spend — unrecorded` lines and returned 1. The driver's
  `--close tHz` exited 1 with `UNATTENDED check 121 FAILED`, both lines beneath it, and no LANDING phase. With
  `build.spend-cap = 5000` and `trace.cost = "none"` the check printed
  `spend — cap unenforceable · trace.cost none` and returned 1. <!-- PINNED 2026-12-16 -->
- AC3 — under `measured`, a 1500-token act record written through `write_act_record` printed no `cap reached`,
  and the run-state file held no `flow.on-exhausted` row. With that record removed and `build.spend-cap = 5000`,
  the same write printed `spend — cap reached · tHz · 5500 of 5000`, and the run-state file held one
  `decision · item flow.on-exhausted · reason ending …` row ending ` · cause spend-cap`. <!-- PINNED 2026-12-16 -->
- AC4 — `grep -n "spend-cap" help/runtime.md` printed the section's heading and lines naming `measured`, the
  trend's suggestion, the close's refusal and the cap's ending through `--exhausted <slug> --by spend-cap`.
  <!-- PINNED 2026-12-16 -->
- In this tree, `python tools/runtime/spend.py trend` printed `spend — trend · 0 closed build(s)` and exited 0.
  `python tools/runtime/spend.py check dWellOiledMachine` printed
  `spend — dWellOiledMachine · 0 tokens · 0s · 0 act(s)` and exited 0, in 23s on a warm index. <!-- PINNED 2026-12-15 -->
  <!-- PINNED 2026-12-16 -->

## Owed at the close

- The `New arm:` line's RED-first observation: `spend.py --fixture --plant withheld-zero` reds AC2's check, and
  `--plant cap-silent` reds AC3. Both arms are written in `tools/runtime/selftest.py`'s `test_spend` and were not
  run. Each fixture run took about 5.5 min on node a, so the arm adds about 16 min to `runtime selftest`.
  <!-- PINNED 2026-12-16 -->
- The driver's refusal census grows by `fail 121`, from 351 to 352, past the `REFUSAL_CEILINGS` token of decision
  TOOL-dWellOiledMachine-990. This pass did not raise it. The new branch's arm in the driver's suite is unwritten,
  because `tools/unattended/unattended.test.sh` is outside this pass's dispatch.
- The legs in spec §7.

## Fix pass — the harness-arms leg

The pass legs over `435ed4e43..acab459a0` reded `harness arms (fail branches armed or pinned)` on two findings,
fixed from base `e52da1d3f` on 2026-12-16 with no suite run. <!-- PINNED 2026-12-16 -->

- Check 121 branch 1 is armed: `tools/unattended/unattended.test.sh` gained an arm after check 82's close-hold
  arm. It lands `trace.cost = "none"` with `build.spend-cap = 5000` on the tracking ref, runs `--close tRun`, and
  asserts exit 1, the `UNATTENDED check 121 FAILED` text whole, and the `spend — cap unenforceable · trace.cost none`
  line beneath it. The suite at `e52da1d3f` held 0 lines carrying the branch's signature and holds 1 now. <!-- PINNED 2026-12-16 -->
  An import probe of `tools/memory-tree/check-arms.py` (`classify` over the driver's pair) read check 121 branch 1
  as armed by that file. `bash -n tools/unattended/unattended.test.sh` exited 0. <!-- PINNED 2026-12-16 -->
- `REFUSAL_CEILINGS` reads `tools/unattended/unattended.sh:352:2026-12-16:TOOL-dWellOiledMachine-51`. The same
  probe read `parse_ceilings` 352 with no malformed token, `check_id_carried` True against the decision log, and a
  census of 351 fail branches plus 1 refusal site, 352. <!-- PINNED 2026-12-16 -->
- Owed at the close: the new arm's RED-first observation and the driver suite's run. No suite ran in this pass.
  <!-- PINNED 2026-12-16 -->
