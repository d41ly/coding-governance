# TOOL-aTetheredBrood-23 — the nohup shape judges the member its exec handed on to

**Status:** CLOSED · rev-2 · 2026-11-27 · node a · Tier-1 · base 3d6c1702 · streams tooling · order 14

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-27-build-TOOL-aTetheredBrood-23-1-acceptance-ledger.md](../build/2026-11-27-build-TOOL-aTetheredBrood-23-1-acceptance-ledger.md) | journal | — |
| [2026-11-27-build-TOOL-aTetheredBrood-23-widen-13.md](../build/2026-11-27-build-TOOL-aTetheredBrood-23-widen-13.md) | widen | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-23-1-spec-writer.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-23-1-spec-writer.md) | journal | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-23-2-builder.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-23-2-builder.md) | journal | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-23-3-spec-writer.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-23-3-spec-writer.md) | journal | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-23-4-builder.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-23-4-builder.md) | journal | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-23-brief.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-23-brief.md) | research | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-23-rev2-brief.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-23-rev2-brief.md) | research | — |
| [2026-11-27-review-TOOL-aTetheredBrood-23-closing-diff-round1.md](../reviews/2026-11-27-review-TOOL-aTetheredBrood-23-closing-diff-round1.md) | diff-review | TOOL-aTetheredBrood-22 |

<!-- /gen:spec-records -->

## 1. Goal

`Fixture.check_verdicts` in `tools/process-monitor/leak_shapes.py` judges what the oracle lists in
place of the members it was given when every one of them ended during the read. Then the `nohup`
shape stays green under the bar's own load, where AC7 of TOOL-aTetheredBrood-21 now reds it.

## 2. Scope (IN)

- **S1** — `Fixture.check_verdicts` re-takes its member list after `read_settled`. When no member it
  was given has a verdict and the fixture's member read lists processes that list does not hold, it
  judges those instead, taking the list at most `REREADS` times. When nothing new is listed, the row
  stays red with `no member`, as now. Observed by AC1, AC2 and AC5.
- **S2** — A pure arm, `check_handoffs`, sits beside `check_rereads`, and `main` runs it beside
  `check_rereads`. It stages three rows of `Fixture.check_verdicts` over a stub read and a stub
  oracle. Observed by AC1, AC2, AC3 and AC4.

## 3. Non-goals (OUT)

- Any change to `owner.py`, to `read_settled`, or to how any reader judges a row.
- Any shape row of `SHAPES`, any bound and any ceiling.
- A re-take when only some members ended. The brief's mechanism ends every member the row was given,
  and a member that still has a verdict is judged as now.
- The module docstring's LIMITS paragraph. The rule it states, that an ended member is left out,
  still holds.
- Any other unit's spec, TOOL-aTetheredBrood-21's AC7 included. It is CLOSED and frozen.
- `help/process-cleanup.md`. No user-facing behaviour moves.

### Edges

- **consumes-from** `TOOL-aTetheredBrood-21` — the drop of a member that ended during the Windows
  read, which leaves `check_verdicts` a list with no survivor, and AC7's load wrapper, which AC5
  re-runs
- **consumes-from** `TOOL-aTetheredBrood-18` — `read_settled`, `REREADS` and the row shape of
  `check_rereads`, which the new arm follows

## 4. Design

### Where the code was read

At `6b8d2a11`, the run branch's head. The blob is `leak_shapes.py` `2f3c2e21` under
`tools/process-monitor/`.

- `check_verdicts` reads the tick inline in its `read_settled` call
  (`tools/process-monitor/leak_shapes.py@2f3c2e21:909`). It judges only `members`, and an empty `got`
  raises `expected <want>, and read no member` (`tools/process-monitor/leak_shapes.py@2f3c2e21:923`).
- `read_settled` drops a member a later read lacked when the job no longer lists it, and it gives no
  verdict to a member no read judged that the job no longer lists
  (`tools/process-monitor/leak_shapes.py#read_settled`). So a member that ended mid-read leaves no
  entry in `verdicts`.
- `Fixture.read_members` is the oracle's members less the owners, the watchers and what the row set
  aside, and it records each in `self.seen` (`tools/process-monitor/leak_shapes.py#Fixture.read_members`).
  `self.oracle.read_members` holds the owners as well.
- The `nohup` row ends `kill-owner` with `alive=KEPT`, and its `verdict` is `LEFTOVER`
  (`tools/process-monitor/leak_shapes.py#build_shape`). The brief's red, `expected KEPT`, is therefore
  the alive check `fix.check_verdicts(shape.alive, fix.read_members())`
  (`tools/process-monitor/leak_shapes.py@2f3c2e21:1084`). The later call in `run_shape` takes the
  same path.
- `main` runs `check_rereads()` when `--check` or `--shape` is given
  (`tools/process-monitor/leak_shapes.py@2f3c2e21:1724`). `KIT` is the directory of the running file
  (`tools/process-monitor/leak_shapes.py@2f3c2e21:63`), and `build_template` reads the kit's
  `process-monitor.template.conf` from it (`tools/process-monitor/leak_shapes.py#build_template`).
