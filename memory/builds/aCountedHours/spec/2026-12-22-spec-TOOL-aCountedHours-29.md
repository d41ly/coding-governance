# TOOL-aCountedHours-29 — the frame command belongs to one caller and one work order

**Status:** CLOSED · rev-2 · 2026-12-22 · node a · Tier-2 · base dcfa9270 · streams tooling · order 4 · closes TOOL-aCountedHours-29

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-aCountedHours-29-1-acceptance-ledger.md](../build/2026-12-22-build-TOOL-aCountedHours-29-1-acceptance-ledger.md) | log | — |
| [2026-12-22-build-TOOL-aCountedHours-29-deviation-12.md](../build/2026-12-22-build-TOOL-aCountedHours-29-deviation-12.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-29-deviation-13.md](../build/2026-12-22-build-TOOL-aCountedHours-29-deviation-13.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-29-red-fix-1.md](../build/2026-12-22-build-TOOL-aCountedHours-29-red-fix-1.md) | red-fix | — |
| [2026-12-22-build-TOOL-aCountedHours-29-widen-4.md](../build/2026-12-22-build-TOOL-aCountedHours-29-widen-4.md) | widen | — |
| [2026-12-22-prompt-TOOL-aCountedHours-29-brief.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-29-brief.md) | research | TOOL-aCountedHours-30 |
| [2026-12-22-prompt-TOOL-aCountedHours-33-fold.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-33-fold.md) | research | TOOL-aCountedHours-25 TOOL-aCountedHours-26 TOOL-aCountedHours-27 TOOL-aCountedHours-30 TOOL-aCountedHours-31 TOOL-aCountedHours-33 |
| [2026-12-22-review-TOOL-aCountedHours-29-diff-review-round2.md](../reviews/2026-12-22-review-TOOL-aCountedHours-29-diff-review-round2.md) | diff-review | TOOL-aCountedHours-30 |

<!-- /gen:spec-records -->

## 1. Goal

The hook that reserves `handoff.py frame` for the prompt writer checks who runs it, not which work order
it is given, and it reads one spelling of the command. This unit holds a prompt writer to the work order
it was started with, and reads the ordinary launch forms. It also repairs how the hook reads a pointer
prompt's marker line, and adds the test rows the closing review found missing.

## 2. Scope (IN)

Each item names the review item it repairs, in `2026-12-22-review-TOOL-aCountedHours-25-diff-review-round1`.

- **S1** — H1. `checkFrameCaller` admits a `gov-prompt-writer`'s `frame` only where the named file is the
  one its own transcript opens with, path and marker line both. It refuses where that transcript cannot
  be read. Observed by AC1.
- **S2** — H1. `checkFrameCaller` refuses `handoff.py render` to a `gov-prompt-writer`. The binding of S1
  leaves `render --framed-by` open, as section 4 shows. Observed by AC2.
- **S3** — H2. A new walker, `scanHandoffCalls`, finds the script and its verb in each launch form the
  review lists, by its five class-level steps. Observed by AC3.
- **S4** — H2. A search for the words, a commit message holding them and a question handed to a script
  stay admitted. The header and `tools/hooks/README.md` name every form left out. Observed by AC4 and AC8.
- **S5** — M1. `readWorkOrderAllowance` ends the marker line as `tools/roles/spawn-guard.js` does. A prompt
  holding one marker and no `## Task` line either yields its file's allowance or denies the write.
  Observed by AC5.
- **S6** — M5. Two rows run the pointer read under `CLAUDE_PROJECT_DIR`. Observed by AC6.
- **S7** — L3. One row makes the walk throw and sees the refusal. Observed by AC7.
- **S8** — The refusal text, the hook's header, the hooks README and `help/roles.md` say what S1 to S3
  do. Observed by AC8.

## 3. Non-goals (OUT)

- Anything in `tools/roles/`. TOOL-aCountedHours-30 owns that side.
- The escapes the header names today: an imported module, a renamed copy, a name assembled at run time or
  split by quotes, and a call inside a quoted `$( )` or backticks.
