# TOOL-aCountedHours-31 — the frame guard reads quotes as the shell does, and walks a quoted word only where something runs it

**Status:** CLOSED · rev-2 · 2026-12-22 · node a · Tier-2 · base 5a2644f0 · streams tooling · order 6 · closes TOOL-aCountedHours-31

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-aCountedHours-31-1-acceptance-ledger.md](../build/2026-12-22-build-TOOL-aCountedHours-31-1-acceptance-ledger.md) | log | — |
| [2026-12-22-build-TOOL-aCountedHours-31-deviation-17.md](../build/2026-12-22-build-TOOL-aCountedHours-31-deviation-17.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-31-deviation-18.md](../build/2026-12-22-build-TOOL-aCountedHours-31-deviation-18.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-31-deviation-19.md](../build/2026-12-22-build-TOOL-aCountedHours-31-deviation-19.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-31-widen-7.md](../build/2026-12-22-build-TOOL-aCountedHours-31-widen-7.md) | widen | — |
| [2026-12-22-prompt-TOOL-aCountedHours-31-brief.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-31-brief.md) | research | — |
| [2026-12-22-prompt-TOOL-aCountedHours-33-fold.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-33-fold.md) | research | TOOL-aCountedHours-25 TOOL-aCountedHours-26 TOOL-aCountedHours-27 TOOL-aCountedHours-29 TOOL-aCountedHours-30 TOOL-aCountedHours-33 |
| [2026-12-22-review-TOOL-aCountedHours-31-diff-review-round3.md](../reviews/2026-12-22-review-TOOL-aCountedHours-31-diff-review-round3.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

The hook that reserves `handoff.py frame` refuses ordinary searches and record commands that only quote the
words. It also misses a real call that stands after an apostrophe in a comment. This unit repairs both, and
adds the test rows the second closing review found missing.

## 2. Scope (IN)

Each item names the review item it repairs, in `2026-12-22-review-TOOL-aCountedHours-29-diff-review-round2`.

- **S1** — M1. `scanHandoffCalls` walks a quoted word only where it stands after a program that runs its
  argument, a name of the new list `COMMAND_RUNNERS`. `HANDOFF_READERS` goes, with the two limits of the
  walk the new rule makes idle. Observed by AC1 and AC2.
  **Readers:** by name: `tools/hooks/scratch-guard.js`, `tools/hooks/README.md`, `tools/hooks/scratch-guard.test.sh`
  by value: NO VALUE READERS — `scanHandoffCalls` alone tests a word against the list.
- **S2** — H1. A new reader, `buildLexedView`, settles comments, escapes, here-strings, heredocs and quotes in
  one pass. `scanCommandHeads` uses it under `opts.words` alone. Observed by AC3, AC5 and AC6.
- **S3** — H1. A command naming the script and either verb, whose text ends inside a quote or a heredoc, is
  refused to every caller. Observed by AC4.
- **S4** — M2. Five rows reach the three untested refusals of `checkFrameOrder`. Observed by AC7.
- **S5** — L2. The suite derives the arms of `main` documented as failing closed and makes each one throw, the
  role-gate arm among them. Observed by AC8.
- **S6** — L1. The fixture of arm 28 holds a second commit of the unit's own, and the cut own list is asserted.
  Observed by AC9.
- **S7** — The hook's header, its comments and `tools/hooks/README.md` state the rule, the list and the escapes.
  Observed by AC10.

## 3. Non-goals (OUT)

- M3, the four live-spawn criteria. The main loop runs them.
- `checkRoleGate`'s reading of a PowerShell assignment, which is the ask TOOL-aCountedHours-32.
- Any change to `buildCommandView` or `readHeredocBodies`, or to a verdict of another arm. Those arms keep the
  blindness of H1.
- Step 3 of the review's L2 fix, two lines in `memory/gotchas/observed-by-claim-no-arm-discharges.md`. The brief
  leaves it out, and a memory record is the main loop's to write. The line M1 asks for already stands in
  `memory/gotchas/command-guard-reads-one-spelling.md`.
- A new message key, or a new text in `tools/hooks/instructions.toml`.
- Any change to `tools/roles/handoff.py`. L1 is a test gap alone.
- A hand edit of a kit version. The lander mints versions at the landing.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| Every quoted word holding whitespace is walked, but for a reader's, a launched script's and an inline program's | `tools/hooks/scratch-guard.js#scanHandoffCalls` |
| Quotes are paired before a comment is blanked, with no here-string and no escape outside quotes | `tools/hooks/scratch-guard.js#buildCommandView` |
| The Bash comment is blanked afterwards, in the walker | `tools/hooks/scratch-guard.js#scanCommandHeads` |
| `opts.words` is passed by the frame caller's walk alone | `tools/hooks/scratch-guard.js#scanHandoffCalls` |
| The bound of 1 cuts the drift list, and the own list holds one commit | `tools/roles/render_agents.py#check_orienting_arm` |

A draft in the scratchpad was run against the hook at `c1c1b06d` on 2026-12-22. It gave every verdict that AC1 to
AC6 ask for. The draft is no part of the tree, and the builder writes its own.

### The walk

`COMMAND_RUNNERS` holds `eval`, `iex`, `invoke-expression`, `start-process`, `trap`, `env`, `watch`, `ssh`, `su`,
`sg`, `bash`, `sh`, `dash`, `zsh`, `ksh`, `pwsh`, `powershell` and `cmd`. `xargs` stays off it, so
`xargs grep '…'` passes, and `xargs bash -c '…'` is caught by `bash`.

For each entry of `scanCommandHeads`, `scanHandoffCalls` does this:

1. The script-word test stays as it is, now for every head.
2. An entry that is `launched` or carries `inline` is walked no further, as today.
3. The first word of `argv` whose `buildBaseName` is on the list is found. Each later word holding whitespace is
   walked as a command of its own. With no such word, none is walked.

Only words after the runner are walked, so `grep 'handoff.py frame x' bash` passes. Three things then go:

- `HANDOFF_READERS`. Nothing else needs it: a quoted word of a search is no longer walked at all.
- The test that a word is shorter than its command. A word after another word always is.
- The test for an unquoted substitution in the word. The walk of such a word finds the call its own scan found.

One verdict changes with the list. An unquoted `handoff.py frame` after `echo`, `git` or `grep` is refused, where
it was admitted. The remedy is the one the README states today, to quote it. The replay below met no such command.

### The view

`buildLexedView(cmd, tool)` returns `{ view, open }`. The view has the length of <cmd>, so offsets hold. It is one
left-to-right pass over a table, `LEX_RULES`, with one row for the shell and one for PowerShell.

| Token | Bash | PowerShell | In the view |
|---|---|---|---|
| Line continuation | a backslash before a newline | a backtick before a newline | blank |
| Escape outside quotes | a backslash and any character | a backtick and any character | the escape sign kept, the character a `_` |
| Comment | `#` opening a word, to the line's end | the same, and `<# … #>` | blank |
| Single quotes | `'…'`, and `$'…'` with its backslash escapes | `'…'` | the quotes kept, the text blank |
| Here-string | none | `@'` or `@"` ending its line, to `'@` or `"@` opening a line | the quotes kept, the text blank |
| Double quotes | backslash escapes, a backtick pair as one unit, a backtick with no partner run to the text's end | backtick escapes | the quotes kept, the text blank |
| Heredoc | `<<` or `<<-` and its tag, quoted or not | none | the body and its last line blank |

- A `#` opens a word at the start of the text, after whitespace and after one of `;|&()<>`. PowerShell adds
  `{`, `}` and `,`.
- `$(` inside double quotes starts command text again, to its own `)`, and the pass reads it by the same rules.
  `git commit -m "$(cat <<'EOF' … EOF … )"` is the daily form that needs it. Its text stays blank.
- A doubled quote needs no rule. It reads as two quoted runs side by side, and the pairing holds.
- `<<<` opens no heredoc. Nor does `<<` inside a `(( ))`, where it is a shift: read as an opener, it would leave
  every later line in a heredoc that never ends. A tag's line must equal the tag, with leading tabs allowed after
  `<<-` and a CR allowed at its end. The newline that ends the opener's line stays, since it parts two commands.
- `open` is true where the text ends inside a quote, inside a `$(` in double quotes, or before a heredoc's last
  line. A tag with no newline after it is not open.

In `scanCommandHeads`, `opts.words` selects this view in place of `buildCommandView` and of the Bash comment and
continuation cuts after it. An open text yields one entry, `{ text: cmd, open: true }`, and nothing else. Every
other caller takes today's path. The walk recurses with its options, so a substitution, a block and a `-c` body
are each read by the same pass.

### An open text

The test for the words `handoff`, and `frame` or `render`, becomes a function, `checkHandoffText`. It still stands
first in `checkFrameCaller`, so a fault in the walk holds no other command. `scanHandoffCalls` keeps an open entry
only where that entry's own text passes it.

`checkFrameCaller` refuses an open entry to every caller, the prompt writer included. It puts the reason in
parentheses after the command, as it does for a throw: `a quote or a heredoc in it is left open, so its calls
cannot be told from its text`.

### What the replay showed

The draft and the hook at `c1c1b06d` were run over the shell commands recorded in this machine's transcripts of
this repository, on 2026-12-22. These figures are PINNED at that run.

| Measure | Count |
|---|---|
| Distinct commands | 101,641 |
| Commands naming the script and a verb | 1,527 |
| Of those, admitted before and refused now | 0 |
| Of those, refused before and admitted now | 3 |
| Of those, refused by both, each a real call | 2 |
| Commands read as open, PINNED 2026-12-22 | 4 by the draft, 8 by the built hook |

The draft's four share a form, `python3 - <<'EOF' || python - <<'EOF'` with one body. Bash does leave the second
heredoc open there. The built hook reads four more, searches that quote three backticks. A backtick with no partner
in double quotes runs to the end of the text, so the command is open. `bash -n` refuses such a command with an
unexpected end of file, so it runs nothing. None of the eight names the script. The longest pass took under 3 ms.

### What still escapes, and what is refused in error

The header's list and the README's stay equal. These entries change:

- `a reader head that runs its argument` becomes a program off `COMMAND_RUNNERS` that runs its argument, such as
  `git -c alias.x='!...'` or `parallel`, and a shell held in a variable, `"$SH" -c "…"`.
- The heredoc entry gains a substitution inside a heredoc's body.
- A new entry: a runner's quoted text is read by the rules of the tool that holds it, so a quote of the other
  shell's kind in it can hide a call.

Both texts also name what is refused in error: the unquoted words in any command, the quoted words after a runner
that only prints or searches them, and a command left open.

### The suite

- `SG26_FORMS` gains the eight forms of AC2, and `SG26_NEAR` the commands of AC1, its `Set-Content` row spelled as
  AC1 states.
- A new list holds each quoting form of AC3 and AC4 once, with a mark where the call stands. The loop puts `frame`
  there for the main session and `gov-builder`, and `render --framed-by` for the prompt writer.
- One node program calls `checkFrameCaller` over a typed list of all 18 runners, each as `xargs <runner> -c
  "<call>"`, and prints rows `check_program_rows` counts. A name cut from the hook's list reds its row.
- `run_writer` carries the rows of AC5 and AC7, over `write_sw7_pointer`. The second marker of AC7 goes through
  that helper's line-ending argument.
- The row for a throw in the frame check stays, since it faults the walk and not the payload.

The check of S5 is a second node program, and its rows are derived:

1. It reads the hook's source and takes the body of `main`.
2. For each `//` line holding `FAILS CLOSED`, the next `check…(` or `runFreeAction(` after it is that arm.
   `runFreeAction` stands for `checkFreeAction`. The set today is `checkDriverRead`, `checkRouted`,
   `checkFreeAction`, `checkRoleGate`, `checkFrameCaller` and `checkShellWrites`.
3. For each arm it runs the hook over four payloads, under a preload that wraps the parsed payload in a `Proxy`.
   A read of the payload throws while that arm is on the stack. The payloads are a main-session `Grep`, a
   main-session `Edit`, a `gov-builder` Bash `ls`, and a main-session Bash `handoff.py frame` call.
4. The arm's row passes where at least one payload exits 2 with the stub's own words in stderr.

A new arm documented as failing closed gets its row with no edit, and reds where nothing makes it throw. An arm
whose comment loses the words drops a row, which the floor catches. A trial over the hook at `c1c1b06d` found the
six arms. With the role-gate `catch` set to null, that arm's row had no exit 2.

### Arm 28

After the unit's own first commit, the fixture commits a second one whose subject names `PLAY-aFixture-1` alone and
which touches `src/moved.py`. Three expectations move:

- The own list reads 2, newest first, and the drift list stays at 3.
- With a bound of 1 the block has 13 lines (DERIVED). The own list's cut line opens `… and 1 more; git log --oneline ` and
  ends `, the others too`.
- The spec with no unit id lists 5 commits (DERIVED) as drift.

A trial of this fixture passed. It failed with the tail cut from `handoff.py`, and with the own list unbounded.

### Inventory

| Name | Kind | Cell | Lexicon answer |
|---|---|---|---|
| `buildLexedView` | function in `tools/hooks/scratch-guard.js` | `js.function` | OK |
| `checkHandoffText` | function in `tools/hooks/scratch-guard.js` | `js.function` | OK |
| `LEX_RULES`, `COMMAND_RUNNERS` | constants in `tools/hooks/scratch-guard.js` | none declared | not graded |
| `open` | field of a `scanCommandHeads` entry | none declared | not graded |

Each answer is `python tools/lexicon/lexicon.py --suggest <name> --as js.function`, run on 2026-12-22.

### Rollout

Live at the merge, with no switch. The hook runs from the working tree, so a half-made edit can refuse the
builder's own calls. The builder checks the file with `node --check` after each edit, or edits a scratch copy first.

### Files touched (estimate)

- `tools/hooks/scratch-guard.js`
- `tools/hooks/scratch-guard.test.sh`
- `tools/hooks/README.md`
- `tools/roles/render_agents.py`
- `memory/map/generated/symbols.json`

The pass commit also carries the unit's own records and the indexes the pre-commit hook asks for.

### Alternatives rejected

- **A longer list of readers.** Readers are an open set. The review found `ack`, `zgrep`, `sls` and more.
- **Keeping `HANDOFF_READERS` for its unquoted words.** It buys one form the replay never met, for a second list.
- **`xargs` on the runner list.** It would refuse `xargs grep '…'`, which the review requires to pass.
- **Repairing `buildCommandView` for every reader.** It would move verdicts of the gate, write and leak arms,
  which the brief keeps byte for byte.
- **Refusing on an odd count of quotes alone.** Two apostrophes in comments around the call pair up and pass it.
- **A typed table of arms and their throw rows.** A new arm would be missed by whoever forgot the table.

## 5. Production-readiness checklist

- security — No new write path. The guard sees calls it missed, and gives up the calls named as new escapes. It
  stops a wrong command and not a determined evader.
- perf / scale — A command that lacks the words pays one text test, as today. The pass is linear but for a
  heredoc's line search.
- error / empty / loading states — An open text refuses with its reason. A throw refuses every caller, as today.
- observability — The refusal shows the caller, the command and the reason.
- risks — A misread quote refuses a sound command. The replay found none, and AC11 runs it again on the build.
- testing — One suite and one self-test arm gain rows. Every criterion is a direct probe.
- migration — N/A: no stored shape changes.
- user docs — `tools/hooks/README.md`. `help/roles.md` says who may run `frame` and names no command form, so it
  stays true.

## 6. Acceptance criteria

The first seven are Node probes in the scratchpad that require `tools/hooks/scratch-guard.js` and call
`checkFrameCaller`. A pass types no `frame` command in a shell, since the hook refuses it. Planted transcripts and
prompt files lie in a fixture repository under `%TEMP%`. "Both callers" are the main session and `gov-builder`.

- **AC1** — When both callers run each near-miss below, `checkFrameCaller` returns null. The suite's `Set-Content` row
  writes a variable path and a value opening with a variable. The shell-write arm places both operands of the plain
  form below, so a role agent's row would print the allowance witness and its stderr would not be empty. The pass's
  own probe of `checkFrameCaller` runs the plain form.
  Red when: every quoted word is walked, as the hook at `c1c1b06d` does.
- **AC2** — When both callers run each form of the table of TOOL-aCountedHours-29's AC3, each of the eight forms
  below, and `xargs <runner> -c "<call>"` for each name of `COMMAND_RUNNERS`, `checkFrameCaller` returns a `deny`.
  Red when: a name is cut from `COMMAND_RUNNERS`, or basenames are compared with their path.
- **AC3** — When both callers run each quoting form below around a `frame` call, `checkFrameCaller` returns a
  `deny`. It does too for `gov-prompt-writer` with `render --role gov-builder --framed-by a1` in its place.
  Red when: `scanCommandHeads` takes `buildCommandView` under `opts.words`, which admits each form but the two
  with a heredoc.
- **AC4** — When either caller or the prompt writer runs a call after a single quote, a double quote or a heredoc
  that never ends, `checkFrameCaller` returns a `deny` holding `is left open`. For `echo "it` with neither word it
  returns null.
  Red when: the open entry is dropped.
- **AC5** — When `gov-prompt-writer` runs `frame` on its own work order over a planted transcript,
  `checkFrameCaller` returns null. The framing holds an apostrophe, a double quote, a `#` and the words
  `handoff.py render`. It comes on a Bash heredoc, and on a PowerShell `@'` here-string, piped and by a variable.
  Red when: the text of a heredoc or a here-string is read as commands.
- **AC6** — When a probe loads the hook as `git show c1c1b06d` prints it and the built one, `buildCommandView`, and
  `scanCommandHeads` with no `words`, give equal answers over every command of AC1 to AC4, in both tools.
  Red when: the new view is used without `opts.words`.
- **AC7** — When `gov-prompt-writer` runs `frame`, `checkFrameCaller` returns a `deny` with the text shown, for
  each case of the third table below.
  Red when: `marks.length`, the first-line test, the role test, the no-root return or the read `catch` is cut.
  Each cut admits its own case or loses its text.
- **AC8** — When the derived check of S5 runs over `tools/hooks/scratch-guard.js`, it prints one passing row for
  each of the six arms. `checkRoleGate`'s refusal holds `the role-gate arm threw`.
  Red when: the `catch` around `checkRoleGate` in `main` sets null.
  figure: the six arms are DERIVED from the source at each run.
- **AC9** — When a Python probe calls `check_orienting_arm` with `roles_lib.read_policy_setting` bound to answer
  None, `fail` ends empty and `n` above zero.
  Red when: `, the others too` is cut from `render_spec_drift`, or its own list is printed unbounded.
- **AC10** — When `grep -c COMMAND_RUNNERS tools/hooks/README.md` runs it prints at least 1, and
  `git grep -c HANDOFF_READERS -- tools` prints nothing. The header and the README list the same escapes.
  Red when: a text still names the reader list.
- **AC11** — When a probe replays the recorded shell commands of this machine's transcripts of this repository
  through the hook at `c1c1b06d` and the built one, each command admitted before and refused now is a real call
  or an open text. The unit's own probes aside, there is none.
  Red when: the pass misreads a daily quoting form.
  cost: about 20 seconds (PINNED 2026-12-22).
  fixture: the transcripts under the user's Claude folder; a machine with none cannot observe this. The probe
  prints counts and the changed commands only, and no transcript text enters the tree.

The near-misses of AC1, beside the eight `SG26_NEAR` holds today:

| Kind | Commands |
|---|---|
| Bash search | `git ls-files \| xargs grep -n 'handoff.py frame'` · `find . -name '*.md' -exec grep -l 'handoff.py frame' {} +` · `zgrep 'handoff.py frame' x` · `ack 'handoff.py frame' x` |
| PowerShell search | `gci \| sls 'handoff.py frame'` · `gc x \| findstr "handoff.py frame"` |
| PowerShell comparison | `gc x \| Where-Object { $_ -match 'handoff.py frame' }` · `if ($s -cmatch 'handoff.py frame') { 1 }` · `if ($s -eq 'handoff.py frame') { 1 }` · `$s -replace 'handoff.py frame x','y'` |
| Bash comparison | `[ "$x" = "handoff.py frame x" ]` · `[[ $x == 'handoff.py frame' ]]` · `case $x in 'handoff.py frame x') echo y;; esac` · `for p in 'handoff.py frame' b; do grep $p x; done` |
| Write or message | `Set-Content a.md -Value "handoff.py frame x"` · `Write-Error "handoff.py frame x"` · `"$GIT" commit -m "handoff.py frame x"` · `$N --text "handoff.py frame x"` |
| Script argument | `./tools/ask.sh "why does handoff.py frame refuse"` · `"$PY" tools/memory-recall/query.py "why does handoff.py frame refuse"` |
| Commit by heredoc | `git commit -m "$(cat <<'EOF' … EOF … )"`, its message holding an apostrophe and the words |

The eight forms of AC2, `F` standing for `python tools/roles/handoff.py frame x`:

- `xargs bash -c 'F'` · `find . -name x -exec sh -c 'F' \;` · `zsh -c "F"` · `/bin/zsh -c "F"`
- `/usr/bin/env -S "F"` · `watch "F"` · `pwsh -Command "F"` · `cmd /c "F"`

The quoting forms of AC3, `F` standing for the call and `⏎` for a newline:

| Tool | Forms |
|---|---|
| Bash | `# it's a frame ⏎ F` · `# don't retry ⏎ F` · `# don't ⏎ F ⏎ # can't` · `printf %s don\'t \| F` · `echo $'don\'t'; F` |
| Bash | `echo "$(echo "it's")"; F` · a heredoc whose body holds an odd quote, then `F` · the same inside `"$( )"`, then `; F` |
| PowerShell | `# don't retry ⏎ F` · `# don't ⏎ F ⏎ # can't` · `<# don't #> F` · ``Write-Output don`'t; F`` · ``Write-Output "a `" b"; F`` |
| PowerShell | a `@'` here-string holding `it's`, piped to `F`, and assigned first · a `@"` here-string holding one `"`, piped to `F` |

The cases of AC7:

| Case | Text |
|---|---|
| The marker's role is `gov-spec-writer` | `does not open with the one marker` |
| A line stands before the marker | `does not open with the one marker` |
| A second well-formed marker stands on a later line | `does not open with the one marker` |
| The `cwd` is in no checkout, with no `CLAUDE_PROJECT_DIR` | `no checkout root was found` |
| The work order is removed before the call | `cannot be read under` |

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`scratch-guard self-test` · `roles render selftest` · `memory hygiene` · `lexicon naming predicates` · `hook destinations self-test` · `verifier fan-out self-test` · `review-join self-test` · `policy fixtures` · `recall floor` · `recall floor arms`

New arm: tools/hooks/scratch-guard.test.sh · covers AC1 AC2 · the new lines of `SG26_FORMS` and `SG26_NEAR`, and the program over the 18 runners; the near-misses staged by the walker at `c1c1b06d`, where each exits 2, and the forms by an empty `COMMAND_RUNNERS` · FLOOR_ASSERTIONS up by the rows added
New arm: tools/hooks/scratch-guard.test.sh · covers AC3 AC4 · the quoting forms crossed with both verbs; staged by `buildCommandView` in place of the new view, and the open forms by a dropped open entry · FLOOR_ASSERTIONS up by the rows added
New arm: tools/hooks/scratch-guard.test.sh · covers AC5 AC7 · `run_writer` rows; AC5's staged by the heredoc and here-string rules cut, AC7's by each condition cut alone · FLOOR_ASSERTIONS up by the rows added
New arm: tools/hooks/scratch-guard.test.sh · covers AC8 · the program that derives the arms and makes each throw; staged by the role-gate `catch` set to null · FLOOR_ASSERTIONS up by six
New arm: tools/roles/render_agents.py · covers AC9 · arm 28's second own commit and its cut own list; staged by the tail cut, then by the own list unbounded · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-22 · initial draft, from `2026-12-22-prompt-TOOL-aCountedHours-31-brief`.
- rev-2 · 2026-12-22 · §4 The view, What the replay showed, The suite · AC1 · folds three deviation records, with no
  design change:
  `2026-12-22-build-TOOL-aCountedHours-31-deviation-17` (an odd backtick in double quotes reads as open),
  `2026-12-22-build-TOOL-aCountedHours-31-deviation-18` (a shift in double parentheses opens no heredoc),
  `2026-12-22-build-TOOL-aCountedHours-31-deviation-19` (the `Set-Content` row holds variables).

## 10. Reuse audit

The seam is the `words` option of `scanCommandHeads` in `tools/hooks/scratch-guard.js`, which
TOOL-aCountedHours-29 added for this one reader. This build has no scout record. No existing seam fits the pass
itself: `buildCommandView` is read by the other arms, which the brief keeps as they are, `readTokenAt` reads one word, and
`readHeredocBodies` finds a tag inside a comment or a quote. The rest extends what is there:

- `scanHandoffCalls`, `checkFrameCaller` and `buildBaseName`.
- The suite's `SG26_FORMS`, `SG26_NEAR`, `run_writer`, `write_sw7_pointer`, `SG7_PRELOAD` and `check_program_rows`.
- `check_orienting_arm`, whose `write_commit` makes the second commit.

`gotchas.py --for-paths` over the touched files selects `command-guard-reads-one-spelling`, answered by S1 and S2,
and `fixture-passes-by-finding-nothing`, answered by S6. It selects `floor-left-below-the-arms-it-guards`, answered
by the floor in each arm line. The class `a-view-fix-trades-one-blindness-for-another` asks for old and new verdicts
side by side in both directions, which AC6 and AC11 are.

Recall terms used: scratch-guard buildCommandView here-string heredoc quote-pairing frame-caller near-miss executor scanHandoffCalls lexer fail-closed