- `tether.read_owner_conf` reads `<root>/.process-monitor.conf` and defaults nothing
  (`tools/process-monitor/tether.py#read_owner_conf`). The template conf declares mode `report`,
  bound 120, tick 20 and grace 40, which it accepts (PINNED, blob `2d054baa`).
- `leak_shapes.py` imports `shutil` and `tempfile`, and not `types`
  (`tools/process-monitor/leak_shapes.py@2f3c2e21:54`).

### S1: the re-take

The head of `check_verdicts` becomes, the rest of its body unchanged:

```python
        tick = tether.read_owner_conf(self.root)["tick"]
        verdicts, idents = read_settled(self.read_verdicts, members, tick, self.oracle.read_members)
        for _turn in range(REREADS):
            if any(p in verdicts for p in members):
                break
            handed = {p: got for p, got in self.read_members().items() if members.get(p, (None,))[0] != got[0]}
            if not handed:
                break
            self.print_line("every member ended during the read; judging %s" % render_members(handed))
            members = handed
            verdicts, idents = read_settled(self.read_verdicts, members, tick, self.oracle.read_members)
```

A process is new when the given list holds no member at its pid and start. The re-take sits before
the caller-identity check, so that check and the judgement both read the members finally judged, and
a wrong successor is named in the red by its pid and image. The docstring gains one sentence: when
every member ended during the read, what the oracle now lists in their place is judged instead, the
list taken at most `REREADS` times.

The texts `range(REREADS)` and `if not handed:` each stand once in the landed file, which is what
AC2 and AC3 cut.

### S2: the arm

`check_handoffs()` returns one `(row, red)` per row and prints `handoff <row>\t<ok or RED>`. It copies
`os.path.join(KIT, "process-monitor.template.conf")` to `.process-monitor.conf` in a
`tempfile.TemporaryDirectory`, the stub fixture's `root`. The stub fixture is a
`types.SimpleNamespace` holding `root`, `read_verdicts`, `read_members`, a no-op `print_line`, and an
`oracle` whose `read_members` answers the same list. The arm calls
`Fixture.check_verdicts(fix, KEPT, {7: (1, "nohup.exe")})`. Member 7 has ended: the stub read judges
only what the stub lists, with identity source `windows`.

| row | the stub lists | the stub read judges it | the row wants |
|---|---|---|---|
| `judged` | `{8: (2, "sleep.exe")}` | `KEPT` | a pass |
| `nothing-new` | `{}` | nothing | a `RowRed` holding `no member` |
| `judged-wrong` | `{8: (2, "sleep.exe")}` | `LEFTOVER` | a `RowRed` holding `8 sleep.exe` |

A row's red reads `expected a pass` or `expected a red naming <want>`, then `, and got ` and the
`RowRed` text or `a pass`.

No stub member is UNSURE, so `read_settled` never sleeps its 20 s tick. `import types` joins the
imports. `main` adds `reds += [red for _row, red in check_handoffs() if red]` after its
`check_rereads` line.

Each row is seen red over a copy of `leak_shapes.py` with one cut, prototyped over a scratch copy of
the code above on node a on 2026-11-27:

| copy | the cut | rows that red |
|---|---|---|
| bare | `range(REREADS)` becomes `range(0)`, no re-take | `judged` reads `no member`; `judged-wrong` reads `no member` |
| lax | `if not handed:` then `break` becomes `return` | `nothing-new` passes |

The brief asks each row to red over the copy without the re-take. `nothing-new` cannot, because the
re-take adds nothing when nothing is new, and it reads `no member` over both files. The brief's own
acceptance asks only that row 1 red there, and that rows 2 and 3 show the re-take cannot pass a
shape that leaked nothing or a wrong successor. So `nothing-new` is seen red over the lax copy, a
re-take that returns where it finds nothing.

### What the arm does not check

- That a judged process descends from the ended member. Anything the job lists in its place is
  judged, and every process in a row's job less its owners and watchers is the row's.
- The live hand-off. Only AC5's load runs reach it, and three green runs are evidence, not proof.
- The caller-identity check over a successor carrying the caller's identity. No stub row stages one.
- A re-take whose second read finds the successor ended too. The loop handles it and no row stages
  it.

### Alternatives rejected

- A `tick` keyword on `check_verdicts` for the stub. The production path would never pass it, so it
  is an option the unit does not use; the temporary conf costs one file copy.
- The re-take as a module function beside `read_settled`. The rows judge the red text, which lives
  in `check_verdicts`, so the judgement would stay unstaged.
- Judging `self.oracle.read_members()`. It holds the owners and the watchers.

### Files touched (estimate)

- `tools/process-monitor/leak_shapes.py`
- `memory/map/generated/symbols.json`, regenerated in the same commit, since `check_handoffs` is a new
  function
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
old, new = {"none": ("", ""), "bare": ("range(REREADS)", "range(0)"),
            "lax": ("if not handed:\n                break", "if not handed:\n                return")}[sys.argv[1]]
