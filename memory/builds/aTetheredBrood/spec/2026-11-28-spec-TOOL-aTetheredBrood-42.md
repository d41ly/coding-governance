# TOOL-aTetheredBrood-42 — each run of the leak shapes pool makes a top directory of its own

**Status:** CLOSED · rev-1 · 2026-11-28 · node a · Tier-1 · base b9c4169b · streams tooling · order 16

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-28-build-TOOL-aTetheredBrood-42-1-acceptance-ledger.md](../build/2026-11-28-build-TOOL-aTetheredBrood-42-1-acceptance-ledger.md) | journal | — |
| [2026-11-28-build-TOOL-aTetheredBrood-42-widen-15.md](../build/2026-11-28-build-TOOL-aTetheredBrood-42-widen-15.md) | widen | — |
| [2026-11-28-prompt-TOOL-aTetheredBrood-42-1-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aTetheredBrood-42-1-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aTetheredBrood-42-2-builder.md](../prompts/2026-11-28-prompt-TOOL-aTetheredBrood-42-2-builder.md) | log | — |
| [2026-11-28-prompt-TOOL-aTetheredBrood-42-brief.md](../prompts/2026-11-28-prompt-TOOL-aTetheredBrood-42-brief.md) | research | — |
| [2026-11-28-review-TOOL-aTetheredBrood-41-42-diff-round1.md](../reviews/2026-11-28-review-TOOL-aTetheredBrood-41-42-diff-round1.md) | diff-review | TOOL-aTetheredBrood-41 |

<!-- /gen:spec-records -->

## 1. Goal

`run_pool` in `tools/process-monitor/leak_shapes.py` makes a fresh top directory on every run, so
the leak shapes leg's serial re-run inside a bar tests the shapes instead of crashing on the first
attempt's `leak` directory. This is candidate F3 of
`build/2026-11-28-build-TOOL-aTetheredBrood-40-1-research.md`. A new arm runs the pool's directory
step twice under one owned temp root and is seen red over the fixed path.

## 2. Scope (IN)

- **S1** — Item 1. `run_pool` makes its top with `tempfile.mkdtemp(prefix="leak.")`, a directory no
  earlier run made, under the temp root `init_owned_tempdir` set. Everything the run reads sits under
  that top. Observed by AC1 and AC2.
- **S2** — Item 2. A new arm `check_pool_tops` runs `run_pool` with no job twice under one owned temp
  root. It wants each run to answer and to make one new directory holding its own template. `main`
  runs it beside `check_handoffs`. Observed by AC1, AC2 and AC3.
- **S3** — The new name is re-rendered into the symbol map. Observed by AC4.

## 3. Non-goals (OUT)

- Any change to `owner.py`, `read_settled`, or how a shape is judged.
- Any shape row of `SHAPES`, and any bound or ceiling. `RUN_WALL_S` and the leg's 600 s ceiling stay.
- Removing a run's top when the run ends. A top lives until its owned root is removed: by
  `init_owned_tempdir`'s exit hook alone, or by the bar's teardown inside a bar. `--no-cleanup`
  relies on the fixtures staying.
- The runner, its shared `$WORK/tmp`, and TOOL-aTetheredBrood-40's F5 (leg groups a stopped bar
  leaves).
- Any other unit's spec, TOOL-aTetheredBrood-41's included.
- `help/process-cleanup.md`. No user-facing behaviour moves.

### Edges

- **consumes-from** `TOOL-aTetheredBrood-1` — the leak shapes leg, `run_pool` and
  `build_template`, which this unit changes and arms

## 4. Design

### Where the code was read

At `b9c4169b`, the run branch's head. `main` has no `leak_shapes.py`, so the base is the run
branch. The blob is `leak_shapes.py` `65254b0c` under `tools/process-monitor/`.

