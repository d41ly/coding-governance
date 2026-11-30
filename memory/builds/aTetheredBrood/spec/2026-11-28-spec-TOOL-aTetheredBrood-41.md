# TOOL-aTetheredBrood-41 — a Git Bash read that dies part-way resumes after its last whole record, and the row it died on reads unread

**Status:** CLOSED · rev-2 · 2026-11-28 · node a · Tier-2 · base a9dcf939 · streams tooling · order 17 · ratified 2026-11-28

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-28-build-TOOL-aTetheredBrood-41-1-acceptance-ledger.md](../build/2026-11-28-build-TOOL-aTetheredBrood-41-1-acceptance-ledger.md) | journal | — |
| [2026-11-28-build-TOOL-aTetheredBrood-41-widen-14.md](../build/2026-11-28-build-TOOL-aTetheredBrood-41-widen-14.md) | widen | — |
| [2026-11-28-prompt-TOOL-aTetheredBrood-41-1-spec-writer.md](../prompts/2026-11-28-prompt-TOOL-aTetheredBrood-41-1-spec-writer.md) | log | — |
| [2026-11-28-prompt-TOOL-aTetheredBrood-41-2-builder.md](../prompts/2026-11-28-prompt-TOOL-aTetheredBrood-41-2-builder.md) | log | — |
| [2026-11-28-prompt-TOOL-aTetheredBrood-41-brief.md](../prompts/2026-11-28-prompt-TOOL-aTetheredBrood-41-brief.md) | research | — |
| [2026-11-28-review-TOOL-aTetheredBrood-41-42-diff-round1.md](../reviews/2026-11-28-review-TOOL-aTetheredBrood-41-42-diff-round1.md) | diff-review | TOOL-aTetheredBrood-42 |

<!-- /gen:spec-records -->

## 1. Goal

Inside every full bar on node a, the shell of `owner.py#read_msys_identities` exits 256 part-way
through its walk of `/proc`, and the one start it already retries loses too, so every leak shape
reads blind. This unit builds candidate F4 of `build/2026-11-28-build-TOOL-aTetheredBrood-40-1-research.md`:
a read that dies keeps every whole row it printed and resumes after the last one, so a death costs
the one row it died on, which reads unread and UNSURE, never judged.

## 2. Scope (IN)

- **S1** — `MSYS_BODY` prints each row's first five fields before it reads that row's environ, and
  the rest of the row after it. With no death the shell's output is byte-identical to today's. The
  body skips every `/proc` entry that does not sort after `/proc/$1`, and the first start passes no
  `$1`. Observed by AC1, AC3 and AC4.
- **S2** — `owner.py#read_msys_identities` resumes a start that exits `HUP_EXIT`. It keeps that
  start's whole rows, completes the row it died on as a row with no environment, and starts again
  after the last of them. It takes at most `MSYS_STARTS` starts. A read that exits 256 on every one
  is blind, and its line names the count. Any other exit is blind at once, as today. Observed by
  AC1, AC2 and AC5.
- **S3** — `owner.py#run_shell` keeps a refused shell's decoded stdout on the refusal as `text`.
  `owner.py#parse_msys_identities` takes the count of rows kept from dead starts and checks the end
  line against the rows the last start printed. Observed by AC1.
- **S4** — The row the dead start was on carries its own msys pid, winpid, ppid, sid and mask, a
  count of 0 and no names. It is the shape a process that gives no environment already reads, and
  `owner.py#read_identities` reads such a Git Bash image unread. Observed by AC4.
- **S5** — `tools/process-monitor/selftest.py` gains the arm
  `test_a_dead_read_resumes_after_its_last_whole_row` with three staged rows, and the arm
  `test_a_shell_read_survives_sighup` re-wants its row for a hangup before the trap on every start.
  Observed by AC1, AC2, AC3, AC4 and AC5.
- **S6** — The comment above `MSYS_BODY` and the docstring of `read_msys_identities` say what a
  dead start now reads as. Observed by AC6.

## 3. Non-goals (OUT)

- Any change to how a row is judged once read. `derive_ownership`, `read_identities` and the rule
  table are not edited.
- The Windows read, `read_windows_identity`.
- The runner, and candidate F5's leg groups a stopped bar leaves running.
- Candidate F1's subshell per environ read, and F2's detached start. Neither was decided by a run.
- A re-read of the row a start died on. The brief leaves it unread, and a row that kills its reader
  every time would otherwise spend every start.
