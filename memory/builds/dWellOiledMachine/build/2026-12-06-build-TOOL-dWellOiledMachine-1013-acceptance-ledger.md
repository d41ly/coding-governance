# TOOL-dWellOiledMachine-1013 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1013

No merge bar, no gate leg but the naming lexicon and no self-test suite ran in this pass. The rest was observed on
2026-12-20 over base `648298d53` on node a, each criterion first at that base and then with this pass's change applied.

**Evidences:** TOOL-dWellOiledMachine-1013
**Caused-by:** TOOL-dWellOiledMachine-1013
- AC1 — the two `suite_grant_py` blocks are equal and not empty, and the `grep -c` printed 1 (PINNED 2026-12-20). At the
  base `tools/loop/budget.py` held no block and the count was 0 (PINNED 2026-12-20). With `run_selftest` replaced by a
  print, `main` in an agent's environment with no grant exited 77 with the refusal, and in a plain shell it reached the
  print.
- AC2 — `check_descriptor_keys` returned 0 findings, and 10 at the base (PINNED 2026-12-20).
- AC3 — the list holds `unattended/hook-files` and `memory-tree/shape-run-review-fields`, and held neither at the base.
  The `compare` printed nothing. The rows hold 18 and 11 surfaces (PINNED 2026-12-20), and no `file:` path is tracked.
- AC4 — the script row's fingerprint is `a8e62710`, and was `915d9434` at the base. The anchor's count is 1, and 0 at the
  base (PINNED 2026-12-20). The marker line is followed by the opening fence.
- AC5 — the two `PLANTS` hold 63 and 49, and each note holds one `plants=` token with that number. At the base the tokens
  were 61 and 48 (PINNED 2026-12-20).
- AC6 — the plant printed `PASS record-relay`. At the base it printed `FAIL` and `KeyError: 'origin'`.
- AC7 — the first command printed nothing, and `kit.parent / homes[0] / "budget.py"` counts 1 (PINNED 2026-12-20). At the
  base the first printed one line. The suite parses under `bash -n`; its arm is owed.
- AC8 — the `tools/workflows/instructions.toml` row counts 1, and 0 at the base (PINNED 2026-12-20). Its `widened:` field
  names `2026-12-20-build-TOOL-dWellOiledMachine-1013-widen-92`, which the widen door wrote and which lists the path
  under `Keys`.
- AC9 — the count of `unattended/gate-guard.test.sh` is 0, and 1 one commit before the base (PINNED 2026-12-20), because
  the spec's own pass made the edit. `git ls-files` prints the new path.
- AC10 — the `ROUTED_COMMIT_WAIVED` count is 3, and 0 at the base (PINNED 2026-12-20). The second half is the main loop's:
  it re-stamps `memory/guides/SESSION-KICKOFF.md` in the landing commit, so this pass leaves that file alone.
- AC11 — the line holds `prepare-commit-msg`, and did not at the base.

The lexicon gate, the one gate this role runs, passed. The codebase map's generator moved `symbols.json` alone, by the
one function S1 adds.

**Owed to the close (M6):** the legs of the spec's section 7, none of which this role may run. The spec declares no new
arm. `loop budget fixtures` now needs the owner's typed line before an agent may start it, as section 4 says. The push
half of `routed commits name a specced unit` stays red until the owner answers.
