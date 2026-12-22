# TOOL-aCountedHours-33 — the frame guard judges every reading of an unclear comment sign, and a runner counts only where it runs its argument

**Status:** CLOSED · rev-2 · 2026-12-22 · node a · Tier-2 · base 5a2644f0 · streams tooling · order 7 · closes TOOL-aCountedHours-33

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-aCountedHours-33-1-acceptance-ledger.md](../build/2026-12-22-build-TOOL-aCountedHours-33-1-acceptance-ledger.md) | log | — |
| [2026-12-22-build-TOOL-aCountedHours-33-deviation-20.md](../build/2026-12-22-build-TOOL-aCountedHours-33-deviation-20.md) | deviation | — |
| [2026-12-22-build-TOOL-aCountedHours-33-widen-8.md](../build/2026-12-22-build-TOOL-aCountedHours-33-widen-8.md) | widen | — |
| [2026-12-22-prompt-TOOL-aCountedHours-33-1-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-33-1-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-aCountedHours-33-3-spec-writer.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-33-3-spec-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-aCountedHours-33-brief.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-33-brief.md) | research | — |
| [2026-12-22-prompt-TOOL-aCountedHours-33-fold.md](../prompts/2026-12-22-prompt-TOOL-aCountedHours-33-fold.md) | research | TOOL-aCountedHours-25 TOOL-aCountedHours-26 TOOL-aCountedHours-27 TOOL-aCountedHours-29 TOOL-aCountedHours-30 TOOL-aCountedHours-31 |

<!-- /gen:spec-records -->

## 1. Goal

The hook that reserves `handoff.py frame` still misses calls behind an unusual `#`, a quoted `case` or a
parenthesised PowerShell argument. It also refuses searches that only name a shell. This unit closes the ten items
of the third review round, by a rule that fails safe where one covers the item.

## 2. Scope (IN)

Each item names the review item it closes, in `2026-12-22-review-TOOL-aCountedHours-31-diff-review-round3`.

- **S1** — H1 and M3, by the fail-safe rule. `buildLexedView` reads a command that holds a `#` twice, once with
  every unclear `#` a comment and once with it text. A call in either reading is judged, and the command is open
  only where both readings end open. Observed by AC1, AC2 and AC4.
  **Readers:** by name: `tools/hooks/scratch-guard.js`
  by value: NO VALUE READERS — the field `opens` of `LEX_RULES`, which `unclear` replaces, is read by
  `buildLexedView` alone.
- **S2** — M2, by its own rule. `buildLexedView` knows the `)` that ends a `case` pattern. Observed by AC1 and AC2.
- **S3** — M1, by its own rule. A name of `COMMAND_RUNNERS` counts as the command's head, or where a command option
  follows it. Observed by AC1 and AC2.
- **S4** — H2, by its own rule. In PowerShell the words inside a `( )` are also words of the command the
  parenthesis follows. Observed by AC1 and AC2.
- **S5** — M5 and L2. Every branch of the lexer, and the cut to the words after the runner, has a row that reds with
  it cut. Observed by AC3 and AC6.
- **S6** — M4 and L3. The closed-arms check holds each arm to its callers and to its own text. Observed by AC8.
- **S7** — L1, by documentation and one row. The hook's header, its comments and `tools/hooks/README.md` state the
  rules, the escapes and the false refusals. Observed by AC1 and AC9.

## 3. Non-goals (OUT)