- `leak_shapes.py`, including the `FileExistsError` of its serial re-run. That is unit 42.
- A trace of a resume that answered. See §5 observability.
- `help/process-cleanup.md`. See §5 user docs.
- Any other unit's spec.

### Edges

- **consumes-from** external — unit 21's landed code, whose spec is CLOSED and frozen, so it can
  write no edge back: its one more start on exit 256, which S2 here replaces, and its reading of a
  count-0 row as unread and UNSURE by rule 8a, which is what the row a start died on reads as.
  Without that reading, the died-on row would be judged on nothing.

## 4. Design

### Where the code was read

At `b9c4169b`, the run branch's head. The blobs are `owner.py` `a547d1e1` and `selftest.py`
`2f188d03`, both under `tools/process-monitor/`.

- `MSYS_BODY` starts `trap '' HUP`, then sets `LC_ALL=C; n=0` and walks `for d in /proc/[0-9]*`.
  Each row prints one record, `r` and nine fields joined by `\037` and ended by `\036`, after the
  environ is read (`tools/process-monitor/owner.py@a547d1e1:469`). The last line is `end <n>`.
- `run_shell` raises `OwnerRefused` with `exit` set on a nonzero exit, and drops the stdout
  (`tools/process-monitor/owner.py@a547d1e1:518`).
- `read_msys_identities` starts the shell once more when the refusal's `exit` is `HUP_EXIT`, and
  any other refusal raises (`tools/process-monitor/owner.py@a547d1e1:589`). `HUP_EXIT` is `1 << 8`.
- `parse_msys_identities` raises when the row count differs from the end line's
  (`tools/process-monitor/owner.py@a547d1e1:543`). It skips a row whose winpid or count is not
  digits, and it computes `sid_alive` over every row's msys pid.
- `read_identities` sets a Git Bash image whose shell row is absent, or whose count is 0, to
  source `unread` (`tools/process-monitor/owner.py@a547d1e1:723`). A native image keeps its Windows
  read.
- Rule 8 hands a row its child's verdict when the row is unread, its `msys_pid` is None, and a
  native child has an msys pid (`tools/process-monitor/owner.py@a547d1e1:920`). Otherwise an unread
  row is UNSURE by rule 8a, the next line.
- `test_a_shell_read_survives_sighup` stages through a `BASH_ENV` file whose `case` acts only when
  `$BASH_EXECUTION_STRING` holds `/proc/[0-9]`, counts starts in a file, and wants
  `("exit 256", 2)` for a hangup before the trap on every start
  (`tools/process-monitor/selftest.py@2f188d03:1885`).
- The census selftest's ceiling is 180 s and the leak shapes leg's is 600 s (`tools/gate-legs.json`).

Probed on node a on 2026-11-28, each PINNED to that run:

- Git's `bin/bash.exe` passes an argument after the `-c` string through as `$1`.
- Under `LC_ALL=C`, the glob lists `/proc/2753492` before `/proc/612956`, and
  `[[ $d > /proc/5 ]]` holds for the `/proc/6…` entries alone. The glob and the test agree.
- A shell that prints `r\037whole\036`, then `r\037half`, then clears the HUP trap and signals
  itself exits 256, and the parent reads both prints whole.
- Two live reads listed 53 rows in 6.44 s and 2.15 s.

### The body

The record's bytes do not change. The one `printf` is split around the environ read, and a skip
line opens the loop:

```bash
for d in /proc/[0-9]*; do
  [[ $d > /proc/$1 ]] || continue
  w= p= s= g= a= b= x= e1= e2= e3=; t=()
  read -r w <"$d/winpid"; read -r p <"$d/ppid"; read -r s <"$d/sid"
  while read -r a b; do [[ $a == SigIgn: ]] && g=$b; done <"$d/status"
  printf 'r\037%s\037%s\037%s\037%s\037%s' "${d#/proc/}" "$w" "$p" "$s" "$g"
  mapfile -d '' -t t <"$d/environ"
  # the `<defunct>` line and the three-name `case` stand as today
  n=$((n+1))
  printf '\037%s\037%s\037%s\037%s\036' "${#t[@]}" "$e1" "$e2" "$e3"
done 2>/dev/null
```

The skip line is written exactly as above, once in the file, because AC2 and AC3 cut it. With no
`$1` the test reads `/proc/`, which every entry sorts after. `LC_ALL=C` is set before the glob, so
the glob's order and the test's are both byte order. `n` counts only the rows this start walked.

### The resume

`owner.py` gains one constant and one function, and two existing functions take a small change:

