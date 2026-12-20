**Serves:** diff-review TOOL-dGradedGrowth-10 TOOL-dGradedGrowth-11 TOOL-dGradedGrowth-12
**Caused-by:** TOOL-dGradedGrowth-10

# dGradedGrowth — Tier-2 closing diff review, round 2

*2026-12-20. This review covers the cumulative diff landing on main since round 1: units TOOL-dGradedGrowth-10, -11 and -12, which fold the round 1 findings. Five finder lenses ran first. Skeptic batches then tried to refute each finding, and this synthesis came last. A pin of the form `<path>@<sha8>:<line>` names the file's blob at the reviewed head.*

**Range reviewed: `aa695bc20c7374819c2f2a3c89a02ed8a1f9bb6d...5d6dbb08d00e50b8e61ca953991dcf0851029842`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

Nothing blocks this range. One high item should be fixed first: the quote reader in the shell-hygiene gate can still lose its place at a word `case`, hide a live fork and report a certain reading. Four medium items follow. One is a set of `trap` spellings whose handler is not read, one is a wrong README remedy, one is a set of rules with no test row, and one is a false sentence in a record. Every confirmed finding is about unit 10. No finding was confirmed against units 11 or 12.

The tally by item is 5 items: 0 blocker, 1 high, 4 medium, 0 low. The tally by raw confirmed finding is 10 findings: 0 blocker, 1 high, 9 medium, 0 low. The counts differ because two items hold several findings: M1 holds ids 1, 4 and 10, and M3 holds ids 6, 7, 8 and 11. Every finding keeps its binding grade.

Review shape: intensity full, raw 11, confirmed 10, refuted 1, merged 0, unverified 0 (0 uncertain), precision 0.91.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

**Run integrity.**
- Lenses: 5/5 returned, 0 died.
- Skeptic batches: 4/4 returned, 0 died.
- Verdict handling: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 3 judged sound (ids 1, 9, 11), 0 judged UNSOUND, 7 judged INSTANCE-ONLY (ids 3, 4, 5, 6, 7, 8, 10), 0 none proposed, 0 not judged. An INSTANCE-ONLY fix cures the cited instance and leaves its class standing.
- Severity: 0 ungraded by the skeptic, 0 re-graded by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.
- Intent: 3 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 41 items, acquired by the harness from `--for-diff aa695bc20c7374819c2f2a3c89a02ed8a1f9bb6d..5d6dbb08d00e50b8e61ca953991dcf0851029842`, each assigned to exactly one lens: security 9, correctness 8, seams 8, verification 8, intent 8.
- By design: none supplied.
- Dispositions: unclassed values are refused. 41 class slugs were handed, and 242 leg names were read from `tools/gate-legs.json`.
- No lens or batch died, so the finding set is complete as run.

**Twins: none.** One refuted finding was shown, and no same-address pairs. Id 2 is about a single quote in the offset of a `${y:'...'}` substring, in code this range did not change. No confirmed finding touches that rule.

**Background for every item.** `derive_literal_map` in `tools/gate-lint/sh_hygiene.py` walks a shell source and marks each character as code or as quoted text. It returns the marks and a flag, called closed here. Where closed is true, a `$(` in quoted text is a near miss and is not counted. Where it is false, the whole file is counted and the run prints a `quoting not read` note. Unit 10's rule is that a shape the walk cannot read with certainty must return closed false. The selftest feeds the 55 sources of a list, `quoting_cases`, through the scan and checks whether each counts a site.

## HIGH

### H1. A word `case` at the start of a line is taken for the keyword where no command can start, and a live fork is hidden (id 3)