- The four live-spawn criteria of units 25, 26, 27 and 30. The main loop runs them.
- `checkRoleGate`'s reading of a PowerShell assignment, which is the ask TOOL-aCountedHours-32.
- Any change to `buildCommandView` or `readHeredocBodies`, or to a verdict of another arm.
- Any change under `tools/roles/`, a new message key, or a text in `tools/hooks/instructions.toml`.
- A model of the PowerShell parser's modes, and a fold of its typographic quotes.
- A table of carriers such as `sudo` and `docker exec`. Section 4 says why.
- `memory/gotchas/command-guard-reads-one-spelling.md`. It already holds the lines round 3 asks for.
- A hand edit of a kit version. The lander mints versions at the landing.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| A `#` is judged by the one character before it | `tools/hooks/scratch-guard.js#buildLexedView` |
| The first unbalanced `)` ends a quoted `$( )` | `tools/hooks/scratch-guard.js#buildLexedView` |
| Any word of a command counts as a runner | `tools/hooks/scratch-guard.js#scanHandoffCalls` |
| A command ends at each `(`, so a runner's parenthesised argument is another command | `tools/hooks/scratch-guard.js#scanCommandHeads` |
| `opts.words` is passed by the frame caller's walk alone | `tools/hooks/scratch-guard.js#scanHandoffCalls` |
| The closed-arms check passes an arm on any one refusal | `tools/hooks/scratch-guard.test.sh#check_closed_arms` |

A draft was built in the scratchpad on a copy of the hook at `1c2b83e7`, on 2026-12-22. It gave every verdict that
AC1 to AC8 ask for. The draft is no part of the tree, and the builder writes its own.

### Which rule closes which item

| Item | Closed by |
|---|---|
| H1, M3 | the fail-safe rule, both readings of an unclear `#` |
| M2 | its own rule. A second reading cannot admit the two searches M2 names, since the wrong reading finds a call in them |
| M1, H2 | one rule each, built together |
| M4, M5, L2, L3 | rows and the repaired check |
| L1 | documentation and one row |

### Two readings

`buildLexedView(cmd, tool, hashText)` takes the reading as its third argument. A `#` outside quotes is one of three:

| Kind | Bash | PowerShell | Read as |
|---|---|---|---|
| Clear | at the start, or after whitespace, `;`, <code>&#124;</code> or `&` | the same | a comment in both readings |
| Unclear | after `(` or `)`, and a clear one inside an unquoted `${ }` | after any other character, and the same | a comment without `hashText`, text with it |
| Text | after any other character | none | text in both |

- `LEX_RULES` holds the unclear characters per tool in the field `unclear`, which replaces `opens`. The clear set is
  one pattern for both tools.
- An unquoted `${` raises a count and a `}` lowers it, so a `#` in `${line%% #*}` is unclear.
- The PowerShell row needs no list. Every `#` that is not clear is read both ways.

`scanCommandHeads` hands `opts.hashText` on. Its own recursion spreads the options, so a substitution, a block and a
`-c` body are read in the same reading.

`scanHandoffCalls(cmd, tool)` keeps its name and its answer. Its present body moves to
`scanHandoffReading(cmd, tool, hashText)`, which recurses into itself with the same reading. The wrapper does this:

1. It runs one reading where <cmd> holds no `#`, and both elsewhere.
2. It answers every call that either reading found.
3. It adds one `open` entry only where every reading holds one.

So the walk costs at most twice what it did, at any depth. The reading unit 29 shipped is not a third: it pairs an
apostrophe in a clear comment, and no row needs it.

### The `case` pattern

This rule is for the shell alone, as the field `cases` of its `LEX_RULES` row. `scanCode` keeps a stack of the
depths at which a `case` stands open.

- The word `case` pushes the present depth, and `esac` pops. Each counts only at command position. That is where the
  view's text since the last `;`, `|`, `&`, `(`, `)` or newline holds nothing but words of `SHELL_RESERVED_WORDS`.
  A look back of 200 characters bounds the cost.
- A `)` at the depth on top of the stack ends a pattern. It closes no substitution and lowers no depth.
- A pattern written `(a)` balances, since its `(` raised the depth.

### The runner

`scanHandoffReading` finds where the walked words start:

1. The entry's first word is a runner: every later word holding whitespace is walked.
2. Elsewhere, a later word is a runner, and a word after it is a command option. The words after that option are
   walked.
3. Neither holds: none is walked.