- The other arms' reading of a PowerShell assignment. `checkRoleGate` admits
  `$o = bash tools/run-gates/run-gates.sh` from a role agent, by a probe on 2026-12-22. The review does
  not name it, so it stays, and this unit's return reports it.
- Refusing `render` to any role but the prompt writer, or to the main session.
- A table run through both guards. Section 4 says why the fail-closed rule replaces it.
- A hand edit of a kit version. The lander mints versions at the landing.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| The caller check compares the head's basename and the one word after it, for any caller but the prompt writer | `tools/hooks/scratch-guard.js#checkFrameCaller` |
| The agent's first prompt is found and read inside the allowance reader | `tools/hooks/scratch-guard.js#readWorkOrderAllowance` |
| `frame` resolves its file against the top of the git tree it runs in, and re-derives that file's path and hashes | `tools/roles/handoff.py#check_handoff` |
| A Python launcher ended by `-m` yields no entry, and a PowerShell assignment's variable is read as the head | `tools/hooks/scratch-guard.js#scanCommandHeads` |
| The spawn guard folds CRLF, trims the prompt and drops each line's trailing whitespace | `tools/roles/spawn-guard.js#checkHandoffSpawn` |

A probe on 2026-12-22 called `checkFrameCaller` as `gov-builder` over the review's eight forms, and all
eight were admitted. A design draft in the scratchpad then refused them all, with the near-misses of AC4
admitted. The draft is no part of the tree, and the builder writes its own.

### The caller's own work order

The transcript lookup moves out of `readWorkOrderAllowance`, unchanged, into `readAgentPrompt(data)`. It
returns `{ prompt, first, from }`, `first` being the prompt's first line, or the same `{ why }` or `{ deny
}` the reader returns today for a missing, oversized or unparsed first record. `readWorkOrderAllowance`
calls it and passes both refusals on.

`checkFrameOrder(call, data, env)` returns null to admit, or the reason to refuse. Its steps, in order:

1. `readAgentPrompt(data)`. A `why` or a `deny` is the reason.
2. The prompt holds exactly one marker by `extractHandoffMarker`, it is the first line, and its role is
   `gov-prompt-writer`. The first line is taken as S5 takes it.
3. The command names a file: the second non-option word after the script. None is a refusal.
4. That word, resolved against the checkout root `resolveRoleRoot(data.cwd, env)` gives, is the marker's
   `path` under that root. Both sides go through `buildComparablePath`. No root is a refusal.
5. The file there holds exactly one marker, and its line equals the prompt's. A file that does not read
   is a refusal.

Step 5 catches a file rendered again after the spawn, since the task-sha in the line moves with its
arguments. The hook does not hash the file, because `check_handoff` does so inside `frame`.

A command may hold several calls, so `checkFrameCaller` judges every call found and refuses at the first
bad one. It takes `env = process.env` as an optional third argument.

### Why `render` is refused too

The binding stops a second work order from being framed. It does not stop this route:

- `render --role <any> --framed-by <id>` takes the framing from the last assistant text of the agent `<id>`,
  and `tools/roles/handoff.py#read_framing` checks that agent's type, build and return. It never compares
  the role, unit, inputs or allowance with the ones that agent's work order records.
- A prompt writer can print a framing as text and name its own id. The file it renders then carries a
  true `Framed by:` line, so the spawn guard admits it.

That was read in the code, and no agent was observed doing it. The prompt writer's role text orders
`frame` alone, so refusing `render` takes nothing it needs. `check` and `facts` stay admitted.

### The walker

`scanHandoffCalls(cmd, tool)` returns one `{ text, verb, file }` per call. It walks `scanCommandHeads` with
`inline`, `reserved` and one new option, `words`. No other reader passes `words`, so no other arm changes.
With it, `scanCommandHeads` does three more things:

- In PowerShell it steps a leading assignment before the head: `$name =` or `$name=`, with an optional
  type cast.