- **Where:** `CASE_LEAD`, `tools/gate-lint/sh_hygiene.py@cadae784:1121`, with the branch that uses it at line 1265.
- **What is wrong:** The walk must decide whether a bare `case` is the keyword, because a `case` pattern ends in a `)` that closes nothing. `CASE_LEAD` accepts the start of the text it is given, and that text starts again at every newline (line 1256). So a `case` at the start of a line counts as the keyword even as an array element or as a pattern. A `[[ … && case = b ]]` is misread too, because `CASE_LEAD` accepts `&&` before the word. The walk then takes the `)` that closes the `$(` for the end of a pattern and loses its place. A later `esac` balances the count, and the map still reports closed.
- **Consequence:** Every live `$(…)` in the misread text becomes a near miss, the BANNED `$(date +%s)` included. The gate passes and prints no note. This is the failure unit 10 set out to end, and it contradicts the README line that a bare `case` anywhere but at the start of a command is refused. The layouts of one shape also disagree: `a=(case b)` on one line is correctly refused.
- **Evidence:** A skeptic re-ran both cited sources with bash 5.3.9. Bash ran `pure`, and the map returned closed true with the site false. The skeptic found three more of the class: the `[[ … ]]` form on one line, the same with a newline after `&&`, and a pattern line after `;&`. An array holding `case b in c` on its own line is hidden as well.
- **Grade:** high, as bound. The gate certifies what it did not read, on a narrow path that needs a contrived source with balancing parentheses and a later `esac`.
- **Fix (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Accept `case` as the keyword only where both tests below hold, and `return marks, False` otherwise.
  1. The position is surely a command position. It is not inside a parenthesis opened by `=(` or `+=(`. It is not between `[[` and `]]`. It is not at a pattern position of an open `case`, which is after its `in` or after `;;`, `;&` or `;;&`.
  2. The keyword is followed by one word and then `in`, with a newline allowed before `in`.

  Also refuse when a substitution frame pops while `top["cases"]` is not empty.
- **What the finder's proposal covers:** It names only the `=(` position and the pattern position after `in` or `;;`, so it cures the cited sources alone. Its simpler alternative misses the array that holds `case b in c`.
- **Left-shift gate:** Rows in `quoting_cases`, run by the `shell-hygiene selftest` leg. Each expects a site, and each must be seen red on the code as it stands:

```text
x="$(a=(\ncase b\n); echo c) it's $(pure a) isn't; esac)) "
x="$(case z in\ncase ) :;; esac) it's $(pure a) isn't; esac) "
x="$([[ a && case = b ]]; echo c) it's $(pure a) isn't; esac) "
the third source with a newline after `&&`
the first source with `case b in c` on the array's own line
the second source with the `case ) ` pattern line after a `;&`
```

  In these sources `\n` is a real newline.

## MEDIUM

### M1. A `trap` behind a redirection, `time -p` or `coproc` has its handler read as plain text (ids 1, 4, 10)

- **Where:** `TRAP_LEAD`, `tools/gate-lint/sh_hygiene.py@cadae784:1118`. The README claim is at `tools/gate-lint/README.md@813070fc:200` and its list of limits starts at `tools/gate-lint/README.md@813070fc:220`.
- **What is wrong:** Unit 10 reads the quoted handler of a command-position `trap` as code. `TRAP_LEAD` decides what counts as one, and it misses these shapes:
  - a redirection before `trap`, between `trap` and its handler, glued to `trap`, or after `--`;
  - `time -p trap`, `time -- trap` and `coproc trap`;
  - a handler whose unquoted start holds a quote, an escaped blank or a quoted default, as in `trap ${z:-""}'$(pure a)' EXIT`.

  The handler is then marked as quoted text and the map still reports closed.