A command option matches the constant `COMMAND_OPTION`, `/^(?:-[a-z]*c|-command|\/\/?c)$/i`. Git Bash spells the
option of `cmd` with two slashes. Other words may stand between the runner and the option, so `su bob -c` and
`bash -o pipefail -c` are read.

### The parenthesised argument

In `scanCommandHeads`, under `opts.words` and for PowerShell, a segment that a `(` ends takes more words. They are the
tokens of the view from that `(` to its matching `)`, or to the end, read from the original text as the others are.
The inside is still scanned as commands of its own, so this adds words and hides none. `@(` ends a segment the same
way. A `$( )` is one word already, and its text is walked.

### Two branches that go

- The `<<<` exception of `scanCode`. The heredoc pattern cannot match a third `<`, so stepping two characters is
  enough.
- The line `if (nested) open = true`. `scanDouble` sets the same answer when its text ends.

### What the replay showed

The draft and the hook at `1c2b83e7` were run over the shell commands in this machine's transcripts of this
repository, on 2026-12-22. These figures are PINNED at that run.

| Measure | Count |
|---|---|
| Distinct commands | 102,155 |
| Commands naming the script and a verb | 1,573 |
| Of those, admitted before and refused now | 0 |
| Of those, refused before and admitted now | 0 |
| Of those, refused by both | 2 |
| Commands of the first row read as open | 8 |

### What still escapes, and what is refused in error

The header's list and the README's stay equal. These escapes are added:

- A runner behind another program with no command option after it, `sudo ssh host "..."` or `xargs env -S "..."`.
- A command holding both kinds of unclear `#`, one a comment and one text, where neither reading alone shows the
  call: `echo ${x}#y; <call>; $z = "a"#don't`.
- In PowerShell, a call between typographic quotes that each hold an ASCII quote, `echo ‘a"b’; <call>; echo ‘c"d’`.
- In PowerShell, a runner's second parenthesis, `iex ($a) ("...")`, and a script block inside its parenthesis.

These false refusals are added:

- A call named in a comment that opens straight after a parenthesis, `(# handoff.py frame x`. A space cures it.
- The quoted words after a word that spells a runner and a command option, as in `rg -t sh -c "handoff.py frame"`.
- In PowerShell, the quoted words of another command in the parentheses after a runner, or in those of an `if` or an
  assignment whose first command is a runner, `iex ((gc x) + (rg "handoff.py frame x"))`. The parenthesis rule takes
  every word up to the matching parenthesis. That command on a line of its own cures it.
- In PowerShell, a command naming both words whose typographic quotes hold an odd ASCII quote, `“it's”`.

### The suite

The rows below join the three tables. `%CALL%` is the table's own mark, `F` stands for `$sg26_frame`, `C` for the
`check` call of `$sg26_handoff` that `SG26_NEAR` holds, `⏎` for a newline, `⇥` for a tab and `␍` for a CR. The
suite spells no kit path.

`SG31_QUOTES`, eighteen rows by three callers:

```text
Bash;v=${line%% #*}; %CALL%
Bash;v=${l/ #/}; %CALL%
Bash;while read l; do [[ $l =~ ^(#|$) ]] && continue; %CALL%; done < f
Bash;echo $(date)#t; %CALL%
PowerShell;echo ${x}#y; %CALL%
PowerShell;echo $($x)#don't⏎%CALL%⏎# don't
PowerShell;$x = "a"#don't⏎%CALL%⏎#can't
PowerShell;$x = $a.b#don't⏎%CALL%⏎#can't
Bash;v="$(case $x in a) echo "it's";; esac)"⏎%CALL%⏎# don't
Bash;v="$(case $x in a) echo "it's";; esac)"; %CALL% # it's
Bash;v="$( (case $x in a) echo "it's";; esac); echo "it's")"⏎%CALL%⏎# don't
Bash;(# don't⏎%CALL%⏎# can't⏎)
Bash;echo a;# don't⏎%CALL%⏎# can't
Bash;echo "`echo "it's"`"; %CALL%
Bash;echo 'a\'; %CALL%
Bash;echo a#b; %CALL%
Bash;[ $# -gt 0 ] && %CALL%
PowerShell open;@'⏎x⏎%CALL%
```

