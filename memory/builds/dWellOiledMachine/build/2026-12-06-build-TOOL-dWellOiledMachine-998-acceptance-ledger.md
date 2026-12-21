# TOOL-dWellOiledMachine-998 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-998
**Caused-by:** TOOL-dWellOiledMachine-998

No merge bar and no self-test suite ran in this pass, and no command carrying a `--selftest` flag. The rest was
observed on 2026-12-19 over base `f5ea118b4` with this pass's change applied.

**Evidences:** TOOL-dWellOiledMachine-998
- AC1 — `py_reads.py --list-params`, then `legacy_ledger.py compare unread-params` over its output, printed nothing
  and exited 0. Before the edit the compare printed 75 lines and exited 1 (PINNED 2026-12-19).
- AC2 — `git diff --numstat f65af94e3 -- memory/project/unread-params.txt` printed `0` added and `1` removed.
- AC3 — partly owed. These exited 0: the `fixture` runs of `beat.py`, `ledgers.py`, `ratify.py`, `intake.py` and
  `pick.py`; `shape.py --fixture --plant reconcile-shape`; `trace.py --fixture`, after the first deviation below;
  `session_binding.py --fixture --plant precompact`; `progress_fixture.py --case replay`; and the five
  `admission.py fixture --case` runs. `ratify.py` named 4 checks of its own as owed (PINNED 2026-12-19).
  Owed: `lifecycle_fixture.py --case withdraw` did not return within a 280 s bound (PINNED 2026-12-19), beside seven other fixtures
  (PINNED 2026-12-19), and was not run again. It had printed `life — item.life.snapshot · fxLife · withdrawn`, with no
  `TypeError`; the steps after that line were not seen. Owed too: `settings-merge.py --selftest` and the five
  `commit_keys.py --selftest --plant` runs, which carry the flag. In their place, a parse of the changed files bound 25
  direct calls to their definitions with none failing (PINNED 2026-12-19), the settings-merge and `lifecycle.py` calls
  among them; `FixtureStore` wrote and read a value with `home` passed by position; and every function of the
  commit-keys plant table takes two arguments.
- AC4 — partly owed. `node_salt.py --fixture` printed `node-salt: PASS`, and the six step verbs over an empty
  repository each exited 0. Owed: `gov_tag.py show hook.spawn-guard` did not return within 100 s (PINNED 2026-12-19) beside eight running
  fixtures (PINNED 2026-12-19), and was not run again. In its place `extract_hook`, called by position over
  `tools/roles/spawn-guard.fragment.json`, returned `hook.spawn-guard` at line 2 (PINNED 2026-12-19).
- AC5 — `py_reads.py --guards` exited 0 with no `RED guard` line for 'runtime selftest', over a closure of 119
  modules, and for 'process-monitor census selftest', over 14 (PINNED 2026-12-19).
- AC6 — `leg_factory.py --check` exited 0 and printed
  `leg-factory: fresh · 250 legs, the manifest is what --write renders` (PINNED 2026-12-19).
- AC7 — under `PYTHONHASHSEED` 0, 1, 2 and 3, `--guards "runtime progress fixtures"` exited 0 with one output,
  byte-equal by digest, over 122 modules (PINNED 2026-12-19).
- AC8 — owed: `py_reads.py --selftest` is a suite. In its place the arm's own lines, cut from the file, ran against
  the shipped `py_reads.py` and against a scratch copy with `sorted(names)` set back to `names`. Over the first, both
  checks held. Over the second, `four hash seeds walk one closure` was red with 4 distinct outputs (PINNED 2026-12-19),
  and `each seeded walk exits 0 and reaches a shared.py` held.

**Owed to the close (M6):** the bare 'python reads' leg; AC8 by its own command, and with it the new arm's RED and
GREEN; AC3's `withdraw` case, its settings-merge selftest and its five commit-keys plants; AC4's `gov_tag.py show`.

## Deviation — `trace.py --fixture` was red before this pass, for a file that had moved

AC3 asks that `python tools/runtime/trace.py --fixture` exit 0. It stopped on a `LookupError`: the fixture's AC3 arm
looked for `stall-recorder.js` in the unattended kit, and unit 28 moved that hook into the runtime kit. Neither line
is one this unit's table names. The arm now takes the hook from the runtime kit's own directory, where the fixture
itself lives, and the run printed `trace: PASS`. The verbs `trace` and `why` are unchanged.
