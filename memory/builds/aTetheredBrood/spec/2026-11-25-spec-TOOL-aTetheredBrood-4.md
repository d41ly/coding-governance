# TOOL-aTetheredBrood-4 — the refusal and the replacement: two leaking idioms are refused before they run, and a bounded wait takes their place

**Status:** CLOSED · rev-2 · 2026-11-25 · node a · Tier-2 · base 3d6c1702 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md](../build/2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |
| [2026-11-25-build-TOOL-aTetheredBrood-4-1-acceptance-ledger.md](../build/2026-11-25-build-TOOL-aTetheredBrood-4-1-acceptance-ledger.md) | journal | — |
| [2026-11-25-build-TOOL-aTetheredBrood-4-red-fix-1.md](../build/2026-11-25-build-TOOL-aTetheredBrood-4-red-fix-1.md) | red-fix | — |
| [2026-11-25-build-TOOL-aTetheredBrood-4-widen-2.md](../build/2026-11-25-build-TOOL-aTetheredBrood-4-widen-2.md) | widen | — |
| [2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |
| [2026-11-25-prompt-TOOL-aTetheredBrood-2-spec-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-2-spec-brief.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 |
| [2026-11-25-prompt-TOOL-aTetheredBrood-4-1-builder.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-4-1-builder.md) | journal | — |
| [2026-11-25-prompt-TOOL-aTetheredBrood-4-2-spec-writer.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-4-2-spec-writer.md) | journal | — |
| [2026-11-25-prompt-TOOL-aTetheredBrood-4-3-builder.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-4-3-builder.md) | journal | — |
| [2026-11-25-prompt-TOOL-aTetheredBrood-4-revision-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-4-revision-brief.md) | research | TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8 |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8 TOOL-aTetheredBrood-9 TOOL-aTetheredBrood-10 |

<!-- /gen:spec-records -->

## 1. Goal

A Bash call whose text must leave a process behind is refused before it starts, for the main loop and
every agent, with a message naming the replacement. The replacement, `wait.py`, waits for a file, a
line of text or a command in one process and always ends at a declared bound. The idiom it replaces
left 911 processes on node a, by the prompt record.

## 2. Scope (IN)

- **S1** — `tools/hooks/leak-rows.js` exports `checkLeak(cmd)`, which answers null or
  `{ row, text, instead }`, and `scanLeaks(cmd)`, which answers every hit. `row` is `R1` or `R2`. A
  command with both answers `R1`. Observed by AC1, AC2 and AC3.
- **S2** — Row R1: a process substitution, `<(` or `>(`, whose command does not end by itself. It is
  one of: a `tail` with a follow option and neither `--pid` nor an enclosing `timeout` inside the
  substitution; a `sleep` that is the substitution's only command; an endless `while true`, `while :`
  or `until false` holding no `break`, `exit` or `return`. Observed by AC1 and AC2.
- **S3** — Row R2: a `tail` with a follow option and neither `--pid` nor an enclosing `timeout`,
  anywhere in the command, behind `coproc` and `setsid` as well. Observed by AC1 and AC2.
- **S4** — Quoted text, heredoc bodies and comments are not commands. The body of a `bash -c` or
  `sh -c` is one, two levels deep, and a `timeout` around such a body excuses R2 inside it and never
  R1. Observed by AC1 and AC2.
- **S5** — `tools/hooks/scratch-guard.js#main` calls `checkLeak` once on a `Bash` payload, after the
  role-gate arm and before the actions.free arm, for every caller. A hit prints the row, the text and
  the replacement and exits 2. A throw, a missing `leak-rows.js` among them, admits. Observed by AC4,
  AC5 and AC6.
- **S6** — `leak-rows.js --scan <file>...` runs the same predicate over shell files and prints
  `<file>:<line>: <row> <text>` per hit. Exit 0 clean, 1 a hit, 2 no file named or one that does not
  read. Observed by AC7.
- **S7** — `tools/process-monitor/wait.py`: one condition, a required `--bound`, exit 0 when the
  condition is met, 124 when the bound passes and 2 on a bad call. A file or text condition starts no
  process. Observed by AC8, AC9 and AC10.
- **S8** — The refusal names the `wait.py` that is installed, by its path, with a command that runs.
  Observed by AC4 and AC11.
- **S9** — `leak-rows.js` has its `[[files]]` row in `tools/hooks/kit.toml`, so an adopter receives
  it, and the header comment of `scratch-guard.js` names the check. Observed by AC12.

## 3. Non-goals (OUT)

- Refusing `&`, `nohup`, `setsid`, `disown`, `timeout`, a bounded `tail`, a `sleep`, or a wait loop.
  They are ordinary commands, and units 2 and 3 own what they leave.
- A `Monitor` call. Its own documented use is a following pipeline, the hook's matcher does not name
  it, and units 2 and 3 own what it leaves.
- A PowerShell call. The two rows are Bash grammar, and the quoted-text view is not PowerShell's.
- The polling rows P1 to P3 for a role agent. They keep their order, their text and their arms.
- The exported helpers, the exports line and `scanCommandHeads` of `scratch-guard.js`, which another
  branch is rewriting. This unit adds one block to `main` and one sentence to the header comment.
- The hooks README, `help/` and the process-monitor README. Unit 7 writes them.
- A wait on a process id, and any condition beyond three. Nothing here needs one, and on Git Bash a
  pid names two different things.

### Edges

- **hands-off** `TOOL-aTetheredBrood-1` — `checkLeak`, the file scan and `wait.py`, whose bytes sit under the guard of the catalogue's leg
- **hands-off** `TOOL-aTetheredBrood-7` — the two rows and their limits for the hooks README, the wait helper for the help page, and the predicate the false-refusal instrument runs

## 4. Design

### The predicate

`checkLeak(cmd, sg)` and `scanLeaks(cmd, sg)` take the three functions they reuse as an object,
`{ buildCommandView, scanCommandHeads, checkPollWait }`, and `sg` defaults to
`require('./scratch-guard.js')` when it is not given. The hook passes its own. It has to, because
`scratch-guard.js` runs `main` before it assigns `module.exports`, so a `require` of it made while
`main` runs answers an empty object. All three are exported today.

The view is `buildCommandView(cmd)` with comments blanked by the expression `scanCommandHeads` uses.

- **The following `tail`** is `checkPollWait`'s P1, asked of one simple command's text, so the option
  rule lives once. A simple command headed `coproc` or `setsid` is asked again without that word, and
  for `coproc` without a name that a `{` follows. The head decides, never a word inside the text, so
  `echo setsid tail -f x` is not a hit. The options of `setsid` itself are stepped with its word, so
  `setsid --wait tail -f x` is one.
- **`--pid`** is an argument `--pid` or one beginning `--pid=`.
- **An enclosing `timeout`** is a segment of the view, split as `scanCommandHeads` splits, that opens
  with `timeout` past any assignment, reserved word or prefix word and contains the hit. The word
  `timeout` as an argument is not one.
- **A process substitution** is `<(` or `>(` in the view, its body ended by the matching parenthesis.
  R1 asks its three questions of the simple commands of that body. A following `tail` inside one is a
  hit of both rows in `scanLeaks`, because S3 says anywhere in the command, and `checkLeak` answers R1.
- **A `-c` body** is the quoted word after a shell launcher's option cluster holding `c`, found by its
  quotes in the view and read from the command. `scanCommandHeads` already reads the heads in it, so
  the recursion adds R1. It reads one level, and S4 asks two, so the R2 heads of a nested body are read
  from the segment that holds it.

`text` is the offending simple command. `instead` is the message. `yes` is not in R1: see F1.

The predicate is textual. It does not see an idiom built at run time, inside `eval`, inside a script
the command runs, or in a heredoc fed to a shell. Units 2 and 3 own what those leave.

One limit comes with the shared quoted-text view. `buildCommandView` blanks quotes before comments are
cut, so an apostrophe inside a shell comment opens a quote and shifts the view after it. Probed by this
writer on node a on 2026-11-25, over the recorded patch of this unit, both ways: `tail -f x` on the line
after the comment `# it's here` is missed, and after `# it's` a multi-line quoted text holding
`tail -f x` on a line of its own is refused. The view is not edited here, by §3.

### The refusal

```
BLOCKED by scratch-guard: this command leaves a process behind it.
Row R1: `tail -f /dev/null` in a process substitution never ends by itself, so one stays alive per use.
Wait instead with one of these, which start nothing that outlives them:
  python "<path>/wait.py" --bound <seconds> --exists <file>
  python "<path>/wait.py" --bound <seconds> --matches <file> <regex>
  python "<path>/wait.py" --bound <seconds> -- <command that exits 0 when it is time>
```

Row R2's second line says that a following `tail` outlives its reader, and its last line adds
`timeout <seconds> tail -f <file>` and `tail --pid=<pid> -f <file>` as admitted forms.

The path is `resolveKitDir('process-monitor', 'wait.py', __dirname)`, taken from the object when it
carries one and else from `./agent-cap.js`, where it lives today. Where neither answers, the message
names `wait.py of the process-monitor kit` and prints the two bounded forms of `tail`, so a hooks-only
adopter still gets a command that runs. Resolving runs on a refusal alone.

### The call

In `tools/hooks/scratch-guard.js#main`, after the line that writes the role gate's witness. A role
agent's `tail -f` therefore still reads P1. This arm fails open beside neighbours that fail closed,
because C4 forbids a fault that blocks a call.

```js
  let leak = null
  try {
    if (data.tool_name === 'Bash') leak = require('./leak-rows.js').checkLeak(cmd, { buildCommandView, scanCommandHeads, checkPollWait })
  } catch { leak = null }
  if (leak) {
    process.stderr.write(leak.instead)
    process.exit(2)
  }
```

A throw that admits is a silent off, so arms in the suite hold the hook to refusing. They go red when
the file is missing or a function it needs has moved, which the other branch's landing may do: that
branch moves `resolveKitDir` into `scratch-guard.js`, and the reconcile then adds it to the object.

### The wait

`wait.py --bound <s> [--every <s>] (--exists <path> | --matches <path> <regex> | -- <command>...)`.

- The clock is `time.monotonic`. The condition is tried at once, then each `--every` seconds (1 by
  default, at least 0.1), and once more at the bound. `--bound` must be above 0 and
  finite: `inf` and `nan` are a bad call, since a bound that never passes is no bound.
- `--exists` is met when the path exists.
- `--matches` is met when a Python regular expression matches a line of the file, decoded with
  replacement. The file is read on from where the last try stopped, the last unended line again, and
  from the start when it shrank. An absent file is not met.
- A command is resolved by `shutil.which` first, so a bare `bash` is the caller's and not the System32
  launcher, and is run with its three streams on the null device and the time left as its timeout. At
  the timeout the child is killed. What that child had started in turn is units 2 and 3's.
- It prints one line: what was waited for, met or not, and after how long. No text of the file is
  printed.

### Measured before this spec

A prototype of the predicate, run by this writer on node a on 2026-11-25 and PINNED: over 192 tracked
shell files, no hit. Over 26449 Bash commands of the local transcripts, 21 R1 and 0 R2, the 21 all
`tail -f /dev/null`, at a mean of 0.35 ms a command with the file reading included and 11 ms at worst.
So the refusal catches the observed idiom and nothing else that was typed here. The prototype did not
step `setsid`. Unit 7 repeats the count over the landed file as T7.

### Inventory

| Identifier | Kind | Cell |
|---|---|---|
| `checkLeak`, `scanLeaks`, `scanLeakFiles` | functions of `leak-rows.js` | `js.function` (graded: satisfies) |
| `R1`, `R2` | row ids | none; unit 1's catalogue reads them |
| `--scan` | option of `leak-rows.js` | none |
| `check_condition`, `run_wait` | functions of `wait.py` | `py.function` (graded: satisfies) |
| `--bound`, `--every`, `--exists`, `--matches` | options of `wait.py` | none |

### Rollout

Live at landing, since a refusal that prints its replacement needs no switch and the fault path admits.
Kit version markers are minted at the landing.

The unit regenerates `memory/map/generated/symbols.json` by `gen_map.py --write` in its own commit. The
`codebase-map coverage + freshness` leg runs at the commit and refuses a stale one, and a new `.js` and
a new `.py` add symbols. Two concurrent passes each do so, and the merge tool re-renders the file:
`tools/unattended/pass-tree.sh` takes one side of a generated output in conflict and then runs
`regen.py --write`. The generated regions of `memory/builds/aTetheredBrood/README.md` go the same way,
rendered and staged by the pre-commit hook (`gen_build_index.py --write-staged`) and re-rendered at the
merge.

`tools/govkit/registry.toml`, `tools/gate-legs.json` and the kickoff manifest are also in unit 2's write
set and are no generated output. `--dispatch` refuses a path an open sibling pass declared, so this
pass is dispatched after unit 2's is merged.

`memory/project/shell-role.txt` is in no pass's write set. `scratch-guard.test.sh` grows, so the main
loop widens its row through `ratchet.py widen shell-role`, in a records commit after the pass.

### Files touched (estimate)

- `tools/hooks/leak-rows.js`
- `tools/hooks/scratch-guard.js`
- `tools/hooks/scratch-guard.test.sh`
- `tools/hooks/kit.toml`
- `tools/process-monitor/wait.py`
- `tools/govkit/registry.toml`, the guard of the `scratch-guard self-test` leg: it gains `wait.py` and
  `census.py` of the process-monitor kit, which the new arms read
- `tools/gate-legs.json`, rendered
- `memory/guides/SESSION-KICKOFF.md`, whose watch line names the manifest: `last-audit` re-stamped
- `memory/map/generated/symbols.json`, regenerated
- `memory/builds/aTetheredBrood/README.md`, its generated regions, rendered by the hook

### Alternatives rejected

- A refusal of every polling wait for the main loop, as P1 to P3 are for a role agent. `sleep` in a
  loop leaves nothing, and the main loop's bounded pauses are ordinary.
- A wait helper in JavaScript in the hooks kit. The prompt's C3 puts logic in Python, and the
  process-monitor kit is where a person looks for process tools.
- A second suite file. A new leg trips the meta-gates the gotcha `a-new-leg-trips-a-growing-set-of-meta-gates`
  lists, and the hook's own suite already runs the hook on payloads.
- Rewriting the command in place. It changes what the permission rules match, as the research record
  says of candidate D.

## 5. Production-readiness checklist

- security — the predicate reads text and runs nothing. `wait.py` runs a command only from its own
  argv, never through a shell, and prints no file content. The refusal is hygiene and not containment.
- perf / scale — 0.35 ms a command, in a process that runs already, so the hook adds no process.
  `--matches` reads each byte of a file once, an unended line excepted.
- error / empty / loading states — a throw admits; an empty command never reaches the call; `--scan`
  over no file exits 2; a missing file in `wait.py` is a wait and not an error.
- observability — a refusal names its row and text. `wait.py` says whether it was met, and its exit
  tells a met wait from a passed bound.
- risks — a false refusal of an ordinary command. The rows are two, the counts above are the evidence,
  and unit 7 runs them again. A silent off when the other branch moves a helper; the suite arm is red.
- testing — a table of payloads with a red twin, the hook driven end to end, `wait.py` driven as a
  process and its children counted. `wait.py` was not exercised on POSIX.
- migration — additive. An adopter whose hooks copy predates the file admits as before.
- user docs — unit 7.

## 6. Acceptance criteria

- **AC1** — When `checkLeak` is asked each command of the hit table, it answers the row beside it.
  `for i in $(seq 1 20); do read -t 0.2 < <(tail -f /dev/null); done`, `read -t 5 < <(sleep 60)`,
  `mapfile -t a < <(while true; do sleep 1; done)` and
  `timeout 60 bash -c 'read -t 1 < <(tail -f /dev/null)'` are `R1`. `tail -f x | grep -m1 hit`,
  `coproc tail -f /dev/null; echo ok`, `setsid tail -f x > o &`, `bash -c 'tail -f x'` and
  `timeout 5 tail -f x & tail -f y` are `R2`.
  Red when: the substitution scan, the `coproc` step or the `-c` recursion is removed, one at a time.
- **AC2** — When `checkLeak` is asked each command of the near-miss table, it answers null:
  `timeout 590 tail -f x`, `timeout 60 bash -c 'tail -f x | grep -m1 y'`, `tail --pid=42 -f x`,
  `tail -n 5 x`, `echo setsid tail -f x`, `echo 'tail -f x'`, a heredoc body holding both rows, a
  comment holding both, `diff <(sort a) <(sort b)`, `done < <(grep x y)`,
  `x < <(sleep 1; echo done)`, `head -1 < <(yes)`, `sleep 300 &` and `nohup sleep 300 &`.
  Red when: the quoted-text view, the comment cut or the `timeout` test is removed, one at a time.
- **AC3** — When a command holds both rows, R2's text first, `checkLeak` answers `R1` and `scanLeaks`
  answers both.
  Red when: the order of the rows in the text decides.
- **AC4** — When the hook reads a main-loop `Bash` payload holding AC1's first command, it exits 2 and
  its stderr names `R1`, the text `tail -f /dev/null` and a path ending `wait.py` that exists. The same
  payload with `agent_type` set to a role no index holds exits 2 too.
  Red when: the call is removed from `main`, or sits behind the role test.
- **AC5** — When a role agent's payload is `tail -f x.log`, the refusal names `P1 tail follow` and
  not `R2`; when it is the main loop's, `R2`. A `PowerShell` main-loop payload with either text is
  admitted.
  Red when: the call is made before the role-gate arm, or on every tool.
- **AC6** — When a copy of `scratch-guard.js` stands in a folder with no `leak-rows.js`, and again
  beside one whose `checkLeak` throws, AC4's main-loop payload exits 0 with nothing on stderr.
  Red when: either exits with any other code.
- **AC7** — When `node leak-rows.js --scan` is given every tracked shell file, it exits 0.
  Given a scratch file whose third line holds AC1's first command it exits 1 and prints that file and
  `3`; given none, or an absent one, 2.
  Red when: the line is counted from another base, or an empty list exits 0.
- **AC8** — When `wait.py --bound 5 --exists <f>` runs and another process
  creates the file after 1 s, it exits 0 within 3 s. With `--matches <f> 'PASS|FAIL'` and a writer that (PINNED)
  appends `PA` and then `SS`, it exits 0 after the second half.
  Red when: the file is not re-read, or a half line is read once and dropped.
- **AC9** — When `wait.py --bound 2 --exists <absent>` runs, it exits 124 after 2 s and under 4 s. With (PINNED)
  no `--bound`, `--bound 0`, two conditions or none, it exits 2 at once.
  Red when: the bound is optional, or a passed bound exits 0.
- **AC10** — When `wait.py --bound 3 --exists <absent>` is running, the process table holds no child of
  it but `conhost.exe`. With `-- python -c "import time; time.sleep(30)"` it exits 124 at the bound and
  that child is gone 1 s later (PINNED).
  Red when: a file wait starts a process, or the child outlives the bound.
- **AC11** — When the three `wait.py` lines of AC4's stderr are run with their placeholders filled for a
  condition that holds, each exits 0.
  Red when: the message names an option `wait.py` does not have.
- **AC12** — When `tools/hooks/kit.toml` is parsed by `tomllib`, one `[[files]]` row includes
  `leak-rows.js` with role `engine` and a destination beside `scratch-guard.js`.
  Red when: the row is missing, or ships the file away from the hook that requires it.

## 7. Gates

The hooks kit's suites are held, so the main loop runs the two whose subject moved directly at the close.

`scratch-guard self-test` · `agent-cap self-test` · `format-guard self-test` · `hook destinations self-test` · `verifier fan-out self-test` · `review-join self-test` · `process-monitor wiring` · `govkit selfcheck` · `govkit selftest` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `kit version markers` · `policy fixtures` · `portability (shell lines only shrink)` · `govkit refusal join` · `govkit acceptance matrix` · `measure-legs selftest` · `recall floor` · `recall floor arms` · `run-gates canary` · `run-gates gov canary`

`portability (shell lines only shrink)` grades the `scratch-guard.test.sh` row of
`memory/project/shell-role.txt`, which the main loop has widened by then.

New arm: tools/hooks/scratch-guard.test.sh · covers AC1 AC2 AC3 · one node run over both tables, then over a copy of `leak-rows.js` per removed step · none
New arm: tools/hooks/scratch-guard.test.sh · covers AC4 AC5 AC6 AC11 · the payloads on a copy of the hook with the call removed, and on one beside no `leak-rows.js` · none
New arm: tools/hooks/scratch-guard.test.sh · covers AC7 AC8 AC9 AC10 · a planted line, a half-written line, and an absent file under a short bound · none

## 8. Open questions

- **F1 — is `yes` in row R1?** The brief's I4 lists it. Probed on node a on 2026-11-25: after
  `read -t 1 < <(yes)` no `yes` was alive, because a writer whose reader has gone is ended by its next
  write, while `tail -f /dev/null`, `sleep 40` and `while true; do sleep 1; done` in the same place all
  stayed alive. Options: (a) leave it out; (b) refuse it. (b) refuses an ordinary way to answer a
  prompt, against C4, and prevents nothing. Recommendation (a).
  RESOLVED (agent, 2026-11-25, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F2 — which `sleep` in a substitution is refused?** Options: (a) one that is the only command, of any
  duration; (b) any. `< <(sleep 1; echo done)` ends by itself and is an ordinary test. Recommendation
  (a). RESOLVED (agent, 2026-11-25, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F3 — where in `main` is the call?** Options: (a) directly after the scratch verdict; (b) after the
  role-gate arm. Under (a) a role agent's bare `tail -f` would stop reading P1, the message that tells
  an agent its completion notification is the wait. Both refuse the same calls. Recommendation (b).
  RESOLVED (agent, 2026-11-25, delegated): (b).
  options: (b) > (a) · pick: (b) · admitted-by: principle.p18 · widens: none · relaxes: none
- **F4 — how does the predicate reach the hook's functions?** Options: (a) passed in the call; (b) the
  exports line moved above `main`. (b) rewrites a line the other branch has also rewritten.
  Recommendation (a). RESOLVED (agent, 2026-11-25, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-11-25 · initial draft.
- rev-2 · 2026-11-25 · folded `2026-11-25-prompt-TOOL-aTetheredBrood-4-revision-brief`: in §4
  the map and the build README are written in the unit's own commit;
  the shell-role row is the main loop's; the builder's two readings, the stepped `setsid` options, the
  finite bound and the apostrophe limit are recorded; the suite leg's guard, its render and the manifest
  stamp join Files touched. §7 names the legs those paths trip. No criterion of §6 moved.

## 10. Reuse audit

`python tools/codebase-map/reuse_lookup.py "refuse a shell command that leaks a background process"` and
`"wait until a file or text appears with a bounded timeout"` ranked no leak predicate and no wait
helper: the second's candidates read and write text files. The seams extended, read in source:
`tools/hooks/scratch-guard.js#checkPollWait`, whose P1 is the follow test, `#scanCommandHeads` and
`#buildCommandView`, all exported; `tools/hooks/agent-cap.js#resolveKitDir` for the path in the message.
Recall returned `TOOL-aTrimmedWait-6`, which built the polling rows, and its review, which found the
comment cut this predicate carries. The branch that rewrites `scratch-guard.js` was read and keeps the
three functions exported under the same names.

Recall terms used: `scratch-guard checkPollWait scanCommandHeads tail-follow polling wait P1 row refusal buildCommandView false-refusal transcripts`.