`SG26_FORMS`, thirteen rows by three callers. The two split calls break between the script and `frame x`:

```text
PowerShell;iex ("F")
PowerShell;Invoke-Expression("F")
PowerShell;iex ($p + "F")
PowerShell;iex ((Get-X) + "F")
Bash;docker exec c sh -c "F"
Bash;"$R" bash -lc "F"
Bash;git bisect run bash -c "F"
Bash;sudo su bob -c "F"
Bash;winpty cmd //c "F"
PowerShell;gci | xargs pwsh -Command "F"
Bash;the call split by a backslash and a newline
PowerShell;the call split by a backtick and a newline
PowerShell;iex “F”
```

`SG26_NEAR`, twenty-three rows by two callers:

```text
Bash;rg -c -t sh "handoff.py frame"
Bash;grep -rn -e bash -e "handoff.py frame" tools
Bash;git log --grep env --grep "handoff.py frame"
Bash;git commit -m "fix tools/sh" -m "handoff.py frame is refused"
Bash;rg 'handoff.py frame x' -t bash -c
PowerShell;iex (gc x); git commit -m "handoff.py frame x"
Bash;v="$(case $x in a) echo "it's";; esac)"⏎grep 'handoff.py frame' f
Bash;v="$(case $x in a) echo "it's";; esac)"; echo "handoff frame"
Bash;v="$(echo in case; echo "it's")"; echo "handoff frame"
Bash;v="$(for a in b; do case $a in b) echo "it's";; esac; done)"; echo "handoff frame"
PowerShell;$x = "a"#don't⏎echo "handoff frame"
Bash;x=${a}; ls # F
Bash;echo $((1<<n))⏎C
Bash;cat <<-EOF⏎⇥it's⏎⇥EOF⏎C
Bash;cat <<EOF⏎⇥EOF⏎it's⏎EOF⏎C
Bash;cat <<EOF␍⏎it's␍⏎EOF␍⏎C
Bash;cat <<A <<B⏎x⏎A⏎it's⏎B⏎C
Bash;echo $((1+2)); cat <<E⏎it's⏎E⏎C
Bash;echo "a \" b"⏎C
Bash;echo "$( (echo a) ; echo "it's")"⏎C
PowerShell;if ($a) {# don't⏎}⏎C
PowerShell;foo a,# don't⏎C
Bash;cat <<<x⏎git log --grep 'handoff.py frame'
```

One near-miss of L2 is left out: ``grep 'handoff.py frame x' bash``. With M1 closed, no cut can red it. The row with
`-t bash -c` depends on the slice in its place. The forms the tables leave out share a branch with a row, and AC1 and
AC2 observe them.

`FLOOR_ASSERTIONS` rises by 139, to 1341 (DERIVED: 18 by 3, 13 by 3 and 23 by 2, over 1202).

### The closed-arms check

`check_closed_arms` still reads the arms from the hook's source. Each of the four payloads runs twice, untyped and as
`gov-builder`. A map typed in the program gives each arm its text and the callers it closes for:

| Arm | Text | Closes for |
|---|---|---|
| `checkDriverRead` | `the main-loop read arm threw` | untyped |
| `checkRouted` | `the write gate threw` | both |
| `checkFreeAction` | `the actions.free arm threw` | both |
| `checkRoleGate` | `the role-gate arm threw` | `gov-builder` |
| `checkFrameCaller` | `the check threw` | both |
| `checkShellWrites` | `the shell-write arm threw` | `gov-builder` |

An arm passes where, for each of its callers, one run exits 2 with the stub's words and the arm's text. An arm absent
from the map prints `FAIL`. The rows stay six.

### Inventory