- **Consequence:** A fork or a pipe in such a handler goes uncounted with no note, `$(date +%s)` included. The README says the quoted handler of a `trap` is code. Its list of limits names only `builtin`, `command`, an assignment, a quoted name, an expansion and a handler in a variable, and so does the docstring of `run_spawn_scan`. A reader will take those lists as complete.
- **Evidence:** Three skeptic checks re-ran the shapes. Each read closed true with the site false, the plain `trap '…' EXIT` read true, and bash ran the handler each time. The base also missed these handlers, but it missed every handler.
- **Grade:** medium, as bound for all three ids. Only the handler itself is missed, and the walk keeps its place. No tracked `*.sh` file holds one of these spellings.
- **Fix:** There are two routes, and one is enough. The first closes the class without a list of prefixes.
  - **Refuse on doubt (id 1's fix, judged SOUND).** Where a quoted text follows a bare word `trap` on the same logical line, before any separator, and `TRAP_LEAD` does not match, `return marks, False`. Except a `trap` that is surely an argument, as in the existing `echo trap '…'` row. The test must read words, not raw text: a crude version refused eight tracked files, mostly where `trap` stands inside quoted data. The one real case was the `builtin trap` in `tools/unattended/unattended.sh`. Counting that file whole moves none of its class counts and costs one note.
  - **Widen the lead (the skeptics' class-level fix for ids 4 and 10).** Admit any run of these before `trap`: a redirection, `time` with an optional `-p` and `--`, and `coproc`. A redirection may have a digit or `{name}` prefix, any operator (`<`, `>`, `>>`, `>|`, `<>`, `<&`, `>&`, `&>`, `&>>`, `<<<`), and a target word that is quoted or not. Admit the same redirections straight after `trap`, with no blank needed, and after `--`. Refuse a handler word whose unquoted start holds a quote or an escape, which id 1 adds to this route.

  On either route, make the README and the `run_spawn_scan` docstring match. If the lead is widened, both must state the limit as a general rule: a `trap` behind any other prefix is not read.
- **What the other proposals cover:** The proposals of ids 4 and 10 were judged INSTANCE-ONLY. They cure the cited leads and leave `trap>/dev/null`, `trap -- 2>/dev/null`, `time -- trap` and a `{fd}` prefix standing. Id 4's also leaves `coproc`.
- **Left-shift gate:** One `quoting_cases` row per form in the `shell-hygiene selftest` leg, each expecting a site and each seen red on the code as it stands. Include `trap>/dev/null '…' EXIT`, `trap -- 2>/dev/null '…' EXIT`, `{fd}>/dev/null trap '…' EXIT` and `trap \ '…' EXIT`. Raise `FLOOR_ASSERTIONS` by the number of rows.

### M2. The README tells an adopter to quote a `case` that is the real keyword, which breaks the script (id 5)

- **Where:** `tools/gate-lint/README.md@813070fc:216`. The cause is `CASE_LEAD`, `tools/gate-lint/sh_hygiene.py@cadae784:1121`.
- **What is wrong:** The README says the bare word `case` is refused "anywhere but at the start of a command" and gives the remedy "quote it". The scan also refuses a real keyword that does start a command, in `foo () { case …`, `function f { case …`, `<(case …)`, `echo a | case …`, `foo()(case …)` and `time -p case …`. Quoting the keyword there makes the script a syntax error.
- **Consequence:** An adopter with one of these shapes has the whole file counted. Registry rows rise, and a quoted `$(date +%s)` elsewhere in the file becomes a BANNED red that no registry row can excuse. The note names only the file. The README, the one place to look the shape up, says the shape is fine and offers a remedy that breaks it.
- **Evidence:** A skeptic ran the three cited forms, each followed by `x='$(date +%s)'`. The reviewed code returned closed false and a site. The base returned closed true and no site, so this range introduced the false red. Bash ran all three forms.
- **Grade:** medium, as bound. The run prints its note, and no tracked source appears to hold the shape.
- **Fix (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Reword the bullet by class. A `case` or `esac` is refused wherever the scan cannot show it is the keyword. That covers an argument or a pattern. It also covers a real keyword behind a single `|`, `<(`, `>(`, `time -p`, `foo () {`, `function f {` or `foo()(`. Give two remedies: quote the word where it is an argument or a pattern, and put a real keyword on its own line. After `time -p`, that line goes inside `{ …; }`.
- **If `CASE_LEAD` is also widened for function headers:** Anchor the `function NAME` form to a command start, so `echo function f { case b` stays refused. Add a row for that and one for each form accepted.
- **What the finder's proposal covers:** It admits or names the function headers and the process substitutions alone. Its unanchored `function NAME` pattern would accept a `case` that is an argument.
- **Order:** Fix H1 first. Its test decides which positions are refused, and this bullet must describe the result.
- **Left-shift gate:** Rows in `quoting_cases` under the `shell-hygiene selftest` leg. Each form the README names as refused gets a row that counts whole. Each form that `CASE_LEAD` comes to accept gets a near-miss row, red with its alternative cut.

### M3. Many rules unit 10 added to the walk have no row that fails when the rule is cut (ids 6, 7, 8, 11)

- **Where:** The list `quoting_cases`, `tools/gate-lint/sh_hygiene.py@cadae784:2450`. The unguarded rules are these:

| Rule with no row | Line in `tools/gate-lint/sh_hygiene.py` at blob `cadae784` | Ids |
|---|---|---|
| a `trap` behind anything but the start of its line, such as `&&`, `;`, `{` or `then` | 1118 | 6 |
| the optional `--` of a `trap` | 1118 | 6, 11 |
| a `trap` inside a `$(…)`, and a handler in `$'…'` | 1187 | 6, 7 |
| a `trap` on the line after a heredoc | 1158 | 6 |
| a comment inside a plain `$(…)` | 1249 | 7 |
| a `#` behind an escaped blank inside a `$(…)` | 1196 | 7 |
| a `#` after a continued line whose blank is escaped | 1196 | 8 |
| `${` before a tab, a newline or a `\|` | 1223 | 8 |
| the `{` half of the `$$` refusal | 1220 | 11 |
| an `esac` with no open `case` | 1271 | 11 |

- **What is wrong:** The unit's title says every rule it keeps has a row that can fail. The skeptics cut these rules from an in-memory copy, and all fifty-five rows kept their value each time. A control cut of the `(` half of the `$$` refusal did turn a row, so the method can see a cut.
- **Consequence:** The shipped readings are correct today. A later edit could drop any of these rules with the leg green. For the rules of ids 6, 7 and 8, the skeptics showed that the cut hides a live fork and the map still reports closed. This is the gap that round 1's M2 asked unit 10 to close, left in the fold's own new code.
- **Grades:** medium, as bound for all four ids, because the effect is a contained test gap. The four are one item because they name one defect, the missing rows, with one repair.
- **Fix:** Add the rows below to `quoting_cases`, each expecting a site, and raise `FLOOR_ASSERTIONS` by the number added. See each row red with only its own rule, alternative or character cut. Id 11's fix was judged SOUND. The fixes of ids 6, 7 and 8 were judged INSTANCE-ONLY, and what follows includes the skeptics' class-level additions.

```text
from id 6
cd x && trap 'x=$(pure a)' EXIT
f() { trap 'x=$(pure a)' EXIT; }
if a; then trap 'x=$(pure a)' EXIT; fi
x=$(trap 'y=$(pure a)' EXIT; echo b)
trap -- 'x=$(pure a)' EXIT
trap $'x=$(pure a)' EXIT
cat <<EOT\na\nEOT\ntrap 'x=$(pure a)' EXIT

from id 7
y=$(echo a # it's\n)\nx=$(pure a)\ny=$(echo a # it's\n)
y=$(echo a\ #'\n'; x=$(pure a); y='q' # it's\n)

from id 8, where <tab> is a tab character
y=${| echo a; # it's\n}\nx=$(pure a)\ny=${| echo a; # it's\n}
y=${\necho a; # it's\n}\nx=$(pure a)\ny=${\necho a; # it's\n}
y=${<tab>echo a; # it's\n}\nx=$(pure a)\ny=${<tab>echo a; # it's\n}
echo a\ \<newline>#'\n'; x=$(pure a); y='q' # it's

from id 11, described and not spelled by the finding
a stray `esac` at a command start, with a quoted `$(pure a)` later, which must count whole
a `$${y}`, with a quoted `$(pure a)` later, which must count whole
```

  Elsewhere in the list `\n` is a real newline.
- **The rest of the class for id 6:** Add one row for a `trap` behind each remaining alternative of `COMMAND_LEAD`: `;`, `|`, `(`, the `)` of a `case` pattern, `!`, `do`, `else`, `elif`, `if`, `while`, `until`, `in` and `time`. The selftest can generate them from a list of leads. Delete any alternative that has no real use instead of writing a row for it.
- **Overlaps:** Id 7's class-level fix also asks for a `trap` inside a `$(…)`, and id 11 asks for the `--` form. Both are id 6's rows and are added once.
- **What the finders' proposals cover:** Id 6's seven rows leave most alternatives of `COMMAND_LEAD` untested. Id 7's single row covers the comment branch alone. Id 8's three rows leave the tab untested.
- **Left-shift gate:** Add an arm to the `shell-hygiene selftest` leg that holds a table of cuts, each with the row it must turn. The arm applies each cut to an in-memory copy and reds where no row turns. A new rule then needs a cut line to land, and the claim "every rule has a row that can fail" is checked rather than written.

### M4. The acceptance ledger says every named rule was cut and turned a row, and that is false (id 9)

- **Where:** `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-10-1-acceptance-ledger.md@8f716e01:23`.
- **What is wrong:** The ledger says "Each rule of the walk named in section 4 was cut from a copy of the file, and at least one row turned for each". A skeptic cut four rules that section 4 names: a `trap` handler inside a `$(…)`, the optional `--`, `${` before a newline or a `|`, and comments inside a `$(…)`. None turned any of the fifty-five rows.
- **Consequence:** The record certifies a red observation that the rows cannot produce. A reader at the close, or of the next change, will take the walk as covered and will not look for the gaps in M3. Shipped behaviour is not affected.
- **A second record with the same fault:** Deviation 10 says "Each shape refused beyond the table has a row that can fail", at `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-10-deviation-10.md@fde25da5:10`. Id 11 shows that this is false for the `$${` refusal and the stray `esac`.
- **Grade:** medium, as bound.
- **Fix (judged SOUND by the skeptic):** Add the rows of M3 and run the cuts again. Then restate the ledger's sentence as a list of each cut and the row it turned. If any row is not added, name the rules that no row covers. Correct deviation 10's sentence in the same way, or record the gap there.
- **Left-shift gate:** The cut table of M3's arm. The ledger can then cite that arm's output instead of a sentence the builder types.

review-shape kind=diff-review round=2 intensity=full at=synth raw=11 confirmed=10 refuted=1 merged=0 unverified=0 blocker=0 high=1 medium=9 low=0 agents=10 out-tokens=137218 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=1 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/gate-lint/sh_hygiene.py@cadae784:1118 | medium | medium | confirmed | Re-ran all seven sources against the 5d6dbb08 module and Git Bash 5.3.9. Bash ran `pure` in each, while the map returned closed=True and site False, and False again with `$(date +%s)`. The control `trap '...' EXIT` gives True. The base hides these too, but it hid every handler. TRAP_LEAD, the claim that a trap handler is code, and the list of exceptions (builtin, command, assignment, quoted name, name built by an expansion, handler in a variable) are all new in this diff. Neither the README nor the run_spawn_scan docstring names these shapes, so this is a gap in the fix and not the original finding. Medium, because only the handler itself is missed, the walk keeps its place, and the same lint already documents sibling misses. Fix: I ran a crude version of the first option over the tracked sources. It refused eight files, mostly where `trap` is inside quoted data, which a word-aware test would skip. The one real case was the `builtin trap '...'` in tools/unattended/unattended.sh. Counting that file whole moved none of its class counts, so the cost there is one note. | sound | - | gate:shell-hygiene selftest |
| 2 | security | tools/gate-lint/sh_hygiene.py@cadae784:1205 | low | - | refuted | Pre-existing. The behaviour is real: bash runs `pure` in `x=${y:'$(pure a)'}` and the map reports closed=True with site False. But the base module at aa695bc2 gives exactly the same result for the same source. The branch that decides it, a plain `'` in an unquoted `parameter` frame matched by SINGLE_REST and marked 1, was carried over unchanged. The diff changed only the `$'` case there and did not introduce this defect or make it reachable. | sound | - | - |
| 3 | correctness | tools/gate-lint/sh_hygiene.py@cadae784:1121 | high | high | confirmed | Reproduced both sources at 5d6dbb08 with bash 5.3.9. Bash runs `pure`, the map returns closed=True, and both the pure-fn and the `$(date +%s)` site read False. The one-line `a=(case b)` returns closed=False. The base hid these sources too, but CASE_LEAD, its comment 'surely the keyword. Here a doubt refuses the source', and the README line that a bare `case` anywhere but at the start of a command is refused are all new in this diff. This is therefore a defect in the fix: it breaks its own stated guarantee, loses its place and still certifies the map. The path is narrow, since it needs a contrived source with balancing parens and a later `esac`, hence high and not blocker. Fix: the listed positions (`=(`, and after `in` or `;;`) leave others of the class standing. `x="$([[ a && case = b ]]; echo c) it's $(pure a) isn't; esac) "` is hidden with closed=True while bash runs the call, and so is the same source with a newline after `&&`, and a pattern line after `;&`. The 'simpler rule' also misses an array holding `case b in c` on its own line: that source is hidden today, its `case` is followed by a word and `in`, and the later `esac` empties `cases` before the frame pops. | instance | - | gate:shell-hygiene selftest |
| 4 | correctness | tools/gate-lint/sh_hygiene.py@cadae784:1118 | medium | medium | confirmed | I re-ran it in memory on 5d6dbb08d0. `trap 2>/dev/null '...'`, `2>/dev/null trap '...'` and `time -p trap '...'` each give closed=True and epoch-date [False], while the plain trap gives [True]. Bash 5 ran the handler in all three. The base also returned [False] for these forms, but it did so for every trap. What this diff adds is the incomplete TRAP_LEAD rule, the README sentence 'The quoted handler of a `trap` is code', and limit lists in the README and the run_spawn_scan docstring that omit these forms. So it is a defect in the fold's own fix, not a re-raise. It is contained because the spellings are rare. On the fix: stepping over redirections that follow a blank cures the cited forms. `trap>/dev/null '...'` (glued, and bash ran its handler), `trap -- 2>/dev/null '...'` and `coproc trap '...'` also give closed=True and [False], and the described pattern does not clearly cover them. | instance | - | gate:shell-hygiene selftest |
| 5 | seams | tools/gate-lint/README.md@813070fc:216 | medium | medium | confirmed | I re-ran it in memory. `foo () { case ...`, `function f { case ...` and `cat <(case ...)` followed by `x='$(date +%s)'` give closed=False and [True] at 5d6dbb08d0. At the base the same sources give closed=True and [False], so this diff introduced the false red. Bash ran all three forms. The README bullet says only a `case` away from the start of a command is refused, and its remedy 'quote it' would break a real keyword. No tracked source appears to hold the shape, and the run prints a note, so the effect is contained. On the fix: other real command-start keywords are refused too. `echo a \| case a in ...`, `foo()(case ...)` and `time -p case ...` each gave closed=False and [True], and neither the pattern change nor the reworded bullet names them. An unanchored `function NAME` alternative would also accept `echo function f { case b`, where `case` is an argument, and that is a misreading CASE_LEAD exists to refuse. | instance | remedy-offered-before-the-check-that-refuses-it | class:remedy-offered-before-the-check-that-refuses-it |
| 6 | verification | tools/gate-lint/sh_hygiene.py@cadae784:1118 | medium | medium | confirmed | I re-ran the five mutants in memory against all 55 `quoting_cases` rows. They were: anchoring TRAP_LEAD to `\A`, limiting `handler` to kind `code`, dropping the `--` option, dropping `$'` from the handler tokens, and dropping the `lead` reset after a heredoc. Every mutant left zero red rows. Its witness went from (True, [True]) to (True, [False]), so a live fork was hidden with no note. Today's code reads all seven witnesses correctly, so this is a coverage gap in rules this diff added. It conflicts with the spec title's claim that every rule it keeps has a row that can fail. On the fix: the seven rows do red under those five cuts. They use only `&`, `{` and `then` from COMMAND_LEAD, plus a `$(` frame. The finding itself names `;`, yet no proposed row has a trap behind `;`, and cutting `;`, `\|`, `(`, `)`, `!`, `do`, `else` or `time` from COMMAND_LEAD would still leave every row green. | instance | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 7 | verification | tools/gate-lint/sh_hygiene.py@cadae784:1249 | medium | medium | confirmed | I loaded sh_hygiene.py at 5d6dbb08d0 in memory and changed `token == "#" and runs` to `kind == "code"`. All 55 quoting_cases rows kept their value. The cited source went from [True] to [False] with closed=True, and bash 5.3.9 ran `pure`. The base also lacked this row. It is still in scope: this diff rewrote the branch, and unit 10's stated aim is that every rule it keeps has a row that can fail, with section 4 naming a `$(...)` 'with its comments'. The shipped reading is correct today, so the effect is a contained test gap. The fix row does red under the cut. It covers only the comment branch: the same `$(...)` half of two sibling `runs` tests, the trap handler test and the `#` behind an escape, can also be cut with no row turning. | instance | - | class:observed-by-claim-no-arm-discharges |
| 8 | verification | tools/gate-lint/sh_hygiene.py@cadae784:1223 | medium | medium | confirmed | I re-ran both cuts in memory. Removing tab, newline and `\|` from the `${` tuple turned none of the fifty-five rows, and both cited sources went from refused with [True] to closed=True with [False]. Removing `and not marks[stop - 1]` also turned no row, and its source flipped the same way. bash 5.3.9 ran `pure` in all three. Both conditions are new in this diff, and spec section 4 lists a blank, a newline and `\|` as refused. The shipped code is right, so this is a contained coverage gap. The proposed rows leave the tab untested: cutting only `\t` from the tuple turns no row, and `y=${<tab>echo a; # it's ...}` then hides the live call. | instance | - | class:observed-by-claim-no-arm-discharges |
| 9 | verification | memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-10-1-acceptance-ledger.md@8f716e01:23 | medium | medium | confirmed | The ledger holds the sentence 'Each rule of the walk named in section 4 was cut from a copy of the file, and at least one row turned for each'. I cut four rules that section 4 names: the trap handler in a `$(...)`, the optional `--`, `${` before a newline or `\|`, and comments inside a `$(...)`. Each cut turned zero of the fifty-five rows, while a probe source for each changed from [True] to [False]. So the record claims a red observation those rows cannot produce. It misleads a reader about coverage, but shipped behaviour is unaffected. Adding the missing rows, re-running the cuts and listing each cut with the row it turned, or naming the uncovered rules, corrects the record for the whole class. | sound | - | class:observed-by-claim-no-arm-discharges |
| 10 | intent | tools/gate-lint/sh_hygiene.py@cadae784:1118 | medium | medium | confirmed | I ran scan_spawn_file on each shape; tools/gate-lint is unchanged since 5d6dbb08. `2>&1 trap`, `>/dev/null trap`, `time -p trap` and `coproc trap` each read closed=True with site False, while plain `trap` and `trap --` gave True. Bash 5.3.9 ran the handler's `$(pure ...)` in all four. COMMAND_LEAD admits `time` but no option, no redirection and no `coproc`. The README and the run_spawn_scan docstring name only builtin, command, an assignment, a quoted or escaped name, an expansion and a handler in a variable. S5 and the README sentence that a trap's quoted handler is code both come from this fold, so this is a gap in the fix and not a repeat of the old finding. The effect is contained: a grep of the tracked-tree *.sh files found no trap behind any of these leads. Fix: it cures the cited leads but leaves others of the class. `time -- trap '...'` and `trap >/dev/null '...' EXIT` also read closed=True, site False, and bash ran both. `{fd}>/dev/null trap` and `<<<a trap` are missed by the scan too, and the proposed `\d*(?:[<>]&?\|>>\|&>)` does not cover a `{fd}` prefix. | instance | - | gate:shell-hygiene selftest |
| 11 | intent | tools/gate-lint/sh_hygiene.py@cadae784:1272 | medium | medium | confirmed | I cut each rule from an in-memory copy and re-read all 55 quoting_cases rows. Cutting the optional `--` from TRAP_LEAD changed no row. Cutting the `{` half of the `$$` refusal changed none. Letting a stray `esac` through changed none. The control cut of the `(` half turned the `$$` row, so the probe can detect a cut. The diff shows all three rules are new in this fold. The ledger says each rule of the walk named in section 4 was cut and at least one row turned for each, and section 4 names the optional `--`, so that sentence is false for it. Deviation 10 says each shape refused beyond the table has a row that can fail, which is false for the `$${` and stray `esac` refusals. The rules behave correctly today, so the harm is limited to an unguarded regression and a false record. Fix: the three rows cover the class. I also removed every `return marks, False` in the walk one at a time. The only other refusal branches that turned no row were the pending-heredoc check at line 1239, which is at the base and so pre-existing, and the heredoc-close check at line 1165, whose missing-tag half is also at the base and whose new `)` half has its own row. `trap -- '...'` is a site today, and a stray `esac` and a `$${y}` source each count whole today, so the proposed rows can be written to pass now and fail when their rule is cut. | sound | fold-text-is-unreviewed-surface | class:fold-text-is-unreviewed-surface |