```python
# The most starts one Git Bash read takes, each one after the last row the start before it printed.
MSYS_STARTS = 6


def extract_msys_rows(text):
    """A dead start's whole rows, the row it died on completed as one with no environment, and the
    msys pid of the last of them, or None when it printed no row."""
    body, _sep, tail = text.rpartition("\x1e")
    rows = [r + "\x1e" for r in body.split("\x1e") if r.startswith("r\x1f") and r.count("\x1f") == 9]
    half = tail.split("\x1f")
    if half[0] == "r" and len(half) == 6 and half[1].isdigit():
        rows.append(tail + "\x1f0\x1f\x1f\x1f\x1e")  # read, with no environment: unread by its count
    return rows, (rows[-1].split("\x1f")[1] if rows else None)
```

`read_msys_identities` loops over `range(MSYS_STARTS)`. Each start's argv is
`[bash, "-c", MSYS_BODY]`, followed by `"owner"` and the resume pid once one is known. A start that
answers returns `parse_msys_identities("".join(kept) + text, len(kept))`. A refusal whose `exit` is
not `HUP_EXIT` raises at once, through the line
`if getattr(exc, "exit", None) != HUP_EXIT:`, which stands once in the file because AC2 cuts it. A
refusal whose `exit` is `HUP_EXIT` adds `extract_msys_rows(exc.text)`'s rows to `kept` and moves the
resume pid to its last, keeping the old one when it printed none. After the last start the function
raises `OwnerRefused("%s: exit 256 on each of %d starts" % (bash, MSYS_STARTS))`.

`run_shell` sets `refused.text` to the decoded stdout beside `refused.exit`.
`parse_msys_identities(text, kept=0)` raises when the rows it parsed differ from the end line's count
plus `kept`. Its message is unchanged. Its other lines stand as today, so `sid_alive` is taken over
every start's rows, the died-on one included, and the descriptor records are those of the start that
answered. That start's `find` walks every `/proc/<pid>/fd`.

A death between one row's last print and the next row's first leaves an empty tail, so the resume
starts after the whole row and loses nothing. A death in the `find`, or after the loop, leaves every
row whole, so the resume walks no old row and runs the `find` again. A death before the trap prints
nothing, so the resume pid stays where it was, which is today's retry from the top.

### Why the died-on row is completed and not dropped

A dropped row reads `seen is None` in `read_identities`. A Git Bash image then has `msys_pid` None,
and rule 8 takes such a row for a stub and hands it its native child's verdict, which can be
LEFTOVER. The completed row carries its msys pid, so it reads unread, `msys_pid` set, and UNSURE by
rule 8a. That is the reading unit 21 gave a process that answers no environment, and an UNSURE row
protects what stands under it in `set_protected`. The row is given only the fields the dead start
read: the five printed before its environ, a count of 0 and no names.

### The arm

`test_a_dead_read_resumes_after_its_last_whole_row` skips off Windows or without a Git Bash, as
`test_a_shell_read_survives_sighup` does. It sets `BASH_ENV` to a scratch file, keeps
`owner._SHELL`, and restores both in a `finally`. For each row it empties a starts file and a walk
file, then writes this, with `<when>` per row:

```bash
case $BASH_EXECUTION_STRING in *'/proc/[0-9]'*) echo >>'<starts>'; mapfile -t c <'<starts>'; k=0
  mapfile() { printf '%s %s %s\n' "${#c[@]}" "$d" "$w" >>'<walk>'
    if (( ++k == 3 )) && <when>; then trap - HUP; kill -HUP $$; while :; do :; done; fi
    builtin mapfile "$@"; } ;; esac
```

The function shadows the builtin for the body's one `mapfile` of an environ. It logs each row it is
called on with its start's number, and on its third call it clears the trap and signals its own
shell. The loop holds the shell until the signal ends it, so no print of the row runs after it. A
signal that never lands runs to `SHELL_BOUND_S` and reads blind by its bound, which reds the row.

The arm calls `owner.read_msys_identities()`, keeping a refusal's text after its last `": "`. From
the walk file, `by[k]` is the list of `(d, w)` start k walked. A row is present when its winpid is a
key of the answer. A row whose winpid did not read is not asked about.

