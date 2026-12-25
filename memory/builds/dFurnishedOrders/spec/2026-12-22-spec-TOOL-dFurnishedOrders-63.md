# TOOL-dFurnishedOrders-63 — the commit hook's python loader defined ahead of its first refusing exit, so a commit the driver refuses reaches the refusal journal

**Status:** CLOSED · rev-3 · 2026-12-24 · node a · Tier-1 · base 5a2644f0 · streams tooling · order 31

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-63-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-63-1-acceptance-ledger.md) | journal | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-63-deviation-872.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-63-deviation-872.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-63-deviation-936.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-63-deviation-936.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-63-widen-66.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-63-widen-66.md) | widen | — |
| [2026-12-22-prompt-TOOL-dFurnishedOrders-63-1-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dFurnishedOrders-63-1-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dFurnishedOrders-63-2-spec-writer.md](../prompts/2026-12-22-prompt-TOOL-dFurnishedOrders-63-2-spec-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dFurnishedOrders-63-spec.md](../prompts/2026-12-22-prompt-TOOL-dFurnishedOrders-63-spec.md) | research | — |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |

<!-- /gen:spec-records -->

## 1. Goal

`.githooks/commit-msg` hands each check's refusal to the runtime kit's refusal journal, except its
first check's, the unattended driver's. That call runs before the hook has defined `load_python`, so it fails with
`load_python: command not found` and nothing is journaled. This unit defines `load_python` first.
The commit is refused as before, with the same status and the same refusal text.

## 2. Scope (IN)

- **S1** — In `.githooks/commit-msg`, the line `py=""`, the function `load_python` and the comment
  block above them move, unedited, to directly above the comment that opens `THE REFUSAL JOURNAL`,
  and so above `write_refusal_exit`. The hook keeps exactly the lines it has, in a new order.
  Observed by AC1 and AC2.
- **S2** — The order holds for the class, not for the one exit seen. Every journaled refusal goes
  through `write_refusal_exit`, so with `load_python` defined above that function no call of it can
  come too early. The table in section 4 names each refusing exit. Observed by AC1 and AC2.
- **S3** — The exit status and the refusal text of a refused commit stay as they are, and a commit
  typed at a terminal, with neither `GOV_ACT` nor `CLAUDE_CODE_SESSION_ID`, still writes no journal
  line. The one line that goes is bash's own `command not found`. Observed by AC1 and AC3.
- **S4** — `tools/memory-tree/transition-audit.test.sh` gains one arm for a refusal by the driver's
  check. NOT OBSERVED by a criterion here, since a suite is no criterion's command: the main loop
  observes the arm RED and then GREEN at the close.

## 3. Non-goals (OUT)

- Any change to `breaker.py`, to the driver's `--check-commit`, or to another hook.
- Journaling the exits that never reach the journal by design: the signal traps and the wrong-shell
  exit. Section 4 says why each stays out.
- Any edit to the text of `load_python` or `write_refusal_exit`, or a second python lookup.
- A page under `help/`. `help/runtime.md` already says `commit-msg` journals `check-commit`, and this
  unit makes that sentence true.

## 4. Design

### The defect

Read at blob `f2873d06e90c` of the hook, the same at the base and at the commit this was written on.

`write_refusal_exit` calls `load_python` when `GOV_ACT` or `CLAUDE_CODE_SESSION_ID` is set. Bash
resolves a function's callees when it runs, so the call works only once the definition has executed.
The driver's check refuses at `.githooks/commit-msg@f2873d06e90c:115`, and `load_python` is defined at
`.githooks/commit-msg@f2873d06e90c:130`. The failed call short-circuits the `&&` before `breaker.py`,
and the function then exits with the status it was given.

### Inventory

Every refusing exit of the hook, and its side of the `load_python` definition today.

| Refusing exit | Symbol or rule | Side today | Reaches the journal |
|---|---|---|---|
| A signal, five traps | `.githooks/commit-msg#write_signal_refusal` | before | no, by design: it calls no `load_python` and starts no python |
| The driver's check | `write_refusal_exit check-commit` | before | no: this is the defect |
| The commit-key arm | `write_refusal_exit commit-keys` | after | yes |
| The red-fix trailer | `write_refusal_exit red-fix-trailer` | after | yes |
| The transition audit | `write_refusal_exit transition-audit` | after | yes |
| The wrong shell at a merge | the `2) exit 2` case after `load_python` | after | no, by design: `load_python` has just refused to give a python |

Every other exit of the hook, `finish_ok` and the `exit 0` outside a work tree, admits the commit.

The unit mints no identifier. The seam it extends is `load_python` itself.

### The change

One block moves up. `py=""` has to move with the function: the hook runs under `set -u`, and
`load_python` opens by reading `$py`. Between the two places only the body of
`write_refusal_exit` names `py`, and it reads it after `load_python` has set it. `tool_root`, which both functions read when called, is already set before the first call.

A commit that is admitted starts no python it did not start before, since a definition runs nothing.

### What follows from it

- A `check-commit` refusal now counts toward `runtime.refusal-repeats` under an act, as every other
  journaled refusal does. At the limit `breaker.py` also prints its `breaker — open` line. That is the
  behaviour TOOL-dWellOiledMachine-49 specified and this exit never had.
- Where no python resolves, this exit now prints the resolver's own refusal beside the driver's, as
  the other journaled exits do, and still exits 1.

### The probe

AC1 and AC3 run this file, written to a scratch directory and never to the tree. It builds a scratch
repository with the real driver, `breaker.py` and a run bound to the branch. It commits once
into the driver's refusal and once into the red-fix refusal, both with a session id. It then repeats
the first with none.

