# Fix brief: the attended landing's outcome record, the no-python case, and a kit path

**Serves:** research DEPL-dShippedRelease-72
**Caused-by:** DEPL-dShippedRelease-72

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. DEPL-dShippedRelease-72's builder saw the finding below in the fixture, the main loop confirmed it by reading both push sites, and it is filed as DEPL-dShippedRelease-150.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-72`, which is built at `3d4daca7b5` and merged into the run's branch: an attended landing whose push a default bar certified writes an outcome record that says so. Items 1 and 2 repair the code DEPL-dShippedRelease-12 wrote, whose own fix loop is closed, so they ride this pass. Repair the findings below in one commit, and nothing else of the spec.

### Items

1. **The attended landing never names what it pushed.** In `tools/push-main.sh`, `cmd_land` sets `LAND_SHA` just before its push and `LAND_TRIED` from the push's exit. The attended landing, the loop at the end of the file, clears both at the top of each attempt and sets neither around its own push. `write_landing_outcome` reads the allow and bar files only where `LAND_TRIED` is set, so it writes `landed-ungated`, with no allow record and no run id, for a push the bar certified. Set both around the attended push as `cmd_land` does, and check that the allow and bar files the writer then reads are this push's own, never an earlier one's: `cmd_land` clears them just before it pushes.
2. **A plant that fails without the repair.** In `tools/loop/deploy_items.py`, a case beside the `class-*` plants runs the attended landing, with no `--land`, over a default green bar, and owes `landed-gated` with the run id. Give it a row wherever the `class-*` plants have one, `tools/push-main.test.sh` included if they are listed there, with that suite's row floor raised by what you add.
3. **The no-python stop has no case.** `check_queue_admission` stops the landing with exit 1 and nothing pushed where no usable python resolves, since DEPL-dShippedRelease-72's deviation 839, and no plant or row observes it. Add one beside `admission-exits`, over a resolver that finds no python, that owes exit 1, the class `refused` and an unmoved remote.
4. **`install-prefix (shipped surface)` is red again, one spelling on one line.** In `tools/loop/deploy_items.py`, the `admission-exits` plant names its stub by one string holding the loop kit's folder and this module's file. DEPL-dShippedRelease-72 wrote it. Build it from the home and the anchor as separate values, as `write_lander_clone` now does, and look through the file for any other of that shape.

### Acceptance

- The no-python case holds, and reads MISSED where that stop lands instead.

- The new plant holds on the repaired lander and reads MISSED with either assignment taken out. Stage that break in a scratch copy or in memory, never in a commit.
- `deploy_items.py --fixture --plant` for `class-gated`, `class-ungated`, `class-refused` and `admission-exits` each give the exit they gave before the edit.
- Items 1 and 2 are outside the spec of this unit, so the commit holds the deviation record that says so.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no `--selftest`, and no kit's `adopt-*.sh --check`.

### Non-goals

No other unit, no spec edit, no push, no merge. `derive_landing_class`'s tip compare is DEPL-dShippedRelease-149 and stays as it is. `.governance/install.json` stays as it is.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-72`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- A repair that departs from the spec owes a deviation record in the same commit.
- No string in a shipped file joins a kit's folder to one of its files: `install-prefix` bans it, and it has cost this build two fix passes.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.
