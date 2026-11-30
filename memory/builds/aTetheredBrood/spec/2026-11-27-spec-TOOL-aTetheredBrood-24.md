# TOOL-aTetheredBrood-24 — an empty hand is not re-taken, and every guard, filter and bound of the re-take has a row that fails without it

**Status:** CLOSED · rev-1 · 2026-11-27 · node a · Tier-1 · base 3d6c1702 · streams tooling · order 15

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-27-build-TOOL-aTetheredBrood-24-1-acceptance-ledger.md](../build/2026-11-27-build-TOOL-aTetheredBrood-24-1-acceptance-ledger.md) | journal | — |
| [2026-11-27-build-TOOL-aTetheredBrood-24-widen-12.md](../build/2026-11-27-build-TOOL-aTetheredBrood-24-widen-12.md) | widen | — |
| [2026-12-01-build-TOOL-aTetheredBrood-24-widen-19.md](../build/2026-12-01-build-TOOL-aTetheredBrood-24-widen-19.md) | widen | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-24-1-spec-writer.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-24-1-spec-writer.md) | journal | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-24-2-builder.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-24-2-builder.md) | journal | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-24-brief.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-24-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

Close the four items of `reviews/2026-11-27-review-TOOL-aTetheredBrood-23-closing-diff-round1.md`.
`Fixture.check_verdicts` stops re-taking its member list when it was handed no member, and
`check_handoffs` in `tools/process-monitor/leak_shapes.py` gains a row for each guard, filter and
bound of the re-take, each seen red over a copy with that clause cut. The class item 1 names is
recorded in the bug-class catalogue.

## 2. Scope (IN)

- **S1** — Item 1. The re-take's guard in `Fixture.check_verdicts` breaks when the members handed in
  are empty, so an empty hand stays red `no member`, as before unit 23. Its docstring says the
  re-take is for members that were handed in. Observed by AC1 and AC2.
- **S2** — Item 3. The `check_handoffs` stub moves through a row's worlds. Its oracle lists every
  process the world judges, an owner included, and its member take leaves the owner out, so the two
  lists differ. Observed by AC1, AC4 and AC7.
- **S3** — Item 1's row, `empty-hand`, hands `{}` and wants a red holding `no member`. Observed by
  AC1 and AC2.
- **S4** — Item 2's row, `kept-member`, hands member 7, which the read judges `KEPT` at its own start
  beside a newcomer 8 judged `LEFTOVER`, and wants a pass. Observed by AC1 and AC3.
- **S5** — Item 3's row, `owner-left-out`, whose world holds only the owner 9, judged `KEPT`, and
  wants a red holding `no member`. Observed by AC1 and AC4.
- **S6** — Item 4's two rows. `new-start` lists the ended pid 7 again at a new start and wants it
  judged as new, a pass. `past-bound` lists a newcomer that ended on every take up to `REREADS`, and a
  judged one only after, and wants a red holding `no member`. Observed by AC1, AC5 and AC6.
- **S7** — Item 5. The class `vacuous-any-over-an-empty-input` is recorded as its own file under
  `memory/gotchas/`, gated by the `empty-hand` row, and the catalogue index is re-rendered. Observed
  by AC8.

## 3. Non-goals (OUT)

- Any change to `owner.py`, to `read_settled`, or to how any reader judges a row.
- Any shape row of `SHAPES`, any bound and any ceiling. `REREADS` stays 2.
- Any other finding of the review, including its suggestions to stage `Fixture.read_members` itself
  and to carry the cuts as armed mutations in another leg.
- Any other unit's spec, TOOL-aTetheredBrood-23's included. Its gap list stays as it is; this spec's
  own gap list below is the current one.
- `help/process-cleanup.md`. No user-facing behaviour moves.

### Edges

- **consumes-from** `TOOL-aTetheredBrood-23` — the re-take in `Fixture.check_verdicts` and the
  `check_handoffs` arm, which this unit guards and extends
- **consumes-from** `TOOL-aTetheredBrood-18` — `read_settled` and `REREADS`, called as they are

## 4. Design

### Where the code was read

At `2e4c3573`, the run branch's head. The blob is `leak_shapes.py` `0a8e39a2` under
`tools/process-monitor/`.

- The re-take loop runs `range(REREADS)` and breaks on `if any(p in verdicts for p in members):`
  (`tools/process-monitor/leak_shapes.py@0a8e39a2:914`,
  `tools/process-monitor/leak_shapes.py@0a8e39a2:915`). On an empty `members` that test is False,
  which is item 1.
