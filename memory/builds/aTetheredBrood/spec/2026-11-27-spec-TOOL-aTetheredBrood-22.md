# TOOL-aTetheredBrood-22 — unit 21's moved-start and refused-start branches each have a row that fails without them, and the ended-row rule names the Windows read it holds for

**Status:** CLOSED · rev-1 · 2026-11-27 · node a · Tier-1 · base 3d6c1702 · streams tooling · order 13

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-27-build-TOOL-aTetheredBrood-22-1-acceptance-ledger.md](../build/2026-11-27-build-TOOL-aTetheredBrood-22-1-acceptance-ledger.md) | journal | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-22-1-spec-writer.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-22-1-spec-writer.md) | journal | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-22-2-builder.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-22-2-builder.md) | journal | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-22-brief.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-22-brief.md) | research | — |
| [2026-11-27-prompt-TOOL-aTetheredBrood-22-owner-stop.md](../prompts/2026-11-27-prompt-TOOL-aTetheredBrood-22-owner-stop.md) | journal | — |
| [2026-11-27-review-TOOL-aTetheredBrood-23-closing-diff-round1.md](../reviews/2026-11-27-review-TOOL-aTetheredBrood-23-closing-diff-round1.md) | diff-review | TOOL-aTetheredBrood-23 |

<!-- /gen:spec-records -->

## 1. Goal

Closes both items of `reviews/2026-11-27-review-TOOL-aTetheredBrood-21-diff-round1.md`. Item 1, a
medium: no arm stages the moved-start or the refused-start clause of `owner.py#read_identities`, so
either can be cut and the suite stays green. Item 2, a low: the rule that an ended row is left out is
stated for both platforms, and it holds for the Windows read alone.

## 2. Scope (IN)

- **S1** — `test_an_ended_row_has_no_verdict` in `tools/process-monitor/selftest.py` gains a staged
  half. It hands `owner.read_identities` three rows over stubbed reads and checks what each row reads.
  Observed by AC1 and AC2. It is what now observes the moved-start and refused-start clauses of
  TOOL-aTetheredBrood-21's S1.
- **S2** — The module docstring of `tools/process-monitor/owner.py` and the LIMITS paragraph of
  `tools/process-monitor/leak_shapes.py` scope the ended-row rule to the Windows read, and each says
  the POSIX read keeps such a row unread. Observed by AC3.

## 3. Non-goals (OUT)

- Any change to how either reader judges a row. `read_posix_identities` keeps `build_identity()` for
  a row whose stat is gone or whose start moved. The review's other class fix, bringing it in line
  with the Windows read, is not taken.
- Any edit of `owner.py` or `leak_shapes.py` outside the two docstring paragraphs.
- TOOL-aTetheredBrood-21's spec. It is CLOSED and frozen, so its S1 keeps the line `Observed by AC1`
  and its AC8 grep keeps the phrase `ended during the read`, which this unit's S2 rewrites. This
  spec's S1 is the record of what now observes those clauses.
- The review's left-shift suggestions: a gate for `observed-by-claim-no-arm-discharges` and a
  checklist entry for `amendment-leaves-its-other-half-standing`.
- The swap of the two branches the review names as a third edit. The moved-start row reds on it too,
  because a swapped order reads row a as unread. It gets no copy of its own.
- `help/process-cleanup.md`. No behaviour moves.

### Edges

- **consumes-from** `TOOL-aTetheredBrood-21` — the drop and keep-unread branches of
  `read_identities`, the two docstring paragraphs it added, and `test_an_ended_row_has_no_verdict`,
  whose check this unit extends

## 4. Design

### Where the code was read

At `527e4274`, the run branch's head. The blobs are `owner.py` `7e5722c2`, `leak_shapes.py`
`5b7d4fc7` and `selftest.py` `9e8766ec`, all under `tools/process-monitor/`.

- The drop is `if pid not in later or (row["start"] is not None and later[pid] != row["start"]):`
  (`tools/process-monitor/owner.py@7e5722c2:705`). The keep-unread branch below it is
  `if later[pid] != row["start"]:`, which sets `build_identity()`
  (`tools/process-monitor/owner.py@7e5722c2:708`). Each text stands once in the file.
- `later` is the only `read_process_table()` call inside `read_identities`. The rows come from the
  caller. Each row's Windows read is `read_windows_identity(pid, row["start"])`, and the Git Bash read
  is `read_msys_identities()` (`tools/process-monitor/owner.py#read_identities`).