| Name | Kind | Cell | Lexicon answer |
|---|---|---|---|
| `scanHandoffReading` | function in `tools/hooks/scratch-guard.js` | `js.function` | OK |
| `COMMAND_OPTION` | constant in `tools/hooks/scratch-guard.js` | none declared | not graded |
| `unclear`, `cases` | fields of a `LEX_RULES` row | none declared | not graded |
| `hashText` | parameter, and an option of `scanCommandHeads` | none declared | not graded |

The answer is `python tools/lexicon/lexicon.py --suggest <name> --as js.function`, run on 2026-12-22.

### Rollout

Live at the merge, with no switch. The hook runs from the working tree, so a half-made edit can refuse the builder's
own calls. The builder edits a scratch copy first, or checks the file with `node --check` after each edit.

### Files touched (estimate)

- `tools/hooks/scratch-guard.js`
- `tools/hooks/scratch-guard.test.sh`
- `tools/hooks/README.md`
- `memory/map/generated/symbols.json`

The pass commit also carries the unit's own records and the indexes the pre-commit hook asks for. The suite grows, so
its row in `memory/project/shell-role.txt` needs a widen record, as unit 31's did.

### Alternatives rejected

- **A longer list of characters before `#`.** Two rounds each found one more.
- **The parser's modes for PowerShell.** It needs a model of expressions and arguments. Two readings close every form
  M3 lists without one.
- **Two readings for `case` too.** The draft's old reading refuses the search M2 requires to pass.
- **Open where any reading is open.** It refuses M3's own near-miss.
- **The review's table of carriers.** The rule by command option passes every row round 3 names, over all its
  carriers, with no list to extend. It gives up a runner that is no shell behind a carrier. The replay met none.
- **Only options between the runner and its command option.** It loses `su bob -c`, which is refused today.
- **Walking every quoted word after a parenthesised runner.** It refuses the commit in `iex (gc x); git commit …`.
- **Folding typographic quotes.** The fold of the view alone admits a call refused today. The brief takes the
  documentation option.

## 5. Production-readiness checklist

- security — No new write path. The guard sees calls it missed, and gives up the calls named as new escapes. It stops
  a wrong command and not a determined evader.
- perf / scale — A command that lacks the words pays one text test, as today. One with a `#` is walked twice.
- error / empty / loading states — A command open in both readings refuses with its reason. A throw refuses every
  caller, as today.
- observability — The refusal shows the caller, the command and the reason.
- risks — A second reading can find a call that is only a comment's text. The replay found none, and AC5 runs it again
  on the build.
- testing — One suite gains rows. Every criterion is a direct probe.
- migration — N/A: no stored shape changes.
- user docs — `tools/hooks/README.md`. `help/roles.md` names no command form, so it stays true.

## 6. Acceptance criteria

The probes are Node programs in the scratchpad that require `tools/hooks/scratch-guard.js`. A pass types no `frame`
command in a shell, since the hook refuses it. A fixture repository lies under `%TEMP%`. "Both callers" are the main
session and `gov-builder`. "Refused" is a `deny` from `checkFrameCaller`, and "admitted" is null.

- **AC1** — When both callers run each hidden form of the first table below, and the `SG31_QUOTES` and `SG26_FORMS`
  rows of section 4, `checkFrameCaller` returns a `deny`. It does too for `gov-prompt-writer` with
  `render --role gov-builder` in place of `frame x`.
  Red when: the second reading, the `case` stack, the command option or the parenthesis rule is cut.
- **AC2** — When both callers run each command of the second table below, and the `SG26_NEAR` rows of section 4,
  `checkFrameCaller` returns null.
  Red when: any word that spells a runner counts, or a `case` pattern's `)` ends the substitution.
- **AC3** — When a probe runs every row that `SG26_FORMS`, `SG26_NEAR` and `SG31_QUOTES` hold at `1c2b83e7`, and
  `xargs <runner> -c "<call>"` for the 18 runners, `checkFrameCaller` gives each the verdict its table names.
  Red when: the command option is asked of a runner that heads its command.