- A Python launcher ended by an option other than `-c` yields an entry whose head is the launcher.
- A shell's `-c` below the first level yields such an entry too, and so does an `env -S` there. Today each
  body is dropped.

Each entry is then read so:

| Step of the review | Rule |
|---|---|
| 1 | Any word of `argv` whose basename is `handoff.py` is the script. The first word after it that opens with no `-` is the verb, the next one the file. |
| 2 | A `-m` option followed by `handoff`, or by a dotted name ending in it, is the script too. The text test before the walk is `handoff` as a word in any case, with `frame` or `render` as a word. |
| 3 | The PowerShell assignment above, so that `$h = rg '…'` is read as a search. |
| 4 | Every quoted word that holds whitespace is walked as a command of its own. |
| 5 | The table of section 6. |

An entry whose head is in `HANDOFF_READERS` is skipped whole, because its words are text it searches or
prints: `grep`, `egrep`, `fgrep`, `rg`, `git`, `gh`, `echo`, `printf`, `sed`, `awk`, `jq`, `select-string`,
`write-output` and `write-host`. The review names the first kind alone. `git` is there because a commit
message in this repository often holds the words.

Step 4 has three limits, each to keep a daily command working:

- It skips the arguments of a launched script. `query.py "why does handoff.py frame refuse"` is a question.
- It skips a `python -c` or `node -e` program, which is no shell text.
- It skips the entry's first word. A PowerShell here-string piped to `frame` stands there, and it is data.

A word is walked only when it is shorter than the command that held it. A quote left open makes a word as
long as its command, and the walk would not end.

A verb of `frame` is refused to every caller but the prompt writer, and goes to `checkFrameOrder` for that
one. A verb of `render` is refused to the prompt writer alone.

### What still escapes

The header's list keeps its four entries and gains these, and the README repeats the list:

- A quoted command given to a script as its argument, or built inside a `-c` or `-e` program.
- A command piped to a shell, or handed to one as a heredoc.
- A reader head that runs its argument, such as a `git -c alias.x='!…'`.
- `-mhandoff` with no space, and a PowerShell argument array joined by commas.
- A `cd` into another checkout in the same command. The hook reads the file under the payload's `cwd`.

### The marker line

`readAgentPrompt` takes `first` as
`prompt.replace(/\r\n/g, '\n').trim().split('\n')[0].trimEnd()`, the spawn guard's own expression.
`readWorkOrderAllowance` and `checkFrameOrder` both read it from there.

The pointer branch no longer asks that the marker be the first line. One marker outside every fence, no
`## Task` line and no open fence are enough to enter it. `readPointedTask` then finds the section, or the
write is denied. A prompt with no marker keeps today's `{ why }`, which is a harness child's case, and
`tools/workflows/unattended-build.test.sh` holds a row on it.

The review proposes one table of endings run through both guards. The rule above makes it unneeded. A
prompt that carries one marker and no section can no longer reach the silent answer, whatever ends its
lines. Such a table would also make the hooks suite depend on the roles kit.

### The refusal

No key is added. `hooks.scratch-guard.frame-caller` keeps its slots, `caller` and `command`. The command
slot already carries a reason in parentheses for a throw, and it carries `checkFrameOrder`'s reason the
same way. The unit in `tools/hooks/instructions.toml` becomes:

> BLOCKED by scratch-guard: only a gov-prompt-writer agent runs `handoff.py frame`, on the one work order
> its own prompt names, and it never runs `handoff.py render`. The prompt writer's route is the command
> under `### destination` in its task, unchanged. The driver's route is to render the prompt writer with
> `handoff.py render --role gov-prompt-writer --for <role> --part pointer`, spawn it, and spawn the role
> with the two lines and the description it returns. Below, in order: the caller and the command it ran,
> with the reason where the caller is a prompt writer.

`python tools/playbook/render_playbook.py --render-scope messages` renders `tools/hooks/messages.json`.

### The suite

- `run_shell_write` reads one more variable, `SG7_PROJECT`, beside `SG7_PRELOAD`. When set, it is the hook's
  `CLAUDE_PROJECT_DIR`.