- `run_pool` joins `tempfile.gettempdir()` and `"leak"` and calls `os.makedirs(top)`
  (`tools/process-monitor/leak_shapes.py@65254b0c:1413`,
  `tools/process-monitor/leak_shapes.py@65254b0c:1414`). A second run under the same temp root
  raises `FileExistsError`, which is the research record's second defect.
- `build_template(top)` makes `top/template` by `git init` and writes its conf there
  (`tools/process-monitor/leak_shapes.py#build_template`). Each worker is handed `top` on its argv
  (`tools/process-monitor/leak_shapes.py@65254b0c:1439`), and `Fixture.build_repo` copies
  `top/template` (`tools/process-monitor/leak_shapes.py@65254b0c:740`). So every read of a run sits
  under its own top.
- `init_owned_tempdir`, nested in an owned root, sets `tempfile.tempdir` to that root's temp dir and
  makes nothing (`tools/process-monitor/leak_shapes.py@65254b0c:186`,
  `tools/process-monitor/leak_shapes.py@65254b0c:187`). A bar exports one `$WORK/tmp` to every leg
  (`tools/run-gates/run-gates.sh@6b6a898e:2519`). So a leg's re-run reuses its first attempt's temp
  root, and parallel legs write into it too.
- `main` runs `check_handoffs` (`tools/process-monitor/leak_shapes.py@65254b0c:1787`), then
  `init_owned_tempdir()` and `run_pool` (`tools/process-monitor/leak_shapes.py@65254b0c:1792`,
  `tools/process-monitor/leak_shapes.py@65254b0c:1793`).
- `build_scratch_dir` is a `tempfile.mkdtemp` directory removed by `remove_tree` on exit
  (`tools/process-monitor/leak_shapes.py#build_scratch_dir`).

### S1: the fresh top

The two lines become one:

```python
    top = tempfile.mkdtemp(prefix="leak.")
```

`mkdtemp` creates its directory exclusively under `tempfile.gettempdir()`, so a name an earlier run
or another leg made is never reused. Nothing else names the `leak` path: a `git grep` over `tools/`,
`skills/`, `help/` and `.githooks/` on 2026-11-28 found only these two lines.

### S2: the arm

`check_pool_tops` sits after `check_handoffs` and follows its `(row, red)` return and its print line.
`main` adds `reds += [red for _row, red in check_pool_tops() if red]` after the `check_handoffs` line.

```python
def check_pool_tops():
    """One `(row, red)`: `run_pool` with no job, which is its directory step alone, run twice under one
    owned temp root as a bar's serial re-run runs it. Each run must make one directory of its own,
    holding its template, and neither may raise."""
    init_owned_tempdir()
    held, made, red = tempfile.tempdir, [], ""
    with build_scratch_dir(prefix="pool-tops.") as root:
        tempfile.tempdir = root
        try:
            for turn in (1, 2):
                before = set(os.listdir(root))
                try:
                    run_pool([], True, False)
                except Exception as exc:  # the re-run's crash is this arm's red, never the leg's
                    red = "run %d raised %s: %s" % (turn, type(exc).__name__, exc)
                    break
                new = sorted(set(os.listdir(root)) - before)
                if len(new) != 1 or not os.path.isfile(
                        os.path.join(root, new[0], "template", ".process-monitor.conf")):
                    red = "run %d made %s, and not one directory of its own holding its template" % (
                        turn, ", ".join(new) or "nothing")
                    break
                made += new
        finally:
            tempfile.tempdir = held
    print("pool-tops\t%s" % ("RED: " + red if red else "ok: two runs made %s" % " and ".join(made)))
    return [("pool-tops", red)]
```

Why it is shaped this way:

- `init_owned_tempdir()` first gives the arm the leg's owned root, or the bar's. The later call in
  `main` then takes the nested branch and returns the same temp dir, so a leg still has one owned
  root.
- The arm's root is a `build_scratch_dir` directory inside that owned temp dir. A bar's `$WORK/tmp`
  is shared with parallel legs, so a listing of it could see another leg's files. The private root
  makes the listing this arm's alone, and it is removed when the arm ends, so the real run that
  follows shares nothing with it.