- The take lists through `self.read_members()` and keeps a pid unless the hand holds it at the same
  start (`tools/process-monitor/leak_shapes.py@0a8e39a2:917`).
- The two alive checks call `fix.check_verdicts(shape.alive, fix.read_members())` with no emptiness
  guard (`tools/process-monitor/leak_shapes.py@0a8e39a2:1096`,
  `tools/process-monitor/leak_shapes.py@0a8e39a2:1113`).
- `Fixture.read_members` is the oracle's members less the owners, the watchers and the skipped calls
  (`tools/process-monitor/leak_shapes.py#Fixture.read_members`).
- `read_settled` reads once, calls `listed()` once after, and gives `UNJUDGED` to a member no read
  judged that the job still lists at its start (`tools/process-monitor/leak_shapes.py#read_settled`).
- `REREADS` is 2 (`tools/process-monitor/leak_shapes.py@0a8e39a2:1507`). `check_handoffs` has three
  rows whose stub answers one list for both reads
  (`tools/process-monitor/leak_shapes.py#check_handoffs`), and `main` runs it
  (`tools/process-monitor/leak_shapes.py@0a8e39a2:1767`).

### S1: the guard

```python
            if not members or any(p in verdicts for p in members):
                break
```

On the first turn an empty hand breaks, and `got` is empty, so the row reds `no member` as at
`d4c16583`. On a later turn `members` is the non-empty `handed`, so the new clause never bites
there. The docstring's second sentence becomes: when members were handed in and every one ended
during the read, what the oracle now lists in their place is judged instead, the list taken at most
`REREADS` times.

### S2 to S6: the arm

`check_handoffs` keeps its temporary conf, its red text and its print line. A row becomes
`(name, members, worlds, want)`, and `check_verdicts` is called with `KEPT` and a copy of `members`.
A world is `{pid: (start, image, verdict)}`. The stub keeps an index into the row's worlds, starting
at 0:

| stub part | what it answers |
|---|---|
| `read_verdicts` | a verdict for each process of the current world whose verdict is not `None`, with identity source `windows` |
| `oracle.read_members` | `{pid: (start, image)}` of the same processes |
| `read_members`, the take | moves to the next world, staying on the last, and lists every process there except pid 9 |

A `None` verdict is a process the take lists that ended before the read and the oracle's next list.
Pid 9 is an owner: the oracle lists it and the take leaves it out, as `Fixture.read_members` does.
Both stub lists are built from the world, so a row's lists differ exactly where its world holds 9 or
a `None`.

```python
    nohup = {7: (1, "nohup.exe")}
    rows = (("judged", nohup, ({8: (2, "sleep.exe", KEPT)},), None),
            ("nothing-new", nohup, ({},), "no member"),
            ("judged-wrong", nohup, ({8: (2, "sleep.exe", LEFTOVER)},), "8 sleep.exe"),
            ("empty-hand", {}, ({8: (2, "sleep.exe", KEPT)},), "no member"),
            ("kept-member", nohup, ({7: (1, "nohup.exe", KEPT), 8: (2, "sleep.exe", LEFTOVER)},
                                    {8: (2, "sleep.exe", LEFTOVER)}), None),
            ("owner-left-out", nohup, ({9: (3, "python.exe", KEPT)},), "no member"),
            ("new-start", nohup, ({}, {7: (5, "sleep.exe", KEPT)}), None),
            ("past-bound", nohup, ({},) + tuple({10 + k: (10 + k, "sleep.exe", None)} for k in range(REREADS))
             + ({20: (20, "sleep.exe", KEPT)},), "no member"))
```

The three rows of unit 23 keep their names, worlds and wants. Why each new row is shaped as it is:

- `kept-member` has a second world without 7. With 7 still listed there, a copy without the
  `any(...)` break takes 8 on turn 1 and then 7 again on turn 2, so it passes after `REREADS` turns
  and the row could not red. That was seen in the prototype.
- `owner-left-out` is `nothing-new` with the owner listed. Over a copy whose take reads the oracle,
  9 is handed on and judged `KEPT`, a pass.
- `new-start`'s first world lists nothing, so the first read has no verdict for 7, and its second
  lists pid 7 at start 5.
- `past-bound` derives its ended newcomers from `REREADS`, so the row stays correct at any value of
  the bound. The judged newcomer 20 sits one world past what `REREADS` takes reach.

The stub's index and its three readers are closures in the row loop, so no module name is added and
`memory/map/generated/symbols.json` is not regenerated.

### The cuts

Each cut text stands once in the landed file, which the probe script asserts:

| copy | the cut | rows that red |
|---|---|---|
| `bare` | `_turn in range(REREADS)` becomes `_turn in range(0)` | `judged`, `judged-wrong`, `new-start` |
| `lax` | `if not handed:` then `break` becomes `return` | `nothing-new`, `owner-left-out` |
| `vacuous` | `not members or ` is cut from the guard | `empty-hand` |
| `greedy` | `any(p in verdicts for p in members)` becomes `False` | `kept-member` |
| `oracle` | `in self.read_members().items()` becomes `in self.oracle.read_members().items()` | `owner-left-out`, `new-start` |
| `pid-only` | `members.get(p, (None,))[0] != got[0]` becomes `p not in members` | `new-start` |
| `unbounded` | `_turn in range(REREADS)` becomes `_turn in range(REREADS + 1)` | `past-bound` |

The `vacuous` copy is the landed guard of `2e4c3573`, so `empty-hand` over it is also item 1's red
against the code before the fix. `new-start` reds over `oracle` as well because the stub's oracle
reads the current world and only the take moves it, so that copy never reaches the second world.
`bare` and `unbounded` cut `_turn in range(REREADS)` and not `range(REREADS)`, which `past-bound`
also holds.

Every row of this table was prototyped on node a on 2026-11-27, over a scratch copy of
`leak_shapes.py` carrying the code above. The prototype also ran `past-bound` with `REREADS` set to
3: the landed copy passed it and `unbounded` redded it.

### What the arm does not check

- A copy that takes every listed pid, the start filter cut whole. Behind the guard a member listed
  at its own start always has a verdict, `UNJUDGED` at worst, so no row can tell; seen green in the
  prototype. The review's item 2 states the same.
- `Fixture.read_members`'s own filter of owners, watchers and skipped calls. The stub's take stands
  in for it, with pid 9 as the owner.
- That a judged process descends from the ended member, the live hand-off, and the caller-identity
  check over a successor, as unit 23 states.
- The value of `REREADS`. `past-bound` follows it.

### S7: the class record

`vacuous-selector-empty-population` does not already state the class. Its record is about a path
selector that matches nothing, so a check prints nothing and reads as a pass. This class is a
quantifier guard that stands for "something in the input was judged": `any()` over an empty input is
False and `all()` is True, so the branch it guards runs on input it was never meant for. The builder
writes `memory/gotchas/vacuous-any-over-an-empty-input.md` in the catalogue's shape:

| part | holds |
|---|---|
| front matter | `name: vacuous-any-over-an-empty-input`, a one-line `description`, `kind: class`, `universal: true` |
| Symptom | the guard is vacuous on an empty input, and the code below it runs |
| Where it bit | the re-take in `tools/process-monitor/leak_shapes.py` and its alive checks, found by item 1 of the review record named in §1 |
| The fix | test the empty input in the guard itself, and stage a row with an empty input seen red over the guard without it |
| Gated by | the `empty-hand` row of `check_handoffs` |
| Related | `vacuous-selector-empty-population`, the same silence at a path selector |

`universal: true` because the review asks it of every `any()` or `all()` guard a gate harness adds,
not only of this kit. The body backticks `tools/process-monitor/leak_shapes.py`, so it is anchored as
well. `python tools/memory-tree/gotchas.py --write` re-renders `memory/gotchas/INDEX.md`.

### Alternatives rejected

- Wrapping the loop in `if members:`. It re-indents the loop for the same effect, and the guard form
  gives the `vacuous` cut one text.
- A new `owner-left-out` row folded into `nothing-new` by giving every world the owner. Then
  `nothing-new` would red over `oracle` too and no row would name item 3 alone.
- Extending `vacuous-selector-empty-population` with this instance. Its mechanism is a selector over
  paths and its fix compares two populations, neither of which applies to a guard.

### Files touched (estimate)

- `tools/process-monitor/leak_shapes.py`
- `memory/gotchas/vacuous-any-over-an-empty-input.md`
- `memory/gotchas/INDEX.md`, re-rendered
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
old, new = {"none": ("", ""),
            "bare": ("_turn in range(REREADS)", "_turn in range(0)"),
            "lax": ("if not handed:\n                break", "if not handed:\n                return"),
            "vacuous": ("if not members or any(", "if any("),
            "greedy": ("any(p in verdicts for p in members)", "False"),
            "oracle": ("in self.read_members().items()", "in self.oracle.read_members().items()"),
            "pid-only": ("members.get(p, (None,))[0] != got[0]", "p not in members"),
            "unbounded": ("_turn in range(REREADS)", "_turn in range(REREADS + 1)")}[sys.argv[1]]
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