- `write_sw7_pointer` gains optional arguments for the marker's role, the line ending after the marker and
  the prompt file's path.
- The four rows that admit a prompt writer today carry no transcript, so S1 would refuse them. They move to
  `run_shell_write` over a planted pointer prompt, with `tool_name` given as a field for PowerShell.
- The launch forms are one list, crossed with the callers, so a new form is one more line.
- The preload of S7 makes `Array.prototype.map` throw only while `checkFrameCaller` is on the stack. A stub
  that always threw would also break the refusal's own rendering. A probe over the hook at base refused
  the command with `the check threw`, and admitted `ls`.

### Inventory

| Name | Kind | Cell | Lexicon answer |
|---|---|---|---|
| `readAgentPrompt` | function in `tools/hooks/scratch-guard.js` | `js.function` | OK |
| `scanHandoffCalls` | function in `tools/hooks/scratch-guard.js` | `js.function` | OK |
| `checkFrameOrder` | function in `tools/hooks/scratch-guard.js` | `js.function` | OK |
| `HANDOFF_READERS` | constant in `tools/hooks/scratch-guard.js` | none declared | not graded |
| `words` | option of `scanCommandHeads` | none declared | not graded |
| `SG7_PROJECT` | variable in `tools/hooks/scratch-guard.test.sh` | none declared | not graded |
| `SG26_FORMS`, `SG26_NEAR` | lists in `tools/hooks/scratch-guard.test.sh` | none declared | not graded |
| `run_writer` | function in `tools/hooks/scratch-guard.test.sh` | `sh.function` | OK |

Each answer is `python tools/lexicon/lexicon.py --suggest <name> --as <cell>`, run on 2026-12-22.

`readAgentPrompt` also returns the prompt's first line, because two callers read it and one expression keeps
them alike. An `env -S` body below the first level yields an entry as a shell's `-c` body does, since both
options end in the same branch. `SG26_FORMS` holds the launch forms and `SG26_NEAR` the near-misses.
`run_writer` runs a row as the prompt writer and fills its transcript fields.

### Rollout

Live at the merge, with no switch. The hook runs from the working tree, so a half-made edit of
`scratch-guard.js` can refuse the builder's own calls. The builder checks the file with `node --check`
after each edit.

### Files touched (estimate)

- `tools/hooks/scratch-guard.js`
- `tools/hooks/scratch-guard.test.sh`
- `tools/hooks/instructions.toml`
- `tools/hooks/messages.json`
- `tools/hooks/README.md`
- `help/roles.md`
- `memory/map/generated/symbols.json`

The commit also holds this unit's ledger, its deviation records, its spec's status header, and each generated
index the pre-commit hook asks for.

The brief keeps this unit in the hooks kit. The help page is the one addition, because the charter holds
a user-facing change open until its page is current. One bullet of "What the hooks refuse" changes.

### Alternatives rejected

- **The binding inside `handoff.py`.** The script cannot see which agent runs it.
- **A second message key for the prompt writer's refusal.** It would edit the message template, the
  fragment and its mirror for one more sentence.
- **Stepping the PowerShell assignment for every reader of `scanCommandHeads`.** It changes verdicts of the
  gate, polling and shell-write arms, which the review does not name.
- **Walking every quoted word whatever the head.** The recall query and a commit message would be refused.

## 5. Production-readiness checklist

- security — The surface narrows. A prompt writer can start a role only with the arguments its driver
  recorded. The check stops a wrong command and not a determined evader, and the escapes are listed.
- perf / scale — A command holding neither word pays one text test, as today. A walked word is shorter than
  its command, so the walk ends. Nine nested `eval` layers took the draft 1 ms, PINNED 2026-12-22.
- error / empty / loading states — A missing transcript, file, root or file word refuses, each with its
  reason. A throw refuses every caller, as today.
- observability — The refusal shows the caller, the command and the reason.
- risks — A prompt writer whose shell stands in another checkout is refused, and its return says so to the
  driver. An unquoted `handoff.py frame` in the arguments of a command that is no reader is refused, and
  quoting it for a reader is the remedy.