```bash
# probe.sh <repo root> <hook file> <scratch dir>
set -u
mkdir -p "$3/r"; git -C "$1" archive HEAD .unattended.conf AGENTS.md tools | tar -x -C "$3/r"
mkdir -p "$3/r/.githooks" "$3/r/memory/builds/tRun"; cp "$2" "$3/r/.githooks/commit-msg"
cd "$3/r" || exit 2
printf '# tRun - run state\n\n## Run facts\nphase: RUNNING\nrun-branch: refs/heads/fx\n' > memory/builds/tRun/RUN.md
printf 'MEMORY_ROOT="memory"\nROUTED_PATHS="src/"\nROUTED_COMMIT_CUTOFF="2001-01-01"\nFAMILIES="tooling:TOOL"\nROUTED_COMMIT_WAIVED=""\nLEG_MANIFEST="legs.json"\n' > .memory-tree.conf
printf '[{"name": "leg one"}]\n' > legs.json; mkdir src; printf 'a\n' > src/a.txt
git init -q -b fx .; git config user.name fx; git config user.email fx@example.invalid; git config core.autocrlf false
git add -A; git commit -q --no-verify -m base; git config core.hooksPath .githooks
printf 'b\n' > src/a.txt; git add src/a.txt
printf 'records: x\n\nDecided: a thing\n\nPass: none\n' > ../driver.msg
printf 'fix: x\n\nRed-fix: no such leg\n' > ../redfix.msg
unset GOV_ACT CLAUDE_CODE_SESSION_ID
for m in driver redfix; do
  CLAUDE_CODE_SESSION_ID=fx-session git commit -F ../$m.msg > ../$m.out 2>&1; echo "$m exit $?"
done
git commit -F ../driver.msg > ../terminal.out 2>&1; echo "terminal exit $?"
echo "commits $(git rev-list --count HEAD)"; cut -f5- .git/runlog/runtime.log
```

Run on 2026-12-22 over the committed hook, it printed exit 1 three times, one commit and only
the `red-fix-trailer` line. Over a scratch copy with the block moved, it printed the same exits and both
lines.

### Files touched (estimate)

- `.githooks/commit-msg`
- `tools/memory-tree/transition-audit.test.sh`

The arm grows the suite, whose row in `memory/project/shell-role.txt` the pass commit leaves unmoved.
The main loop runs the widen door, `tools/memory-tree/ratchet.py#run_widen`, after that commit, and the
door writes the row and its widen record together. The hook's row does not move, because its line
count does not.

### Alternatives rejected

- **Moving the driver's check below the definition.** It reorders the hook's checks and its output,
  where moving a definition changes neither.
- **A guard in `write_refusal_exit` that skips the journal when `load_python` is undefined.** It
  hides the message and still loses the refusal.

## 5. Acceptance criteria

- **AC1** — When `bash probe.sh <repo root> .githooks/commit-msg <scratch dir>` runs section 4's probe
  over the built hook, it prints `driver exit 1`, `redfix exit 1`, `terminal exit 1` and `commits 1`.
  It then prints exactly two journal lines, `rule=git:commit-msg/check-commit` first and
  `rule=git:commit-msg/red-fix-trailer` second, each with `session=fx-session` and `actor=self`.
  Red when: `load_python` is defined below the driver's check, so the `check-commit` line is absent.
  A third line would mean the terminal commit was journaled.
  fixture: built by the probe.
- **AC2** — When `grep -nE '^(py=""|load_python\(\)|write_refusal_exit\(\))' .githooks/commit-msg` runs,
  it prints three lines in this order: `py=""`, `load_python()`, `write_refusal_exit()`. When
  `git show 5a2644f0:.githooks/commit-msg | sort` is compared by `diff` with `sort .githooks/commit-msg`,
  nothing differs.
  Red when: the function moves without `py=""`, a second copy of either is left behind, or any line
  of the hook is reworded.
- **AC3** — When the probe runs over the hook at `5a2644f0` and over the built hook, each in its own
  scratch directory, `diff` over the two `driver.out` files shows one differing line, the base
  hook's `load_python: command not found`. `diff` over the two `redfix.out` files and over the two
  `terminal.out` files prints nothing.
  Red when: the change alters what a refused commit prints, on either side of the definition.

## 6. Gates

`transition-audit arms` · `branch-guard self-test` · `straggler-guard arms` · `python resolver (behaviour + inline parity + idiom ban)` · `lexicon naming predicates` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/transition-audit.test.sh · covers AC1 · a stand-in driver exiting 1 and a stand-in `breaker.py` recording its arguments, beside the F12 red-fix fixture, staged by a hook copy with `load_python` moved back below the driver's check · `FLOOR_ASSERTIONS` raised by the arm's own assertions

That suite already drives this hook through real commits, in its F10 and F12 blocks, and its leg's
guard names `.githooks/`, so it runs whenever the hook changes. The unattended kit's driver suite also
runs the hook, but the build README waives that kit's suites for this landing. The arm asserts that
the commit is refused, that HEAD does not move, and that the recorded arguments name
`git:commit-msg` and `check-commit`. It does not check the real driver or the real journal, which AC1
does.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-22 · initial draft.
- rev-2 · 2026-12-24 · the status line · `order 34` becomes `order 31`: the unit shares no file with units 58 and 59 of that step and names no producer, so it runs beside them; §1 to §7 stand as they were, by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-57-closing-folds.
- rev-3 · 2026-12-24 · §4 Files touched · folds the deviation record of the built unit `2026-12-24-build-TOOL-dFurnishedOrders-63-deviation-872`: the suite's shell-role row leaves the write set, since the widen door writes it with its record after the pass commit, by the brief 2026-12-24-prompt-TOOL-dFurnishedOrders-60-last-folds.