- **AC4** — When either caller runs a call in a command that both readings leave open, `checkFrameCaller` returns a
  `deny` holding `is left open`. Where one reading alone ends open and neither holds a call, it returns null.
  Red when: the wrapper adds the open entry where any one reading holds it.
- **AC5** — When a probe replays the recorded shell commands of this machine's transcripts of this repository through
  the hook at `1c2b83e7` and the built one, each command admitted before and refused now is a real call. Each command
  refused before and admitted now is listed and judged in the ledger.
  Red when: a reading finds a call in the text of daily work.
  cost: about 20 seconds (PINNED 2026-12-22).
  fixture: the transcripts under the user's Claude folder; a machine with none cannot observe this. The probe prints
  counts and the changed commands only, and no transcript text enters the tree.
- **AC6** — When a probe cuts each branch of the third table below in a copy of the hook, one at a time, at least one
  row of `SG31_QUOTES`, `SG26_FORMS` or `SG26_NEAR` changes its verdict.
  Red when: a row that alone holds a branch is dropped.
- **AC7** — When a probe loads the hook at `1c2b83e7` and the built one, `buildCommandView`, and `scanCommandHeads`
  with no `words`, give equal answers over every suite row of AC1 to AC3, in both tools.
  Red when: a change acts without `opts.words`.
- **AC8** — When the program of `check_closed_arms` runs over `tools/hooks/scratch-guard.js`, it prints one passing row
  for each of the six arms.
  Red when: the catch of `checkFrameCaller` or of `runFreeAction` admits a typed caller, or the message keys of the
  role gate or the write gate are swapped with another's.
  figure: the six arms are DERIVED from the source at each run.
- **AC9** — When `grep -c COMMAND_OPTION tools/hooks/README.md` runs it prints at least 1. The header and the README
  list the same escapes and the same false refusals, each of section 4's among them.
  Red when: one text gains an entry the other lacks.
- **AC10** — When a probe feeds the whole hook the payload of each new suite row over a fixture repository, a refused
  row exits 2 with `rule — frame-caller`, and a near-miss exits 0 with an empty stderr.
  Red when: another arm answers the payload first, so the row would test that arm.

The hidden forms of AC1, beside the suite's rows:

| Item | Forms |
|---|---|
| H1 | PowerShell `echo ${env:X}#y; F` |
| H2 | `iex ("cd x; " + "F")` · `iex (-join "F")` · `Invoke-Expression ("{0}" -f "F")` · `iex (("F"))` · `iex @("F")` · `iex $($p + "F")` · `powershell -Command ("F")` |
| H2 | `Start-Process python -ArgumentList ("…/handoff.py frame x.md")` · `iex ("cd x" + ⏎ "F")` · `$o = iex ("F")` |
| M1 | `bash -c "F"` after each of `xargs`, `find . -exec`, `-execdir`, `-ok`, `-okdir`, `sudo`, `doas`, `winpty`, `wsl`, `setsid`, `stdbuf -oL`, `docker exec c`, `podman exec c`, `"$R"` |
| M3 | `<x>#don't ⏎ F ⏎ #can't`, `<x>` being `$x = $a[0]`, `$x = $a`, `$x = 5`, `$x = 1 +`, `$x = $i++`, `$x =`, `echo "a"`, `echo $a[0]` |
| M3 | `echo <w>; F`, `<w>` being `a#b`, `$a#b`, `a"q"#b`, `a]#b`, `--x=#b`, `5#b` |

The form of L1 with ASCII quotes inside typographic ones stays an escape, by the documentation option.

The commands of AC2, beside the suite's rows, `W` standing for `handoff.py frame`:

- `rg -t sh "W"` · `rg -t md "W"` · `ack --type sh 'W'` · `ack -e bash 'W'` · `echo bash "W"`
- `git ls-files | xargs rg -t sh 'W'` · `grep 'W x' bash`
- `gh issue create --label env --title "W"` · `git add tools/env "W"`