- testing — One suite gains rows. Every criterion is a direct probe.
- migration — N/A: no stored shape changes.
- user docs — One bullet of `help/roles.md` (S8).

## 6. Acceptance criteria

Each probe is a Node script in the scratchpad that requires `tools/hooks/scratch-guard.js`, or a payload on
its stdin. A pass types no `frame` command in a shell, since the hook refuses it. Planted transcripts and
prompt files lie in a fixture repository under `%TEMP%`.

- **AC1** — When `checkFrameCaller` is called as `gov-prompt-writer` over a planted transcript, it returns
  null for `frame` on the file that transcript opens with, spelled relative and absolute. It returns a
  `deny` for another prompt writer's valid work order, for its own file rendered again with another
  task-sha, for no file word, for no transcript, and for its own call followed by another's in one command.
  Red when: `checkFrameOrder` returns null at once, or only the first call is judged.
- **AC2** — When the same caller's command is `handoff.py render --role gov-builder --framed-by <id>`,
  `checkFrameCaller` returns a `deny`. For `handoff.py check` and `handoff.py facts` it returns null, and for
  `render` from the main session it returns null.
  Red when: the verb `render` is not read, or is refused to the driver.
- **AC3** — When `checkFrameCaller` is called as `gov-builder` and with no `agent_type`, it returns a `deny`
  for each form of the table below, and for the four forms the suite holds today.
  Red when: any one step of the walker is cut, which leaves at least one form admitted.
- **AC4** — When the same two callers run each near-miss below the table, `checkFrameCaller` returns null.
  Red when: a reader head, or the arguments of a launched script, are walked as commands.
- **AC5** — When `readWorkOrderAllowance` reads a pointer prompt whose marker ends `\n`, `\r\n` or `\r\r\n`,
  it returns the entries of the prompt file each time. With the marker on line two and the file gone, it
  returns `deny`. With no marker, it returns `why`.
  Red when: the reader is at base, where the third ending and the second-line marker return `why`.
- **AC6** — When the `cwd` is one checkout and `CLAUDE_PROJECT_DIR` another of the same repository,
  `readWorkOrderAllowance` returns the entries where only the project checkout holds the file. It returns
  them too where the project's copy has another task-sha and the `cwd` holds the matching one.
  Red when: the project directory is dropped from the places read, or the reader stops at the first file.
- **AC7** — When `node -r <stub> tools/hooks/scratch-guard.js` reads a main-session payload running
  `handoff.py frame`, and the stub makes the walk throw, it exits 2. Stderr holds `the check threw` and its
  last line is `rule — frame-caller`.
  Red when: the `catch` around `checkFrameCaller` sets null, and the call exits 0.
- **AC8** — When `grep -c scanHandoffCalls tools/hooks/README.md` and
  `grep -c "its own prompt names" tools/hooks/instructions.toml tools/hooks/messages.json` run, each file
  prints at least 1, where each prints 0 at base. The header comment and the README list the same escapes, and `help/roles.md` says that a
  prompt writer is held to its own work order.
  Red when: `messages.json` was not rendered again, or a text still says any prompt writer may run `frame`.

The forms of AC3, each over `tools/roles/handoff.py`:

| Form | Tool |
|---|---|
| `python tools/roles/handoff.py -- frame x` | Bash |
| `$o = python tools/roles/handoff.py frame x`, and the same with `[string]` before it or no spaces | PowerShell |
| `"$PY" tools/roles/handoff.py frame x` | Bash |
| `uv run python tools/roles/handoff.py frame x` | Bash |
| `echo x \| xargs python tools/roles/handoff.py frame` | Bash |
| `eval "python tools/roles/handoff.py frame x"` | Bash |
| `cd tools/roles && python -m handoff frame x` | Bash |
| `$o = bash -c 'python tools/roles/handoff.py frame x'` | PowerShell |

The near-misses of AC4:

- `grep -rn 'handoff.py frame' help`, and `$h = rg 'handoff.py frame' help` in PowerShell
- `git commit -m "the writer runs handoff.py frame itself"`
- `python tools/memory-recall/query.py "why does handoff.py frame refuse"`
- `python -c "print('handoff.py frame')"`
- `python tools/roles/handoff.py render --role gov-prompt-writer --for gov-builder --build frame`
- `python tools/roles/handoff.py check <file>`, the file's path holding the word `frame`

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`scratch-guard self-test` · `spawn-guard self-test` · `memory hygiene` · `lexicon naming predicates` · `instruction render (one renderer of record)` · `docs` · `check-wiring self-test` · `hook destinations self-test` · `unattended-build self-test` · `verifier fan-out self-test` · `review-join self-test` · `recall floor` · `recall floor arms`

New arm: tools/hooks/scratch-guard.test.sh · covers AC1 AC2 · `run_shell_write` rows over planted pointer prompts of two prompt writers; staged by `checkFrameOrder` returning null, and by dropping the verb `render` · FLOOR_ASSERTIONS up by the rows added
New arm: tools/hooks/scratch-guard.test.sh · covers AC3 AC4 · the list of launch forms crossed with `gov-builder` and the main session, and the near-misses; staged by the predicate at base, against which each new form exits 0, and by an empty `HANDOFF_READERS` for the near-misses · FLOOR_ASSERTIONS up by the rows added
New arm: tools/hooks/scratch-guard.test.sh · covers AC5 · `run_shell_write` rows through `write_sw7_pointer` with each marker ending, and one with the marker on line two; staged by the reader at base, which admits the write with a witness · FLOOR_ASSERTIONS up by the rows added
New arm: tools/hooks/scratch-guard.test.sh · covers AC6 · two rows under `SG7_PROJECT`; staged by reading `data.cwd` alone, then by stopping at the first file found · FLOOR_ASSERTIONS up by the rows added
New arm: tools/hooks/scratch-guard.test.sh · covers AC7 · one row under `SG7_PRELOAD`; staged by a `catch` that sets null · FLOOR_ASSERTIONS up by the row added

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-22 · initial draft, from `2026-12-22-prompt-TOOL-aCountedHours-29-brief` item 1.
- rev-2 · 2026-12-22 · §4 The caller's own work order, The walker, The marker line, Inventory, Files touched ·
  folds two deviation records, with no design change:
  `2026-12-22-build-TOOL-aCountedHours-29-deviation-12` (the returned first line, the `env -S` body and the suite's helpers),
  `2026-12-22-build-TOOL-aCountedHours-29-deviation-13` (the records in the commit).

## 10. Reuse audit

The seam is `tools/hooks/scratch-guard.js#checkFrameCaller`, which TOOL-aCountedHours-26 built on
`scanCommandHeads`. The work order's marker as the thing that binds an agent was scouted in
`2026-10-25-build-TOOL-dBoundRoles-1-reuse-scout-b.md`. This build has no scout record of its own. The unit
extends what is there:

- `scanCommandHeads`, by one option, as `inline` and `reserved` were added before it.
- `readWorkOrderAllowance`, whose transcript lookup becomes `readAgentPrompt` and gains a second caller.
- `extractHandoffMarker`, `resolveRoleRoot`, `buildNativePath`, `buildComparablePath` and `buildBaseName`, unchanged.
- The suite's `run_shell_write`, `write_sw7_pointer` and `SG7_PRELOAD`.

`gotchas.py --for-paths` over the hook and its suite selects `caller-checked-but-not-its-argument`, answered
by S1, and `command-guard-reads-one-spelling`, answered by S3. It also selects
`floor-left-below-the-arms-it-guards`, answered by the floor in each arm line, and
`two-answers-to-one-question`, answered by the one transcript reader.

The recall query returned the review, both classes and TOOL-dBoundRoles-7, and no other reader of these
command forms.

Recall terms used: frame prompt-writer marker task-sha allowance scanCommandHeads agent_type transcript launcher eval checkFrameCaller readWorkOrderAllowance
