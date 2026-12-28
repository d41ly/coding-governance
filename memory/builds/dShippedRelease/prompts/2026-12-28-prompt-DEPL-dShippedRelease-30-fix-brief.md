# Fix brief: two budget plants that never reach a draw, a driver's notice read as a landing, and unit 30's arms seen red

**Serves:** research DEPL-dShippedRelease-30
**Caused-by:** DEPL-dShippedRelease-30

## The prompt

> /unattended dShippedRelease

The owner's mandate, 2026-12-26. Unit 30's builder named items 1 and 4, unit 3's named items 2 and 3, and the main loop ran item 1's plants on a clone of main at `b917efc76f`, where both miss as well.

## The brief

### Goal

FIX PASS over `DEPL-dShippedRelease-30`, which is built and merged into the run's branch at `2ebdc555f0`: the asks `DEPL-dShippedRelease-168` and `DEPL-dShippedRelease-167`, one sentence of a README, and four readings its closing bar owes, in one commit, and nothing else of the spec.

### Items

1. **Two plants miss, and the leg `loop budget fixtures` reds on them wherever it runs.** `python tools/loop/budget.py --fixture --plant driver-draws` and `--plant driver-exhausted` end MISSED. In the first, `--dispatch` refuses the fixture's unit under check 49: `--design-exit exited 2`, `SPEC_CARRIES_CUTOFF is set and the carries join refused, so the coverage cannot be read`. The fixture copies a conf that sets the cutoff into a tree that holds no design for the join to read. Find why each misses, `driver-exhausted` by its own cause and not by the first one's, and repair the fixture's world, so that the acts under test run. Weaken no refusal of the driver and none of `gen_build_index.py`, and leave no case that passes without a draw: each plant must still miss with the draw taken out of the dispatch, and with the refusal of a spent budget taken out. Read the other plants of the family for the same world, `driver-exhausted-by` and `spent-spec-round` among them, and say of each whether it reaches its act.
2. **A notice of the driver is read as a landing that is not there.** `read_landing` in `tools/loop/deploy_items.py` takes `said[-1]` of `run_queue_driver` as the record's tip. The driver prints a NOTE where `.unattended.conf` leaves out a key, `GATE_WALL` for one, and the last line is then the notice, so every landing of that repository reads `dead probe`. Take the answer by its own shape, the line that opens `tip `, or from a stream the notice is not on, whichever `run_queue_driver` and its callers already allow. The same expression stands at each other caller that parses what the driver says: read them all, repair each one whose answer has a shape, and name in your return each you left and why. One helper, never a copy per caller.
3. **One sentence is owed in `tools/loop/README.md`.** DEPL-dShippedRelease-3 added the rows `item.kits.cut` and `item.kits.notes-review` to `tools/loop/loop.toml` and could not write this page. Name both where the page names `item.kits.version`.
4. **Four arms of unit 30 were never seen red.** Take each break out again after the reading, and commit none of them: `concurrent-draws` with the budget read moved before the lease is taken; the driver taking a hold of its own round the draw; `patch-concurrent` and `patch-claims-unread` as unit 30 restated them; and the `DSR30` rows of `tools/unattended/unattended.test.sh`, each through a scratch probe of the same act against a driver without the refusal, never by running the suite. Give the line each one printed. An arm that stays green over its break is a finding: repair the arm.

### Acceptance

- Both plants of item 1 print `held`, and each misses under the two breaks the item names.
- A planted case reads one landing record the same with `GATE_WALL` in the conf and without it, and misses with the repair out.
- Each reading of item 4 is given with its line.

### Gates

The pass legs, which the main loop runs over your commit. Run no bar, no gate leg and no `*.test.sh` suite, no `--selftest`, and no kit's `adopt-*.sh --check`. Where a hook refuses you a checker, say its verdict is owed and do not work around it.

### Non-goals

No other unit, no spec edit, no push, no merge. `.governance/install.json` stays as it is. DEPL-dShippedRelease-25 builds beside you and holds `tools/govkit/`, `tools/run-gates/` and `help/deploy.md`: write none of them. No ceiling and no case bound moves, and nothing goes into `engine-two-runs-queue` or `core-routes`.

### Limitations

- The commit message ends, in this order and with nothing after it: `Pass: DEPL-dShippedRelease-30`, `Gov-Session: 4350e87b-48b5-4861-b9cb-297ad5440f0a`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`.
- A repair that departs from the spec owes a deviation record in the same commit.
- A record states no bare figure: pin it with a commit sha or the word PINNED on its line.
- Run one case at a time, each under a bound of your own above the fixture's.
- Never `git stash`. Never kill a process you did not start. Do not bump a kit version line.