| row | `<when>` | the arm reads | it wants |
|---|---|---|---|
| `none` | `false` | starts, a non-empty answer, every row of `by[1]` present | `(1, True, True)` |
| `once` | `(( ${#c[@]} == 1 ))` | starts; the died-on row `by[1][2]`'s `count`, `session`, `owner_pid`, `launchers` and `msys_pid`; every row of `by[2]` sorting after it; every row of `by[1][:2]` and `by[2]` present | `(2, (0, None, None, [], <its msys pid>), True, True)` |
| `every` | `:` | the refusal's text, starts, and every start walking three rows, each after the row the start before it died on | `("exit 256 on each of <MSYS_STARTS> starts", <MSYS_STARTS>, True)` |

The `every` row needs more than three times `MSYS_STARTS` rows in `/proc`, 18 at the ruled
value, and the node listed 53. A host with fewer completes the read, and the row reds there.

`test_a_shell_read_survives_sighup`'s sixth want moves from `("exit 256", 2)` to
`("exit 256 on each of %d starts" % owner.MSYS_STARTS, owner.MSYS_STARTS)`. Its other seven wants
stand: a hangup on the first start alone still reads `(True, 2)`.

### Each row's red

Each copy is the landed `owner.py` with one cut, run under AC1's harness:

| copy | the cut | `none` | `once` | `every` | the sighup arm |
|---|---|---|---|---|---|
| `noresume` | `if getattr(exc, "exit", None) != HUP_EXIT:` becomes `if True:` | ok | red: `exit 256`, one start | red: `exit 256`, one start | red: rows six and seven |
| `restart` | the skip line removed | ok | red: start 2 walks from the top | red: every start walks the same rows | ok |
| `inverted` | `>` in the skip line becomes `<` | red: an empty answer | red | red | red |
| `dropped` | `len(half) == 6` becomes `len(half) == 0` | ok | red: the died-on row is walked again and reads its environment | red: each start walks the row the one before it died on | ok |
| `unbounded` | `MSYS_STARTS = <n>` becomes `MSYS_STARTS = 1000` | ok | ok | red: the read answers | not run: its sixth row would take 1000 starts |

`noresume` and `restart` are the two copies without the resume. The first never starts again, as
the brief's phrase reads. The second starts again and walks from the top, which is today's retry with
the rows kept.

### Where this departs from the brief

The brief wants each of item 2's rows red over a copy without the resume. The `none` row cannot be:
with no death, no copy that only removes the resume changes what the read does. It is seen red over
`inverted` instead, a break of the new skip line that a whole read does reach. This is derived, not
chosen, and is not held as a fork.

The brief's second acceptance, that no verdict moves from UNSURE to one that ends a process, is
observed at the reader by AC4. The verdict follows from `read_identities` and rule 8a, which this
unit does not edit, and which `test_an_unanswering_shell_reads_unsure` already observes for a count-0
Git Bash row. AC4's `dropped` red is the break that would hand the row to rule 8.

### What the arms do not check

- That a real death inside a bar resumes. The death does not reproduce on demand (research record,
  "Not settled"), so the staged signal stands for it.
- A death in a row's file reads, before its first print. Such a row is walked again by the resume,
  and nothing stages it.
- A death inside the `find`.
- The verdict of a died-on row, which no code of this unit decides.
- The POSIX read, which has no shell.

### Inventory

| identifier | kind | where |
|---|---|---|
| `MSYS_STARTS` | constant | `owner.py` |
| `extract_msys_rows` | function, verb `extract` | `owner.py` |
| `text` | attribute set on an `OwnerRefused` | `owner.py#run_shell` |
| `kept` | parameter of `parse_msys_identities` | `owner.py` |
| `test_a_dead_read_resumes_after_its_last_whole_row` | arm, verb `test` | `selftest.py` |

### Alternatives rejected

- **The row it died on dropped from the answer**: rule 8 can then hand it a child's LEFTOVER, as
  above.
- **The row it died on read again by the next start**: a row that kills its reader each time would
  spend every start on itself.
- **A separate marker record before each environ read**: it repeats five fields the row already
  prints, and changes the bytes a whole read gives.
- **The resume list passed as pids**: the next start would miss a process born between starts, and
  the argv would grow with the table.
- **A resume while each start makes progress, under one deadline**: it adds a second bound to answer
  for, and a death before the trap makes no progress at all.

### Files touched (estimate)

- `tools/process-monitor/owner.py`
- `tools/process-monitor/selftest.py`
- `memory/map/generated/symbols.json`, regenerated by `gen_map.py --write` for the new function and
  arm

Also this unit's acceptance ledger in this build's `build/` folder.

## 5. Production-readiness checklist

