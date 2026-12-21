# TOOL-dWellOiledMachine-1007 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1007

No merge bar and no self-test suite ran in this pass, and no command carrying a `--selftest` flag. The rest was
observed on 2026-12-20 over base `4cc7ded10` with this pass's change applied, on node a.

**Evidences:** TOOL-dWellOiledMachine-1007
**Caused-by:** TOOL-dWellOiledMachine-1007
- AC1 — `beat.py fixture --case lease-fields` exited 0 and printed an `ok` line for each of AC1's three checks: the
  two-key call, the seven-key call with both `node-hold` values joined, and the five-field `--claims`. One run took
  22 s (PINNED 2026-12-20).
- AC2 — the same run printed an `ok` line for each of AC2's five: `host` refused by name, no key refused, `lease — off`,
  `lease — none`, and the moved remote's `lease not written — `.
- AC3 — under `--plant blind-reader` the case exited 1 with two `beat: FAIL · lease-fields` lines, both AC1's, the
  `fx` row printing an empty `node-capacity` (PINNED 2026-12-20).
- AC4 — the `grep -cF` printed 1 over the working tree and 0 over the driver at the base (PINNED 2026-12-20).
- AC5 — the counts were 4, 1 and 1 (PINNED 2026-12-20), and the `git diff --no-index` exited 0. The installed copy was
  written by `adopt-unattended.sh`.
- AC6 — the `git grep` printed nothing, and the `grep -c` over `help/runtime.md` printed 3 (PINNED 2026-12-20).
- AC7 — with the spec CLOSED and the index rendered, the `ask` row's third field read `CLOSED` and its fourth
  `TOOL-dWellOiledMachine-1007`.

Two further probes. `beat.py fixture` with no case held every case, and left no scratch directory behind. `pick.py
fixture` held 10 of 10 cases (PINNED 2026-12-20): its creates, release and take run over a real bare remote, so
`check_claim_writable` still reads the fields it reads by position.

**Owed to the close (M6):** the legs of the spec's section 7, and the RED-first observation of the two new arms as the
runtime suite runs them.

## Deviation — the fixture's scratch directory is removed by the kit's `remove_tree`

The spec does not name `Fixture.remove` in `tools/runtime/beat.py`. Its `shutil.rmtree(..., ignore_errors=True)` left
each run's git objects in the temp directory, since git writes them read-only and this case is the first of the file to
hold a repository. It now calls `remove_tree` of `tools/runtime/bindings.py`, imported there and not at the top, so
`render`, which runs on every beat, loads nothing new.

## Deviation — one function the inventory does not name

`set_blind_reader` in `tools/runtime/beat.py` builds the plant's driver copy. `set_plant` swaps this module's own
functions, and this plant swaps the driver instead, through `launch.resolve_kit_dir`. It raises where either line it
rewrites is not in the driver exactly once, so the plant cannot pass by changing nothing.