- `run_pool` with an empty job list runs only its directory step and `build_template`. It starts no
  worker and cancels its wall timer, so the arm starts no process but `git init`.
- A copy that keeps the fixed path but passes `exist_ok=True` does not raise. Its second run makes
  no new directory and re-initialises the first run's template, which is item 1's "reads from one it
  did not make". The listing reds it as `run 2 made nothing`.

Adding `check_pool_tops` adds a module name, so `python tools/codebase-map/gen_map.py --write`
re-renders `memory/map/generated/symbols.json`.

### The cuts

Each cut text stands once in the landed file, which the probe script asserts:

| copy | the cut | `pool-tops` reads |
|---|---|---|
| `fixed` | the `mkdtemp` line becomes the two lines of `65254b0c`, `os.makedirs(top)` | `RED: run 2 raised FileExistsError` |
| `exist-ok` | as `fixed`, with `os.makedirs(top, exist_ok=True)` | `RED: run 2 made nothing` |

The `fixed` copy is `run_pool` as it stands at `b9c4169b`, so its red is also item 1's red against
the code before the fix.

Every row of this table was prototyped on node a on 2026-11-28, over a scratch copy of
`leak_shapes.py` carrying the code above. The landed copy read `ok: two runs made leak.mso7lx0i and
leak.0irgmoxl` in 1.7 s, `fixed` read `RED: run 2 raised FileExistsError: [WinError 183] ...` in
2.4 s, and `exist-ok` read `RED: run 2 made nothing, ...` in 1.2 s (PINNED, node a, 2026-11-28,
one run each). Each probe's owned root was gone after it exited.

### What the arm does not check

- A copy that makes a fresh top but hands its workers, or `build_template`, another path. The arm
  runs no job, and its listing sees only that one new directory holds a template.
- The bar's own reuse of `$WORK/tmp`. The arm stands in for it with one owned temp root that two
  runs share, which is what `init_owned_tempdir`'s nested branch answers in a bar.
- Whether a shape passes on the re-run. That is the leg's live run, which this unit unblocks and
  does not grade.

### Inventory

| minted | cell | grade |
|---|---|---|
| `check_pool_tops` | `py.function` | `lexicon.py --suggest` read OK on 2026-11-28 |
| `pool-tops`, the arm's printed row | none, a printed label | not graded |

### Alternatives rejected

- Removing a stale `leak` directory before `os.makedirs`. Inside a bar it could remove a tree a
  still-running attempt reads, and it reads from a directory this run did not make.
- Extracting the directory step into its own function for the arm. `run_pool` with no job already is
  that step, and the arm then grades the code the leg runs.
- Listing the owned temp dir itself instead of a private root. In a bar parallel legs write there,
  and the listing would red on their files.

### Files touched (estimate)

- `tools/process-monitor/leak_shapes.py`
- `memory/map/generated/symbols.json`, re-rendered
- this spec's Status cell
- `memory/builds/aTetheredBrood/README.md`, the rendered brief that shows that cell

Also this unit's acceptance ledger in this build's `build/` folder.

## 5. Acceptance criteria

Each probe runs from the repository root on node a. `broken` writes a temporary copy of
`leak_shapes.py` with one cut, beside a copy of the template conf, imports it ahead of the kit and
runs the arm alone:

```bash
broken() { python -B - "$1" <<'EOF'
import os, shutil, sys, tempfile
kit = os.path.abspath("tools/process-monitor")
fresh = '    top = tempfile.mkdtemp(prefix="leak.")\n'
fixed = '    top = os.path.join(tempfile.gettempdir(), "leak")\n    os.makedirs(top%s)\n'
old, new = {"none": ("", ""), "fixed": (fresh, fixed % ""),
            "exist-ok": (fresh, fixed % ", exist_ok=True")}[sys.argv[1]]
src = open(os.path.join(kit, "leak_shapes.py"), encoding="utf-8").read()
assert not old or src.count(old) == 1, "the cut %r stands %d times" % (old, src.count(old))
with tempfile.TemporaryDirectory() as copy:
    with open(os.path.join(copy, "leak_shapes.py"), "w", encoding="utf-8") as fh:
        fh.write(src.replace(old, new) if old else src)
    shutil.copy(os.path.join(kit, "process-monitor.template.conf"), copy)
    sys.path[:0] = [copy, kit]
    import leak_shapes
    print("leak_shapes from", "the copy" if os.path.dirname(leak_shapes.__file__) == copy else "the kit")
    code = 1 if [red for _row, red in leak_shapes.check_pool_tops() if red] else 0
sys.exit(code)
EOF
}
```

- **AC1** — When `broken none` runs, it prints `leak_shapes from the copy` and one `pool-tops` line
  reading `ok: two runs made`, naming two different directories that each begin `leak.`, and exits 0.
  Red when: `run_pool` still makes the fixed `leak` path, so the line reads `RED: run 2 raised
  FileExistsError` and the probe exits 1.
- **AC2** — When `broken fixed` runs, its `pool-tops` line reads `RED:` and holds
  `run 2 raised FileExistsError`, and it exits 1. When `broken exist-ok` runs, its line reads `RED:`
  and holds `run 2 made nothing`, and it exits 1.
  Red when: the arm runs `run_pool` once, or diffs a listing taken before its first run, so both
  copies read `ok`.
- **AC3** — When `grep -n "check_pool_tops() if red" tools/process-monitor/leak_shapes.py` runs, it
  prints one line, inside `main`'s `if args.check or args.shape:` block after the `check_handoffs`
  line.
  Red when: the arm is defined and never called, so the leg never runs it and the grep prints nothing.
- **AC4** — When `python tools/codebase-map/gen_map.py --check` runs, it exits 0, and
  `memory/map/generated/symbols.json` holds a `check_pool_tops` function row under
  `tools/process-monitor/leak_shapes.py`.
  Red when: the symbol map is not re-rendered, so `--check` exits 1 naming `symbols.json`.

## 6. Gates

The leak shapes leg is the main loop's to run at the close, and it runs the new arm under `--check`.
So are the two recall floor legs, whose guard the re-rendered `memory/map/generated/symbols.json`
trips.

`leak shapes (every leftover ends within its bound)` · `recall floor` · `recall floor arms`

New arm: tools/process-monitor/leak_shapes.py · covers AC1 AC2 · `check_pool_tops` over the fixed and exist-ok copies, each redding the `pool-tops` row, and the landed file reading it ok · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-11-28 · initial draft.

## 9. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "a fresh temporary top directory per run under the owned temp root, mkdtemp instead of a fixed path that a re-run collides with"`
  ranked generic run and root helpers only, none in the process-monitor kit. No existing seam fits
  beyond the ones this unit extends: `run_pool`, which owns the top, `init_owned_tempdir` and
  `build_scratch_dir`, which the arm calls as they are, and `check_handoffs`, whose `(row, red)`
  return and print line the arm follows. The task's other reuse names, `census.py`, `scope.py`,
  `reap.py`, the procmon hook, `scratch-guard.js`, the runner's teardown reap and the process ledger,
  hold no part of the pool's directory step and are not edited.
- `python tools/memory-tree/gotchas.py --for-paths tools/process-monitor/leak_shapes.py` names
  `fixture-passes-by-finding-nothing`. The `exist-ok` cut answers it: a copy that crashes nothing but
  makes nothing new still reds.
- `python tools/memory-recall/query.py` with the question "why does the leak shapes re-run crash on
  the leak directory" and the terms below printed nothing before a 300 s timeout ended it on node a
  on 2026-11-28, so no record was read from it. The brief and the research record are the evidence.
- Recall terms used: `run_pool FileExistsError makedirs leak top init_owned_tempdir gate-work owned-scratch mkdtemp rerun serial leg`