- security — no new input, write path or surface; the resume pid is the digits of a `/proc` entry
  the shell printed, checked by `isdigit`, passed as one argv element and compared as a string; the
  shell keeps only the three names; no row is made easier to end, since the died-on row reads unread
- perf / scale — with no death, one start and one string test per row; each death adds one shell
  start, and walks a row twice only when it died in that row's file reads; the worst case is
  `MSYS_STARTS` starts of `SHELL_BOUND_S`, 120 s at the ruled value of F1 (DERIVED, 6 times 20 s)
  against today's 40 s (DERIVED, 2 times 20 s); a read took 2.15 s to 6.44 s
  (PINNED, node a, 2026-11-28)
- error / empty / loading states — every start exiting 256 is blind and names the count; any other
  exit, a timeout, a missing end line or a count mismatch is blind as today
- observability — a resume that answered leaves no line; its died-on rows are counted in the
  render's `unread` figure beside every other unread row
- risks — a resumed read is no longer blind, so the closing step that keeps every LEFTOVER back
  while a source is blind no longer applies to it; that is the point, and it holds only because the
  died-on row reads unread, which AC4 observes; the read decides what is ended, so the diff goes to
  an adversarial review before the bar; the `once` row can false-red if its third row ends between
  its winpid read and the test's check, which no run has seen
- testing — three staged rows and five cut copies, each row red over at least one; the sighup arm's
  moved want reds over `noresume`
- migration — none; no stored data or conf key moves
- user docs — N/A: `help/process-cleanup.md` names a blind read by its `BLIND` line and the reasons
  that follow, and quotes no reason's text

## 6. Acceptance criteria

Each probe runs from the repository root on node a. `broken` imports `owner` from a temporary copy
of `owner.py` with one cut, ahead of the kit, so `selftest`'s own import finds it cached, and runs
the two arms alone, the sighup arm skipped under `unbounded`:

```bash
broken() { python -B - "$1" <<'EOF'
import os, re, sys, tempfile
kit = os.path.abspath("tools/process-monitor")
cut = {"none": None,
       "noresume": ('if getattr(exc, "exit", None) != HUP_EXIT:', "if True:"),
       "restart": ("  [[ $d > /proc/$1 ]] || continue\n", ""),
       "inverted": ("[[ $d > /proc/$1 ]]", "[[ $d < /proc/$1 ]]"),
       "dropped": ("len(half) == 6", "len(half) == 0"),
       "unbounded": (re.compile(r"^MSYS_STARTS = [0-9]+$", re.M), "MSYS_STARTS = 1000")}[sys.argv[1]]
src = open(os.path.join(kit, "owner.py"), encoding="utf-8").read()
if cut and isinstance(cut[0], str):
    assert src.count(cut[0]) == 1, "the cut %r stands %d times" % (cut[0], src.count(cut[0]))
    src = src.replace(*cut)
elif cut:
    src, hits = cut[0].subn(cut[1], src)
    assert hits == 1, "MSYS_STARTS stands %d times" % hits
with tempfile.TemporaryDirectory() as copy:
    with open(os.path.join(copy, "owner.py"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(src)
    sys.path[:0] = [copy, kit]
    import owner, selftest as s
    print("owner from", "the copy" if os.path.dirname(owner.__file__) == copy else "the kit")
    s.init_owned_tempdir()
    s.test_a_dead_read_resumes_after_its_last_whole_row()
    if sys.argv[1] != "unbounded":
        s.test_a_shell_read_survives_sighup()
    code = 1 if s.FAIL else 0
sys.exit(code)
EOF
}
```

- **AC1** — When `broken none` runs, it prints `owner from the copy`,
  `ok   test_a_dead_read_resumes_after_its_last_whole_row` and
  `ok   test_a_shell_read_survives_sighup`, and exits 0.
  Red when: the resume keeps no row of a dead start, or the end-line check counts only the last
  start's rows, and the `once` row reads a refusal or the count message.
  cost: about ten shell starts and three walks of `/proc`, some 20 s on node a.
- **AC2** — When `broken noresume` and `broken restart` run, each prints `owner from the copy` and
  `FAIL test_a_dead_read_resumes_after_its_last_whole_row`, and exits 1. Under `noresume` the got
  rows `once` and `every` each read `exit 256` with one start, and
  `FAIL test_a_shell_read_survives_sighup` is printed too. Under `restart` the third element of
  `once` and of `every` reads False.
  Red when: the arm wants only that the read answers, which `restart` gives, or only the died-on row's
  absence, which neither copy moves.