src = open(os.path.join(kit, "leak_shapes.py"), encoding="utf-8").read()
assert not old or src.count(old) == 1, "the cut %r stands %d times" % (old, src.count(old))
with tempfile.TemporaryDirectory() as copy:
    with open(os.path.join(copy, "leak_shapes.py"), "w", encoding="utf-8") as fh:
        fh.write(src.replace(old, new) if old else src)
    shutil.copy(os.path.join(kit, "process-monitor.template.conf"), copy)
    sys.path[:0] = [copy, kit]
    import leak_shapes
    print("leak_shapes from", "the copy" if os.path.dirname(leak_shapes.__file__) == copy else "the kit")
    code = 1 if [red for _row, red in leak_shapes.check_handoffs() if red] else 0
sys.exit(code)
EOF
}
```

- **AC1** — When `broken none` runs, it prints `leak_shapes from the copy`, then a `handoff judged`
  line reading `ok: passed`, a `handoff nothing-new` line reading `ok` and holding `no member`, and a
  `handoff judged-wrong` line reading `ok` and holding `8 sleep.exe LEFTOVER`, and exits 0.
  Red when: `check_verdicts` is as it stands at `6b8d2a11`, and `judged` reads `no member`.
- **AC2** — When `broken bare` runs, its `handoff judged` and `handoff judged-wrong` lines each read
  `RED:` and hold `no member`, its `handoff nothing-new` line reads `ok`, and it exits 1.
  Red when: the stub oracle still lists member 7, so nothing ended, and `judged` reads `ok` over the
  bare copy.
- **AC3** — When `broken lax` runs, its `handoff nothing-new` line reads `RED:` and holds
  `got a pass`, the other two rows read `ok`, and it exits 1.
  Red when: the `nothing-new` row's stub lists a member, and the lax copy judges it and reds nothing.
- **AC4** — When `grep -n 'in check_handoffs()' tools/process-monitor/leak_shapes.py` runs, it
  prints one line, `reds += [red for _row, red in check_handoffs() if red]` inside `main`, numbered one
  past the line `grep -n 'in check_rereads()' tools/process-monitor/leak_shapes.py` prints. The
  definition `def check_handoffs():` does not hold the text `in check_handoffs()`, so it is not printed.
  Red when: the arm is defined and `main` never calls it, so the leg never runs it.
- **AC5** — When the main loop re-runs the load wrapper of AC7 in
  `2026-11-27-spec-TOOL-aTetheredBrood-21.md`, each of its three runs prints `exit 0`.
  Red when: `leak_shapes.py` is as it stands at `8b925b6ed`, and a load run prints
  `RED: expected KEPT, and read no member` for `nohup`, as run 1 of 3 did.
  figure: PINNED, 1 of 3, the brief, node a, 2026-11-27.
  cost: at most 27 min (DERIVED, three runs times `RUN_WALL_S`, 540 s), and the load slows every
  other session on the node.
  permission: the main loop runs it, and only while no other session's bar or lander runs on node a.

## 6. Gates

The census selftest and the leak shapes leg are the main loop's to run at the close, and the two
recall floor legs, whose guard the regenerated `memory/map/generated/symbols.json` trips.

`process-monitor census selftest` · `leak shapes (every leftover ends within its bound)` · `recall floor` · `recall floor arms`

New arm: tools/process-monitor/leak_shapes.py · covers AC1 AC2 AC3 · `check_handoffs` over the bare copy, which reds `judged` and `judged-wrong`, and the lax copy, which reds `nothing-new` · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-11-27 · initial draft.
- rev-2 · 2026-11-27 · folded `2026-11-27-prompt-TOOL-aTetheredBrood-23-rev2-brief`, from the builder
  of run `wf_c274aec6-10d`. Item 1: AC4's grep matched the definition as well as the call, so it now
  greps the call's own text, `in check_handoffs()`. Item 2: §4's files touched now names
  `memory/map/generated/symbols.json`, this spec's Status cell and the rendered
  `memory/builds/aTetheredBrood/README.md`. §6 adds `recall floor` and `recall floor arms`, the legs
  whose guard `symbols.json` trips.

## 9. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "judge the processes a member handed on to when every member ended during the verdict read"`
  ranked generic readers only, none in the process-monitor kit. No existing seam fits beyond the ones
  this unit extends: `Fixture.check_verdicts`, which owns the judgement; `read_settled`, called as is;
  `Fixture.read_members`, which owns the member list; and `check_rereads`, whose row shape and stub
  read the arm follows. The task's other reuse names, `census.py`, `scope.py`, `reap.py`, the procmon
  hook, `scratch-guard.js`, the runner's teardown reap and the process ledger, hold no part of the
  verdict check and are not edited.
- `python tools/memory-recall/query.py` returned this unit's brief, TOOL-aTetheredBrood-21's spec and
  research record, and the ask TOOL-aTetheredBrood-19, and nothing that disagrees with the code read
  at `6b8d2a11`.
- Recall terms used: `check_verdicts read_settled nohup.exe sleep.exe exec hand-off ended-during-the-read no-member REREADS check_rereads oracle read_members 8a`