- A row whose path is `""` asks `check_gui_image` nothing, and `seen` is None for every row when
  the Git Bash read answers `{}`. So a stubbed `("windows", "", "", (None, None, []))` keeps source
  `windows` through the join.
- `read_identities` sends a host that is not `nt` to `read_posix_identities`, so the staged half runs
  on Windows only, as the arm's live half does. Remote CI runs the census selftest on
  `windows-latest` (`.github/workflows/remote-ci.yml`).
- The arm checks `(moved, live)` and wants `({}, (True, False, True))` on Windows
  (`tools/process-monitor/selftest.py@9e8766ec:2036`). `test_a_cut_off_process_names_its_owner`
  already swaps `owner.read_msys_identities` and `owner.read_windows_identity` with `setattr` and
  restores them in a `finally` (`tools/process-monitor/selftest.py#test_a_cut_off_process_names_its_owner`).
- `read_posix_identities` sets `out[pid] = build_identity()` when the stat is None or its start
  differs (`tools/process-monitor/owner.py@7e5722c2:653`). It takes no second table.
- The two statements of the rule are `tools/process-monitor/owner.py@7e5722c2:24` to line 26 and
  `tools/process-monitor/leak_shapes.py@5b7d4fc7:39` to line 41. No other file under
  `tools/process-monitor/` or `help/` states it, by `grep -rn 'ended during the read'`.

### Item 1: the staged half

Before the live half, on Windows, the arm stubs three names of `owner` and restores them in a
`finally`:

| name | the stub answers |
|---|---|
| `read_process_table` | the second table: row a at start 6, row b at start 6, row c at start None |
| `read_windows_identity` | `("windows", "", "", (None, None, []))` for every row |
| `read_msys_identities` | `{}` |

It calls `read_identities` over three rows of the table's shape, `image` `staged.exe`, at pids
4000001, 4000002 and 4000003. A real process at one of these pids would change only its `gui` and
`listens` keys, which the arm does not read. The check's tuple gains a third element, `staged`:

| row | first start | second start | branch | `staged` reads |
|---|---|---|---|---|
| a | 5 | 6 | the moved start: dropped | `4000001 in idents`, False |
| b | None | 6 | the refused start: kept unread | `idents.get(4000002, {}).get("source")`, `unread` |
| c | None | None | the normal read | `idents.get(4000003, {}).get("source")`, `windows` |

The check wants `(False, "unread", "windows")` on Windows and `"SKIP"` elsewhere. No new function
and no nested function is minted.

Each row is seen red over a copy of `owner.py` with one clause cut, prototyped from a scratch copy
of the stubbed call on node a on 2026-11-27:

| copy | the text cut | `staged` reads | the row that reds |
|---|---|---|---|
| guard | `row["start"] is not None and ` | `(False, None, "windows")` | b, dropped |
| moved | ` or (row["start"] is not None and later[pid] != row["start"])` | `(True, "unread", "windows")` | a, kept unread |
| narrow | `if later[pid] != row["start"]:` becomes `if row["start"] is None:` | `(False, "unread", "unread")` | c, read unread |

The brief names the first two copies. Neither moves row c, so the third is added: a row never seen
red is not a check, by the charter's gate rule. The arm as it stands at `527e4274` printed `ok` over
the landed file and over each of the three copies, which is the review's defect, measured on node a.
The live half and the fixture half stay green over every copy, because neither reaches either
branch with a refused or moved start.

### Item 2: the two statements

`owner.py`'s paragraph becomes:

```text
AN ENDED ROW IS LEFT OUT OF THE WINDOWS READ. A row that ended during the Windows read has no identity
and no verdict: its pid is gone from the second table, or its known start moved. It is judged as an
unread row first, so it still holds what stands under it, and only then left out. A row whose start was
refused and reads now proves nothing and stays unread. The POSIX read keeps an ended row unread:
`read_posix_identities` has no second table read.
```

`leak_shapes.py`'s LIMITS sentence becomes:

```text
read again, twice a tick apart, before its verdict is judged, and one still unread reds. A member that
ended during the Windows read, which a later read lacked and the job no longer lists, is left out; the
POSIX read keeps such a member unread. A member the job still lists that no read judged answers
UNJUDGED, which reds.
```

The widest line is 103 characters, no wider than the widest line of the paragraphs they replace
(DERIVED, measured over the text above). The phrases `ended during the Windows read` and `POSIX read keeps` each sit on one
line, which is what AC3 greps.