The branches of AC6:

| Part | Cuts |
|---|---|
| The `#` | the test of the character before it · no comment read · each reading alone · the second reading taking every `#` as text · the clear separators · `unclear` emptied, per tool · the count of `${`, its rise and its fall |
| The open answer | open where any reading is · no open entry kept |
| `case` | the rule itself · its command position · the reserved words before it · the pop at `esac` · a pattern read at depth 0 alone |
| Quotes | a continuation · an escape outside quotes, and inside double ones · `$(` and a backtick pair in double quotes · `$'…'`, and its escapes in every single quote · the open answer of each quote |
| PowerShell | the block comment · the here-string, and its open answer |
| Heredoc | the rule itself · the shift in `(( ))`, and the reset after it · the two-character step of `<<` · the tab strip, cut and in every heredoc · the CR strip · a second tag · an unquoted tag · its open answer |
| Depth | the depth test on a nested `)` |
| The parenthesis | the rule itself · its matching · its end |
| The runner | any word counting · the head alone · an option before the runner · the slice · an option directly after it alone · each of the three option spellings |

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`scratch-guard self-test` · `memory hygiene` · `lexicon naming predicates` · `hook destinations self-test` · `verifier fan-out self-test` · `review-join self-test` · `policy fixtures` · `recall floor` · `recall floor arms`

New arm: tools/hooks/scratch-guard.test.sh · covers AC1 AC4 AC6 · the new rows of `SG31_QUOTES` and `SG26_FORMS`; staged by the hook at `1c2b83e7`, which admits the hidden ones, and for the rest by the cut of AC6 each one holds; the row `iex “F”` by a fold of the view alone · FLOOR_ASSERTIONS up by 93
New arm: tools/hooks/scratch-guard.test.sh · covers AC2 AC6 · the new rows of `SG26_NEAR`; staged by the hook at `1c2b83e7` for M1, M2 and M3, and for the rest by the cut of AC6 each one holds · FLOOR_ASSERTIONS up by 46
New arm: tools/hooks/scratch-guard.test.sh · covers AC8 · the callers and the texts of `check_closed_arms`; staged by the frame catch and the `runFreeAction` catch narrowed by `agent_type`, then by the role-gate and write-gate keys swapped · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-22 · initial draft, from `2026-12-22-prompt-TOOL-aCountedHours-33-brief`.
- rev-2 · 2026-12-22 · §4 What still escapes, and what is refused in error · folds one deviation record, with no
  design change:
  `2026-12-22-build-TOOL-aCountedHours-33-deviation-20` (the parenthesis rule's own false refusal).

## 10. Reuse audit

The seam is the `words` option of `scanCommandHeads` in `tools/hooks/scratch-guard.js`, with `buildLexedView` and
`scanHandoffCalls` behind it. TOOL-aCountedHours-29 and TOOL-aCountedHours-31 added them for this one reader. This
build has no scout record. No existing seam fits a second reading of one text: `buildCommandView` is read by the other
arms, which the brief keeps as they are. The rest extends what is there:

- `LEX_RULES`, `COMMAND_RUNNERS`, `SHELL_RESERVED_WORDS`, `buildBaseName` and `checkHandoffText`.
- The suite's `SG26_FORMS`, `SG26_NEAR`, `SG31_QUOTES`, `check_closed_arms` and `check_program_rows`.

`gotchas.py --for-paths` over the touched files selects `command-guard-reads-one-spelling`, answered by S1 and S3, and
`fixture-passes-by-finding-nothing`, answered by AC6. It selects `floor-left-below-the-arms-it-guards`, answered by the
floor in each arm line. The brief names `a-view-fix-trades-one-blindness-for-another`, answered by AC5 and AC7, and
`observed-by-claim-no-arm-discharges`, answered by AC6 and AC8.

Recall terms used: scratch-guard buildLexedView comment-hash PowerShell-parser-mode runner-position carrier parenthesised-argument fail-safe-reading near-miss
