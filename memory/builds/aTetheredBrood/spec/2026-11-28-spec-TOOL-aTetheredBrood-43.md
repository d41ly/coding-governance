# TOOL-aTetheredBrood-43 — a resumed start that dies before its first row keeps its resume point, and the count refusal prints the figures its check compares

**Status:** CLOSED · rev-1 · 2026-11-28 · node a · Tier-1 · base a9dcf939 · streams tooling · order 18

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-28-build-TOOL-aTetheredBrood-43-1-acceptance-ledger.md](../build/2026-11-28-build-TOOL-aTetheredBrood-43-1-acceptance-ledger.md) | journal | — |
| [2026-11-28-build-TOOL-aTetheredBrood-43-change-1.md](../build/2026-11-28-build-TOOL-aTetheredBrood-43-change-1.md) | change | — |
| [2026-11-28-build-TOOL-aTetheredBrood-43-change-2.md](../build/2026-11-28-build-TOOL-aTetheredBrood-43-change-2.md) | change | — |
| [2026-11-29-build-TOOL-aTetheredBrood-43-override-1.md](../build/2026-11-29-build-TOOL-aTetheredBrood-43-override-1.md) | override | — |
| [2026-11-29-build-TOOL-aTetheredBrood-43-widen-16.md](../build/2026-11-29-build-TOOL-aTetheredBrood-43-widen-16.md) | widen | — |
| [2026-11-30-build-TOOL-aTetheredBrood-43-red-fix-11.md](../build/2026-11-30-build-TOOL-aTetheredBrood-43-red-fix-11.md) | red-fix | — |
| [2026-11-28-prompt-TOOL-aTetheredBrood-43-1-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aTetheredBrood-43-1-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aTetheredBrood-43-2-builder.md](../prompts/2026-11-28-prompt-TOOL-aTetheredBrood-43-2-builder.md) | log | — |
| [2026-11-28-prompt-TOOL-aTetheredBrood-43-brief.md](../prompts/2026-11-28-prompt-TOOL-aTetheredBrood-43-brief.md) | research | — |
| [2026-11-28-prompt-TOOL-aTetheredBrood-43-owner-override.md](../prompts/2026-11-28-prompt-TOOL-aTetheredBrood-43-owner-override.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

This unit closes the three items of `reviews/2026-11-28-review-TOOL-aTetheredBrood-41-42-diff-round1.md`.
Item 1 is a medium: no row reaches the `or after` half of `after = last or after` in
`owner.py#read_msys_identities`. Item 2 is a low: after a resume, the count refusal of
`owner.py#parse_msys_identities` prints a figure its check does not compare. Item 3 is a low:
unit 41's S3 claims an observation that no cut has shown.

## 2. Scope (IN)

- **S1** — Item 1. `test_a_dead_read_resumes_after_its_last_whole_row` in
  `tools/process-monitor/selftest.py` gains the row `pretrap`. In that row, start 1 dies in its third
  row, and start 2 is hung up before its trap line, so it prints nothing. The row wants three starts,
  and it wants start 3 to walk only entries that sort after the row start 1 died on. Observed by AC1
  and AC2.
- **S2** — Item 2. `owner.py#parse_msys_identities` binds the figure its end-line check compares to
  one local, `listed`. The refusal prints `listed` beside the rows it parsed. The arm gains the row
  `count`, which feeds the parser a kept row and a last start that lost one of its rows, and reads
  the refusal's text. Observed by AC1 and AC3.
- **S3** — Item 3. This unit's `broken` harness carries the cuts `uncounted`, on the `+ kept` term,
  and `emptied`, on `refused.text` in `owner.py#run_shell`. The arm reds over each. That makes this
  unit's AC4 and AC5 what now observes the two mechanisms that TOOL-aTetheredBrood-41's S3 names.
  Observed by AC4 and AC5.
- **S4** — Item 4, the left-shift. The class `refusal-message-prints-a-figure-its-check-does-not-compare`
  is recorded under `memory/gotchas/`, and the `count` row of S2 is named as its gate. Observed by
  AC6.

## 3. Non-goals (OUT)

- Any change to how a row is judged once read. `read_identities`, `derive_ownership` and the rule
  table are not edited.
- `MSYS_STARTS`' value, the body `MSYS_BODY` and `extract_msys_rows`.
- The Windows read, the runner and `leak_shapes.py`.
- `test_a_shell_read_survives_sighup`. None of this unit's cuts changes what a row of it reads.
  Every row of it that dies is hung up before its first print, so it keeps no row and its `after`
  stays None (`tools/process-monitor/selftest.py@ebcfe5ed:1868`). This was derived by reading the
  rows, not by a run.
- TOOL-aTetheredBrood-41's spec. It is CLOSED and frozen, so its S3 keeps the line `Observed by AC1`.
  This spec's S3 records what now observes those two mechanisms.
- A machine gate for the gotcha class across the tree. See §4, the gotcha.
- `help/process-cleanup.md`. The help page names a blind read by its `BLIND` line and quotes no reason's
  text (`grep -n 'rows and printed' help/process-cleanup.md` prints nothing).

### Edges

- **consumes-from** external — TOOL-aTetheredBrood-41's landed resume, its arm and its `broken`
  harness, which this unit extends. Unit 41's spec is CLOSED and frozen, so it can write no edge back.

## 4. Design

### Where the code was read

At `cfbfac2d`, the run branch's head. The blobs are `owner.py` `0a67d949` and `selftest.py`
`ebcfe5ed`, both under `tools/process-monitor/`.

- `MSYS_BODY` prints each row's first five fields, then reads its environ through the one
  `mapfile -d '' -t t <"$d/environ"` (`tools/process-monitor/owner.py@0a67d949:465`, the next line).
- `extract_msys_rows` completes a six-field tail whose pid is digits, and it returns the last row's
  pid, or None when the start printed no row (`tools/process-monitor/owner.py@0a67d949:593`).
- `read_msys_identities` sets `after = last or after` on a start that exits `HUP_EXIT`
  (`tools/process-monitor/owner.py@0a67d949:618`). The text stands once in the file.
- `parse_msys_identities` checks `len(rows) != int(end.group(1)) + kept`. Its refusal prints
  `end.group(1)` and `len(rows)` (`tools/process-monitor/owner.py@0a67d949:550`, and the next line).
  The text `int(end.group(1)) + kept` stands once in the file.
- `run_shell` sets `refused.text = (out or b"").decode("utf-8", "replace")`
  (`tools/process-monitor/owner.py@0a67d949:526`). That text stands once, though its decode also
  stands on the next line.
- The arm writes its `BASH_ENV` file from one template, with `<when>` replaced per row, and wants
  three rows: `none`, `once` and `every` (`tools/process-monitor/selftest.py@ebcfe5ed:1906`, and
  `tools/process-monitor/selftest.py@ebcfe5ed:1954`). `check` prints `ok   <name>` to stdout and
  `FAIL <name> (got …, wanted …)` to stderr (`tools/process-monitor/selftest.py#check`).
- No arm reads the refusal's text `the shell listed`. `grep -rn 'rows and printed' tools/ help/`
  prints only the raise.

Probed on node a on 2026-11-28 by a scratch copy of the arm's rows, each result PINNED to that run:

| copy of `owner.py` | the arm as landed | `pretrap` reads | `count` reads |
|---|---|---|---|
| as landed | ok | `(3, [], True, True)` | `the shell listed 2 rows and printed 2` |
| `fromtop` | ok | `(3, [], False, True)` | as landed |
| `uncounted` | FAIL: `once` reads `the shell listed 23 rows and printed 26` | — | — |
| `emptied` | FAIL: `once` and `every` | `(3, [], False, True)` | as landed |
| S2 applied | ok | `(3, [], True, True)` | `the shell listed 3 rows and printed 2` |
| S2, then `figure` | ok | `(3, [], True, True)` | `the shell listed 2 rows and printed 2` |
| S2, then `uncounted` | FAIL: `once` reads `the shell listed 22 rows and printed 25` | `(3, [], True, False)` | `answered` |
| S2, then `emptied` | FAIL: `once` and `every` | `(3, [], False, True)` | `the shell listed 3 rows and printed 2` |

The first two lines are the review's two defects, measured. Over the landed file, the arm passes the
`fromtop` copy, and the refusal prints two equal figures for a read it refuses.

### Item 1: the `pretrap` row

The template's first line gains a second placeholder, `@PRE@`, which runs at `BASH_ENV` time, before
the body's `trap '' HUP`:

```bash
case $BASH_EXECUTION_STRING in *'/proc/[0-9]'*) echo >>'@S@'; mapfile -t c <'@S@'; k=0; @PRE@
```

Each row becomes `(row, when, pre)`. The three landed rows take `pre` `:`. The new row is
`("pretrap", "(( ${#c[@]} == 1 ))", "(( ${#c[@]} == 2 )) && kill -HUP $$")`. Start 1 dies in its third
row, as in `once`. Start 2 is hung up before the trap, prints nothing and logs no walk line, so its
`last` is None. Start 3 is not hung up.

The arm reads `(n, by.get(2, []), on, present(first[:2] + third))`. In that tuple, `first` and `third`
are `by.get(1, [])` and `by.get(3, [])`, and `died` is `first[2]`, as in `once`. `on` is
`bool(third) and all(d > died[0] for d, _w in third)`. The row wants `(3, [], True, True)`. The
second element shows the staging held: start 2 died before its first row. Under `fromtop`, start 3
walks from the top, so `on` reads False.

**Where this departs from the brief.** The brief stages the death on the resumed start's first
environ read. That death cannot reach the branch: the body prints the row's first five fields
before that read, so `extract_msys_rows` completes the half row and `last` is its pid. Only a death
before a start's first print gives `last` None. A hangup before the trap is the one such death the
arm can already stage, and the sighup arm stages the same one. The brief's own red case, the line
cut to `after = last`, is what decides this, so it is derived and not held as a fork.

### Item 2: the figures the check compares

`parse_msys_identities` becomes:

```python
    listed = int(end.group(1)) + kept
    if len(rows) != listed:
        raise OwnerRefused("the shell listed %d rows and printed %d" % (listed, len(rows)))
```

With `kept` 0 the text is today's, since `end.group(1)` is a digit run with no sign. One local feeds
both the check and the message, so the two cannot count different things again.

After the `with` block, before its `check`, the arm calls
`owner.parse_msys_identities(rec % (11, 21) + rec % (12, 22) + "end 2\n", 1)`, where `rec` is
`"r\x1f%d\x1f%d\x1f1\x1f1\x1f0\x1f0\x1f\x1f\x1f\x1e"`. That input is one kept row, and a last start
whose end line counts two rows but which printed one. The row reads the refusal's `str`, or
`answered` when the call returns. It wants `the shell listed 3 rows and printed 2` (DERIVED from that
input: one kept and two counted, against two parsed). The pids are never looked up, so no real
process is read.

The check's want list gains `(3, [], True, True)` and `"the shell listed 3 rows and printed 2"`, in
that order, after `every`. The arm's docstring names unit 43 beside unit 41, for the two rows.

### Item 3: the two cuts

These cuts build nothing in the kit. They are the observation, carried by §5's `broken`:

| copy | the cut | the arm reds on |
|---|---|---|
| `uncounted` | `int(end.group(1)) + kept` becomes `int(end.group(1))` | `once`, which reads a string beginning `the shell listed`, and `pretrap` and `count` |
| `emptied` | `refused.text = (out or b"").decode("utf-8", "replace")` becomes `refused.text = ""` | `once`, whose third element reads False, and `every` and `pretrap` |

`emptied` keeps the attribute and empties it, so the arm reds through its own `check`. A deleted
line would raise `AttributeError` out of the arm instead.

### Item 4: the gotcha

No class under `memory/gotchas/` states this one. The nearest are `docstring-misnames-a-returned-value`,
a text naming a value the code does not return, and `arm-literal-strands-on-message-edit`, an arm
stranded by a message edit. Neither covers a message whose figure is not the operand its condition
compares. The builder writes
`memory/gotchas/refusal-message-prints-a-figure-its-check-does-not-compare.md`, with `kind: class` and
`universal: false`. Its description is:

```text
a refusal prints a figure beside one its check never compares, so once the check gains a term the two figures count different things and the line points its reader the wrong way
```

It has four sections. **Symptom** gives the shape. **Where it bit** gives the review's item 2, id 1:
`tools/process-monitor/owner.py`, "listed 5 rows and printed 7" for a read that is one row short.
**The fix** says to bind the compared figure to one local that both the condition and the message
read, and to stage a refusal whose figures differ. **Its gate** names the `count` row of
`test_a_dead_read_resumes_after_its_last_whole_row` as the gate of this instance. It also states
that no gate reads the class elsewhere, because joining a raise's format arguments to its condition's
operands needs a parse of every raise, and nothing in the tree builds one. It links the two
nearest classes under **Related**.

`memory/gotchas/INDEX.md` is re-rendered by `gotchas.py --write`. The process-monitor dossier,
`memory/map/features/process-monitor.md`, claims the record's file name under `gotcha-classes`, as
it does for `vacuous-any-over-an-empty-input.md`. The map is then re-rendered by `gen_map.py --write`.

### What the arm does not check

- A real death before a resumed start's first row. The staged hangup stands for it, as in unit 41.
- A death in a row's file reads, before its first print, which also leaves `last` None. Nothing
  stages it.
- Any other refusal's figures. The class's gate is this one row.

### Inventory

| identifier | kind | where |
|---|---|---|
| `listed` | local of `parse_msys_identities` | `owner.py` |
| `pretrap` | row label of the arm | `selftest.py` |
| `count` | row label of the arm | `selftest.py` |
| `refusal-message-prints-a-figure-its-check-does-not-compare` | gotcha class | `memory/gotchas/` |

No function and no arm is minted, so `memory/map/generated/symbols.json` does not move.

### Files touched (estimate)

- `tools/process-monitor/owner.py`
- `tools/process-monitor/selftest.py`
- `memory/gotchas/refusal-message-prints-a-figure-its-check-does-not-compare.md`
- `memory/gotchas/INDEX.md`, re-rendered
- `memory/map/features/process-monitor.md`, and the map files `gen_map.py --write` re-renders

Also this unit's acceptance ledger in this build's `build/` folder.

## 5. Acceptance criteria

Each probe runs from the repository root on node a. `broken` extends unit 41's harness. It imports
`owner` from a temporary copy of `owner.py` with one cut, ahead of the kit, so `selftest`'s own
import finds it cached, and it runs the one arm:

```bash
broken() { python -B - "$1" <<'EOF'
import os, sys, tempfile
kit = os.path.abspath("tools/process-monitor")
old, new = {"none": ("", ""),
            "fromtop": ("after = last or after", "after = last"),
            "figure": ("% (listed, len(rows))", "% (int(end.group(1)), len(rows))"),
            "uncounted": ("int(end.group(1)) + kept", "int(end.group(1))"),
            "emptied": ('refused.text = (out or b"").decode("utf-8", "replace")', 'refused.text = ""')}[sys.argv[1]]
src = open(os.path.join(kit, "owner.py"), encoding="utf-8").read()
assert not old or src.count(old) == 1, "the cut %r stands %d times" % (old, src.count(old))
with tempfile.TemporaryDirectory() as copy:
    with open(os.path.join(copy, "owner.py"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(src.replace(old, new) if old else src)
    sys.path[:0] = [copy, kit]
    import owner, selftest as s
    print("owner from", "the copy" if os.path.dirname(owner.__file__) == copy else "the kit")
    s.init_owned_tempdir()
    s.test_a_dead_read_resumes_after_its_last_whole_row()
    code = 1 if s.FAIL else 0
sys.exit(code)
EOF
}
```

- **AC1** — When `broken none` runs, it prints `owner from the copy` and
  `ok   test_a_dead_read_resumes_after_its_last_whole_row`, and it exits 0.
  Red when: the landed refusal still prints the end line's count, so the `count` row reads
  `the shell listed 2 rows and printed 2`, or the `pretrap` row's staging misses, so its second
  element is not `[]`.
  cost: about 7 s on node a (PINNED, node a, 2026-11-28, over the prototype), for the arm's twelve
  starts (DERIVED: 1, 2, 6 and 3 starts for its four shell rows). The two new rows add about 1 s
  (PINNED, the same run).
- **AC2** — When `broken fromtop` runs, it prints `owner from the copy` and
  `FAIL test_a_dead_read_resumes_after_its_last_whole_row`, and it exits 1. The got `pretrap` row
  reads `(3, [], False, True)`, and every other got row equals its want.
  Red when: no row stages a start that dies before its first row, and the arm prints `ok` over this
  copy, as it does at `0a67d949` (PINNED, node a, 2026-11-28).
- **AC3** — When `broken figure` runs, it prints `FAIL test_a_dead_read_resumes_after_its_last_whole_row`,
  and it exits 1. The got `count` row reads `the shell listed 2 rows and printed 2`, and every other
  got row equals its want.
  Red when: the refusal prints a figure other than `listed`, or the `count` row reads only that the
  parse refused, which this copy also does.
  figure: the counts 3 and 2 are DERIVED from the row's input, one kept row and an end line of two
  against two parsed records.
- **AC4** — When `broken uncounted` runs, it prints `FAIL test_a_dead_read_resumes_after_its_last_whole_row`,
  and it exits 1. The got `once` row's second element is a string beginning `the shell listed`, and
  the got `count` row reads `answered`.
  Red when: the `once` row wants only that the read answers or refuses, so a check that counts only
  the last start's rows passes it.
- **AC5** — When `broken emptied` runs, it prints `FAIL test_a_dead_read_resumes_after_its_last_whole_row`,
  and it exits 1. The third element of the got `once` row and of the got `every` row each read False.
  Red when: the `once` and `every` rows want only an answer and a start count, which a resume that
  keeps no row and walks from the top still gives.
- **AC6** — When
  `python tools/memory-tree/gotchas.py --for-paths tools/process-monitor/owner.py` runs, its output
  names `refusal-message-prints-a-figure-its-check-does-not-compare`. When
  `grep -c 'refusal-message-prints-a-figure-its-check-does-not-compare' memory/gotchas/INDEX.md` runs,
  it prints 1. When `grep -rl 'test_a_dead_read_resumes_after_its_last_whole_row' memory/gotchas`
  runs, it prints the new record's path.
  Red when: the record is absent or not rendered into the index, its body names no backticked
  `tools/process-monitor/owner.py` and so anchors nothing there, or it does not name its gate.

## 6. Gates

The census selftest is the main loop's to run at the close. The recall floor legs and the map leg
are owed because the new gotcha and the re-rendered map files trip their guards.

`process-monitor census selftest` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

New arm: tools/process-monitor/selftest.py · covers AC1 AC2 AC3 AC4 AC5 · the `pretrap` and `count` rows of `test_a_dead_read_resumes_after_its_last_whole_row` over the `fromtop`, `figure`, `uncounted` and `emptied` copies of `owner.py` · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-11-28 · initial draft.

## 9. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "a refusal message that prints the figures its count check compares, and a resumed read whose start died before its first row"`
  ranked generic names only (`rows`, `read_text`, `check`, `Refusal`), none in the process-monitor
  kit. No existing seam fits beyond the one this unit extends: `test_a_dead_read_resumes_after_its_last_whole_row`,
  its `BASH_ENV` template and its `check`, and unit 41's `broken` harness. The task's other reuse
  names are `census.py`, `scope.py`, `reap.py`, the procmon hook, `scratch-guard.js`, the runner's
  teardown reap and the process ledger. None of them holds any part of the identity read, and none is
  edited.
- `python tools/memory-recall/query.py "an error message prints a figure other than the one its check compares"`
  with the terms below returned the review and this unit's own brief and hand-off. It returned no
  gotcha class that states this one, and nothing that disagrees with the code read at `cfbfac2d`.
  The nearest record, `TOOL-dCarriedReceipt-3`, is a refusal message that omits a cause, not one
  whose figure differs from its check's. A read of the nearest class records found none that
  states it either. Those were the two §4 names, and `an-attested-count-must-count-what-the-grader-counts`,
  `fail-count-reads-a-pattern-the-row-never-prints` and `two-answers-to-one-question`.
- Recall terms used: `refusal message figure count check compares blind line kept rows parse_msys_identities end-line mismatch misleading`