### What the arm does not check

- The POSIX read, which no host of this suite runs.
- A second table read that raises. The tether arms stage that.
- That the stubbed Windows answer is what a real read returns for a refused start.

### Files touched (estimate)

- `tools/process-monitor/selftest.py`
- `tools/process-monitor/owner.py`
- `tools/process-monitor/leak_shapes.py`

Also this unit's acceptance ledger in this build's `build/` folder.

## 5. Acceptance criteria

Each probe runs from the repository root on node a. `broken` imports `owner` from a temporary copy
of `owner.py` with one cut, ahead of the kit, so `selftest`'s own import finds it cached, and runs
the arm alone:

```bash
broken() { python -B - "$1" <<'EOF'
import os, sys, tempfile
kit = os.path.abspath("tools/process-monitor")
old, new = {"none": ("", ""), "guard": ('row["start"] is not None and ', ""),
            "moved": (' or (row["start"] is not None and later[pid] != row["start"])', ""),
            "narrow": ('if later[pid] != row["start"]:', 'if row["start"] is None:')}[sys.argv[1]]
src = open(os.path.join(kit, "owner.py"), encoding="utf-8").read()
assert not old or src.count(old) == 1, "the cut %r stands %d times" % (old, src.count(old))
with tempfile.TemporaryDirectory() as copy:
    with open(os.path.join(copy, "owner.py"), "w", encoding="utf-8") as fh:
        fh.write(src.replace(old, new) if old else src)
    sys.path[:0] = [copy, kit]
    import owner, selftest as s
    print("owner from", "the copy" if os.path.dirname(owner.__file__) == copy else "the kit")
    s.init_owned_tempdir()
    s.test_an_ended_row_has_no_verdict()
    code = 1 if s.FAIL else 0
sys.exit(code)
EOF
}
```

- **AC1** — When `broken none` runs, it prints `owner from the copy` and
  `ok   test_an_ended_row_has_no_verdict`, and exits 0.
  Red when: the staged half wants row b absent, as the guard copy reads it, and the arm prints
  `FAIL test_an_ended_row_has_no_verdict` over the landed file.
- **AC2** — When `broken guard`, `broken moved` and `broken narrow` run, each prints
  `owner from the copy` and a `FAIL test_an_ended_row_has_no_verdict` line, and exits 1. The got
  tuple's third element is `(False, None, 'windows')`, `(True, 'unread', 'windows')` and
  `(False, 'unread', 'unread')` in turn.
  Red when: the arm is as it stands at `527e4274`, and each of the three prints `ok`, measured on
  node a on 2026-11-27.
  cost: each run starts the live half's sleeper, a few seconds.
- **AC3** — When
  `grep -n 'ended during the Windows read\|POSIX read keeps' tools/process-monitor/owner.py tools/process-monitor/leak_shapes.py`
  runs, it prints two lines for each file, each inside that file's module docstring, and
  `grep -c 'ended during the read' tools/process-monitor/owner.py tools/process-monitor/leak_shapes.py`
  prints 0 for each.
  Red when: either paragraph is left as it stands, and the first grep prints nothing for that file
  while the second prints 1, which is what both print at `527e4274`.

## 6. Gates

The census selftest is the main loop's to run at the close.

`process-monitor census selftest`

New arm: tools/process-monitor/selftest.py · covers AC1 AC2 · the staged half of `test_an_ended_row_has_no_verdict` over three copies of `owner.py`, each with one clause cut · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-11-27 · initial draft.

## 9. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "stub the second process table read so a moved start and a refused start are staged for read_identities"`
  ranked generic readers only, none in the process-monitor kit. No existing seam fits beyond the one
  this unit extends: `test_an_ended_row_has_no_verdict` and its check, with the `setattr` swap and
  `finally` restore of `test_a_cut_off_process_names_its_owner`. The task's other reuse names,
  `census.py`, `scope.py`, `reap.py`, the procmon hook, `scratch-guard.js`, the runner's teardown reap
  and the process ledger, hold no part of the identity read and are not edited.
- `python tools/memory-recall/query.py` returned this unit's brief and the review, and the class
  `observed-by-claim-no-arm-discharges` in other builds, and nothing that disagrees with the code
  read at `527e4274`.
- Recall terms used: `read_identities moved-start refused-start second-table ended-row unread read_posix_identities observed-by-claim-no-arm-discharges amendment-leaves-its-other-half-standing selftest`