- **AC1** — When `broken none` runs, it prints `leak_shapes from the copy` and eight `handoff` lines,
  each reading `ok`, and exits 0. `judged`, `kept-member` and `new-start` read `ok: passed`;
  `nothing-new`, `empty-hand`, `owner-left-out` and `past-bound` hold `no member`; `judged-wrong`
  holds `8 sleep.exe LEFTOVER`.
  Red when: the guard is as it stands at `2e4c3573`, and `handoff empty-hand` reads `RED:` and holds
  `got a pass`.
- **AC2** — When `broken vacuous` runs, its `handoff empty-hand` line reads `RED:` and holds
  `got a pass`, the other seven read `ok`, and it exits 1.
  Red when: the `empty-hand` row hands member 7 and not `{}`, so the copy reads `ok` on every row.
- **AC3** — When `broken greedy` runs, its `handoff kept-member` line reads `RED:` and holds
  `8 sleep.exe LEFTOVER`, the other seven read `ok`, and it exits 1.
  Red when: `kept-member`'s second world still lists 7, the copy takes 7 again on its second turn and
  passes, and every row reads `ok`.
- **AC4** — When `broken oracle` runs, its `handoff owner-left-out` line reads `RED:` and holds
  `got a pass`, its `handoff new-start` line reads `RED:`, the other six read `ok`, and it exits 1.
  Red when: the stub's take and its oracle answer one list, as at `2e4c3573`, and `owner-left-out`
  reads `ok`.
- **AC5** — When `broken pid-only` runs, its `handoff new-start` line reads `RED:` and holds
  `no member`, the other seven read `ok`, and it exits 1.
  Red when: `new-start`'s second world lists 7 at its handed start 1, so both files leave it out and
  the landed file reds it too.
- **AC6** — When `broken unbounded` runs, its `handoff past-bound` line reads `RED:` and holds
  `got a pass`, the other seven read `ok`, and it exits 1.
  Red when: `past-bound`'s judged newcomer sits within `REREADS` takes, the landed file passes it, and
  AC1 reds.
- **AC7** — When `broken bare` runs, its `judged`, `judged-wrong` and `new-start` lines read `RED:`
  and the other five read `ok`. When `broken lax` runs, its `nothing-new` and `owner-left-out` lines
  read `RED:` and the other six read `ok`. Each exits 1.
  Red when: the reworked stub lists member 7 in `judged`'s world, so the bare copy judges it and
  `judged` reads `ok`.
- **AC8** — When `python tools/memory-tree/gotchas.py --for-paths tools/process-monitor/leak_shapes.py`
  runs, it prints a `vacuous-any-over-an-empty-input (universal)` item naming the new record's file
  under the catalogue folder. When `python tools/memory-tree/gotchas.py --check` runs, it exits 0.
  Red when: the record's front matter is indented, so no class is read from it, or
  `memory/gotchas/INDEX.md` is not re-rendered and `--check` exits 1.
  cost: about 17 s for `--check` (PINNED, node a, 2026-11-27, over the tree at `2e4c3573`).

## 6. Gates

The census selftest and the leak shapes leg are the main loop's to run at the close, and the two
recall floor legs, whose guard the new and re-rendered files under `memory/gotchas/` trip.

`process-monitor census selftest` · `leak shapes (every leftover ends within its bound)` · `recall floor` · `recall floor arms`

New arm: tools/process-monitor/leak_shapes.py · covers AC2 AC3 AC4 AC5 AC6 AC7 · `check_handoffs` over the vacuous, greedy, oracle, pid-only and unbounded copies, each redding its own row, and over the bare and lax copies · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-11-27 · initial draft.

## 9. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "a stub fixture whose oracle list and member list differ, staged rows that red when a re-take guard is cut"`
  ranked generic row and fixture helpers only, none in the process-monitor kit. No existing seam fits
  beyond the ones this unit extends: `Fixture.check_verdicts`, which owns the guard, and
  `check_handoffs`, whose rows, red text and temporary conf the new rows follow. The task's other
  reuse names, `census.py`, `scope.py`, `reap.py`, the procmon hook, `scratch-guard.js`, the
  runner's teardown reap and the process ledger, hold no part of the verdict check and are not
  edited.
- `python tools/memory-recall/query.py` returned this unit's brief, the review record, this build's
  run log and nothing that disagrees with the code read at `2e4c3573`. `gotchas.py --for-paths` over
  `tools/process-monitor/leak_shapes.py` names no class for a quantifier guard over an empty input.
- Recall terms used: `vacuous any empty-input guard re-take check_verdicts check_handoffs stub oracle read_members REREADS start-filter no-member`