- **AC3** — When `broken inverted` runs, it prints
  `FAIL test_a_dead_read_resumes_after_its_last_whole_row`, the got `none` row reads
  `(1, False, True)`, and it exits 1.
  Red when: the `none` row compares the answer with the walk file alone, which an empty walk matches.
- **AC4** — When `broken dropped` runs, it prints
  `FAIL test_a_dead_read_resumes_after_its_last_whole_row`, the got `once` row's second element is not
  `(0, None, None, [], <its msys pid>)` and its third is False, and it exits 1. Over `broken none` the
  same element reads `(0, None, None, [], <its msys pid>)`, so the died-on row has its own msys pid and
  no name it did not read.
  Red when: `extract_msys_rows` keeps no half row, and the died-on row is walked again by the next
  start.
- **AC5** — When `broken unbounded` runs, it prints
  `FAIL test_a_dead_read_resumes_after_its_last_whole_row`, the got `every` row's first element is not
  a string, and it exits 1.
  Red when: the loop is not bounded by `MSYS_STARTS`, or the bound's message is not what the row wants.
  cost: one start per three rows of `/proc`, some 18 starts on node a.
- **AC6** — When
  `grep -n 'MSYS_STARTS\|resum' tools/process-monitor/owner.py` runs, it prints the constant, a line of
  the comment above `MSYS_BODY` and a line of `read_msys_identities`'s docstring, and
  `grep -c 'the read starts once more' tools/process-monitor/owner.py` prints 0.
  Red when: the comment above `MSYS_BODY` still says a hangup before the trap line starts the read
  once more, which it says at `b9c4169b`.

## 7. Gates

The kit's suites are held, so the main loop runs them directly at the close. The diff goes to an
adversarial review first, because the read decides what is ended.

`process-monitor census selftest` · `leak shapes (every leftover ends within its bound)` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

New arm: tools/process-monitor/selftest.py · covers AC1 AC2 AC3 AC4 AC5 · `test_a_dead_read_resumes_after_its_last_whole_row` over the five cut copies of `owner.py` in §4 · none
New arm: tools/process-monitor/selftest.py · covers AC1 AC2 · the moved sixth want of `test_a_shell_read_survives_sighup` over the `noresume` copy · none

## 8. Open questions

- **F1 — How many starts does one Git Bash read take before it is blind?**
  - 4: worst case 80 s (DERIVED, 4 times 20 s). If deaths fall per row, and a whole walk died in 6 of
    10 starts under the bar (PINNED, run m1 of the research record), a walk meets four or more deaths
    about 1.5% of the time (DERIVED, Poisson with mean 0.92, an UNVERIFIED model).
  - 6: worst case 120 s (DERIVED, 6 times 20 s). The same model gives about 0.05% (DERIVED, the
    same Poisson model, UNVERIFIED).
  - 8: worst case 160 s (DERIVED, 8 times 20 s), close to the census selftest's 180 s ceiling if a
    staged arm ever met it.
  Recommendation: 6. The value appears only in `MSYS_STARTS`; every want derives from it.
  RESOLVED (agent, 2026-11-28, delegated): 6 starts, under C9 of the build's prompt, which takes
  the safer reversible choice with no owner turn; it is one constant.
  options: 6 > 4 > 8 · pick: 6 · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-11-28 · initial draft.
- rev-2 · 2026-11-28 · §8 · §4 · §5 · F1 resolved to 6 starts by the coordinator under C9, each
  worst-case and rate figure labelled DERIVED; the header takes order 17, since unit 42 took 16.

## 10. Reuse audit

- `python tools/codebase-map/reuse_lookup.py "resume a shell read that died part-way after its last whole record, keeping the records it printed"`
  ranked generic readers only (`read_text`, `read`, `read_records`), none in the process-monitor kit
  and none that resumes a process's output. No existing seam fits beyond the one this unit extends:
  `owner.py#read_msys_identities`, its `run_shell` and `HUP_EXIT`, and the `BASH_ENV` staging of
  `test_a_shell_read_survives_sighup`. The task's other reuse names, `census.py`, `scope.py`,
  `reap.py`, the procmon hook, `scratch-guard.js`'s `checkPollWait` and `scanCommandHeads`, the
  runner's teardown reap and the unattended process ledger, hold no part of the identity read and are
  not edited.
- `python tools/memory-recall/query.py` with the terms below printed no hit.
- Recall terms used: `read_msys_identities MSYS_BODY HUP_EXIT run_shell exit-256 resume environ mapfile hangup git-bash blind unread UNSURE`
