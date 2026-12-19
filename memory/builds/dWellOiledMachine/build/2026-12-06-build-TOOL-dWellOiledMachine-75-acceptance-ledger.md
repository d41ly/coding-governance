# TOOL-dWellOiledMachine-75 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-75
**Caused-by:** TOOL-dWellOiledMachine-75

No merge bar and no self-test suite ran in this pass, and `dispatch.test.sh` did not run either.
The criteria were observed on 2026-12-14 at base `5d79a0326`, with this pass's change applied, on node a (win32). <!-- PINNED 2026-12-14 -->

Folded by M3:

- Only the `hook` verb's error exit moves to 1. `show` and `log` still refuse with exit 2: they are not packs.
- AC2 runs the real `intake.py hook` from this kit through a shim pack, `packs/intake.sh`, which execs `pyrun.sh`.
  The dispatcher runs the shim from the fixture, so the record goes under the fixture's git common dir and the
  loop and memory-tree kits still resolve beside the real kit. The fixture budget is 20000 ms, not the pack's 5000. <!-- PINNED 2026-12-14 -->
  The arm observes the exit, not the budget.
- AC3 reuses the fixture's `warn.js`, which exits 2, as a `record` row with matcher `*`. A `Bash` matcher would not
  take a `UserPromptSubmit` payload, so the pack would never run and the check would pass vacuously.
  `render_row` gains an optional matcher argument, `Bash` by default.
- `help/runtime.md`'s intake section now describes the failed pack. That path is outside Files touched, so it was
  declared with `--dispatch --writes help/runtime.md`.

**Evidences:** TOOL-dWellOiledMachine-75
- AC1: `python intake.py fixture --case unwritable`, run from the runtime kit's folder, printed
  `intake: ok · unwritable · AC5 the hook exits 1 with one `intake — not written ·` line, writing nothing`. Exit 0. <!-- PINNED 2026-12-14 -->
- AC2: a scratch probe under the system temp folder did what the new `dispatch.test.sh` section does, through
  `node dispatch.js UserPromptSubmit` against a scratch `.claude/hook-packs.json`. It used no settings file and
  did not wire this repository. The session `s1` was bound with `owner: yes`.
  With `requests/` writable, the prompt was admitted (rc 0) and one `.md` and one `.intake` were written. <!-- PINNED 2026-12-14 -->
  With a file in place of `requests/` under `"hook-failure" = "closed"`, rc was 2 and the output was <!-- PINNED 2026-12-14 -->
  `BLOCKED by dispatch: pack intake failed (exited 1) · hook-failure closed`. <!-- PINNED 2026-12-14 -->
- S1 under `open`: the same unwritable intake was admitted (rc 0) and wrote one `hook-failure` journal line. <!-- PINNED 2026-12-14 -->
- AC3: a planted `record` pack that exits 2 on `UserPromptSubmit`, under `closed`, was admitted (rc 0). Its <!-- PINNED 2026-12-14 -->
  stderr `warned by warn.js` was passed through, and the `hook-failure` count stayed at 1 before and after. <!-- PINNED 2026-12-14 -->
- AC4: observed on 2026-12-14 at base `877eb3bd6` by the closing pass. In the `spec/` folder, <!-- PINNED 2026-12-14 -->
  `grep -n "exit 1, a failed pack" 2026-10-27-spec-TOOL-dWellOiledMachine-75.md` printed line 42, S2's sketch line <!-- PINNED 2026-12-14 -->
  `write_intake(prompt, "hook", {session}) ; any error -> exit 1, a failed pack` (finding 60), and line 109, AC4's own text. <!-- PINNED 2026-12-14 -->
  In the `build/` folder, `grep -n "spec 4 §4"` and `grep -n "finding 60"` over
  `2026-12-06-build-TOOL-dWellOiledMachine-75-acceptance-ledger.md` each printed a line of it, from the resolution
  below, and each exited 0.
- The resolution AC4 reads: spec 4 went CLOSED at `7347fd686` and is frozen, so the main loop resolved by M3 that spec 75's
  S2 carries the corrected sketch line `any error -> exit 1, a failed pack`, which supersedes spec 4 §4's sketch
  line (finding 60). The builder role's spec-path guard (scratch-guard) refused that S2/AC4 edit to spec 75, and
  only gov-spec-writer may make it. Spec 4 was not edited. gov-spec-writer made the edit at rev-5 (`877eb3bd6`).

Owed at the close:
- New arm `tools/runtime/selftest.py` (AC1): RED against a hook that exits 2, then GREEN.
- New arm `tools/runtime/dispatch.test.sh` (AC2, AC3, the `DW75` checks): RED against an intake hook that exits 2
  and against a dispatcher that blocks on a record pack's exit 2, then GREEN.
- The legs in §7: `check-wiring self-test`, `policy fixtures`, `memory hygiene`, `recall floor`,
  `recall floor arms`, `runtime selftest` and `runtime points registry`.
