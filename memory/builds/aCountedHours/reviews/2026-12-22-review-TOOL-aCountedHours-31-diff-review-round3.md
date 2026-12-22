**Serves:** diff-review TOOL-aCountedHours-31
**Caused-by:** TOOL-aCountedHours-31

# Diff review, round 3: TOOL-aCountedHours-31, the repairs of round 2

Tier-2 · 2026-12-22 · on `branch/focused-bell-ce5720` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). Unit 31 repairs five of the six items round 2 confirmed. Its main change is to the hook that reserves `handoff.py frame` to the prompt writer. The hook now reads comments and quotes in one pass (`buildLexedView`), and it reads a quoted word as a command only after a program on the list `COMMAND_RUNNERS`. Line refs are pinned to blobs at the reviewed sha `1c2b83e7`: `scratch-guard.js@d5da9e76`, `scratch-guard.test.sh@2fd872a4`, `tools/hooks/README.md@6df29ea8`.

**Reviewed range:** `1fd9b201bc746eaa44ee2550cbf2d0b3b5e11e6f...1c2b83e7097c651a376504eae388d12e7e5d51bd`. **ROUND 3.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. Two items are HIGH and should be fixed before the build closes. In both, the hook now admits a call it refused before this unit.

- H1: a `#` inside a word is read as a comment, which hides a `handoff.py` call later on the line.
- H2: a PowerShell runner given its command in parentheses, such as `iex ($p + "...")`, is not read.

Five items are MEDIUM:

- M1: a word that only spells a runner's name, such as `rg -t sh`, gets an ordinary search or commit refused.
- M2: the `)` of a `case` pattern ends a quoted `$( )` early.
- M3: PowerShell comments that start straight after a quote, a `]` or a variable are read as code.
- M4: the new fail-closed check passes an arm that fails closed for only some callers.
- M5: many rules of the new lexer have no test that can fail.

Three items are LOW: one undocumented limit and two test gaps.

The harness marks this round NON-CONVERGENT: its round counts are 4, then 1, then 2.

## Review shape

Intensity **full** · raw **15** · confirmed **13** · refuted **2** · merged **0** · unverified **0** (0 uncertain) · precision **0.87**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 2 | 0 | 2 | 0 | 0 | 0 | 0.00 |
| verification | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

The 13 confirmed findings form **10 items**. M1 holds ids 4 and 13, M2 holds ids 2 and 5, and M5 holds ids 11 and 15. Every other item holds one finding.

Adjudicated, by item: **0 BLOCKER · 2 HIGH · 5 MEDIUM · 3 LOW** (10 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 2 HIGH · 7 MEDIUM · 4 LOW** (13 findings).

Every finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 2 judged sound, 4 judged UNSOUND, 7 judged INSTANCE-ONLY (each cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 3, medium to high).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: supplied for security, correctness, seams, verification and intent.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 3 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 40 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 5 lenses: security 8, correctness 8, seams 8, verification 8, intent 8.
- By design: the caller's byDesign.
- Shown to synthesis: 2 refuted findings and 3 same-address pairs. Id 8 is a twin of id 3 (see H2). It is no twin of ids 4 and 13, which share its address but describe the opposite fault. Id 9 is a twin of nothing confirmed.
- Dispositions: unclassed is `refuse`. 40 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or batch died, and no verdict was demoted or discarded.

## HIGH

### H1. A `#` inside a word is read as a comment and hides a later `handoff.py` call (id 1)

- **Where:** `tools/hooks/scratch-guard.js@d5da9e76:566` (`buildLexedView`). The characters it tests are the `opens` sets at `tools/hooks/scratch-guard.js@d5da9e76:496` and `:497`.
- **What is wrong:** the lexer opens a comment at any `#` whose previous character is in `opens`, and blanks the rest of the line. In several places that `#` is ordinary text to the shell, so the shell runs the rest of the line and the hook never sees it. With CALL standing for `python tools/roles/handoff.py frame x.md`, a `gov-builder` is admitted on each of these:
  - PowerShell `echo ${x}#y; CALL` and `echo ${env:X}#y; CALL`. **These are new escapes.** The base hook refused them, and this unit added `}` to the PowerShell set.
  - Bash `v=${line%% #*}; CALL` and `v=${l/ #/}; CALL`
  - Bash `while read l; do [[ $l =~ ^(#|$) ]] && continue; CALL; done < f`
  - Bash `echo $(date)#t; CALL`
- **Scope:** the base hook admitted the Bash forms too. One example of the finder's is wrong and is dropped here: in PowerShell `echo $($x)#y`, the `#` does open a comment.
- **Consequence:** a one-line loop that strips or skips comment lines is common. Written with a call after it, it lets a builder mint a framing, or a prompt writer run `render`, unrefused. Neither the header nor the README lists this escape.
- **Fix (the finder's was REJECTED; this is the skeptic's corrected fix):**
  1. Shell rule only: in `scanCode`, step over an unquoted `${ ... }` as one unit, honouring quotes and nested `$(`, and set `prev` to a word character after it.
  2. Shell rule only: do the same after the `)` that closes a `$(`, `$((`, `<(` or `>(`. Open no comment inside `[[ ]]` after `=~`.
  3. PowerShell rule: step over `${name}` as one unit, with `prev` a word character. A `}` that closes a block or hashtable still opens a comment, and so does every `)`, the one closing `$(` included.
  4. Add the Bash forms and PowerShell `echo ${x}#y; %CALL%` to `SG31_QUOTES` as refused.
  5. Add a PowerShell row that must stay refused: `echo $($x)#don't`, a newline, `%CALL%`, a newline, `# don't`.
- **Build step 3 together with M3.** Step 3 is right for a command's arguments only. This synthesis asked the PowerShell parser: `echo ${a}#dont` holds no comment, and `$x = ${a}#dont` holds one. M3's rule by parser mode covers both.
- **Left-shift gate:** the rows of steps 4 and 5, in the `scratch-guard self-test` leg. See each new refused row exit 0 on the present code first. The row of step 5 is refused today and guards the repair.

### H2. A PowerShell runner given its command in parentheses is not read (id 3)

- **Where:** `tools/hooks/scratch-guard.js@d5da9e76:3228` (`scanHandoffCalls`).
- **What is wrong:** `scanCommandHeads` splits a command at each `(`, and the runner is looked up inside one piece only. In `iex ("CALL")` the runner stands in one piece and the quoted command in the next, so the command is never read.
  - **Newly admitted by this unit:** `iex ($p + "CALL")`, `iex ("cd x; " + "CALL")`, `iex (-join "CALL")` and `Invoke-Expression ("{0}" -f "CALL")`. The base hook read every quoted word after the first and refused these.
  - **Admitted before and still:** `iex ("CALL")`, `Invoke-Expression("CALL")`, and `Start-Process python -ArgumentList ("tools/roles/handoff.py frame x.md")`.
- **Consequence:** Windows PowerShell ran the parenthesised and the concatenated forms, so any caller can run `frame` this way. The header and the README say a quoted word after `iex`, `invoke-expression` or `start-process` is read, and neither lists parentheses as an escape.
- **Fix (the finder's was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** in PowerShell, act when a `COMMAND_RUNNERS` name stands in a segment that an unquoted `(` ends, `@(` and `$(` included. Walk every quoted word holding whitespace from that `(` to its matching `)`, at any depth and across every segment between them, the first word included. Add `SG26_FORMS` rows for `iex ("<call>")`, `Invoke-Expression("<call>")`, `iex ($p + "<call>")` and `iex ((Get-X) + "<call>")`.
- **The finder's proposal cures the cited instance alone.** It walks only the segment right after the `(`, so `iex ((Get-X) + "CALL")` and `iex (("CALL"))` stay unread.
- **Build it with M1,** which changes when a word counts as a runner on the same line.
- **Left-shift gate:** those four rows in the `scratch-guard self-test` leg, each seen to exit 0 on the present code first.
- **Refuted twin, flagged only:** id 8 (seams) describes the same defect in its parenthesised PowerShell forms. Its skeptic refuted it as pre-existing. It is not counted here and changes no grade.

## MEDIUM

### M1. A word that only spells a runner's name gets a search or a commit refused (ids 4, 13)

- **Where:** `tools/hooks/scratch-guard.js@d5da9e76:3228`, `a.findIndex((w) => COMMAND_RUNNERS.includes(buildBaseName(w)))`.
- **What is wrong:** any word of a command counts as a runner if its basename is on the list, wherever it stands. An option's value, a search pattern or a path then causes every later quoted word to be judged as a command. The base hook admits all of these, and this unit refuses them to every caller, the main session included:
  - `rg -t sh "handoff.py frame"`, while `rg -t md` with the same pattern is admitted
  - `grep -rn -e bash -e "handoff.py frame" tools`
  - `git log --grep env --grep "handoff.py frame"`
  - `git commit -m "fix tools/sh" -m "handoff.py frame is refused"`
  - `gh issue create --label env --title "..."` and `git add tools/env "..."`, with the words quoted
- **Consequence:** round 2's M1 is only partly repaired. The README (`tools/hooks/README.md@6df29ea8:879`) says a search or a commit message that quotes the words passes, and here it does not. The remedy it names is to quote the words, which these commands already do. The effect is contained: the refusal is loud, it needs both words in one command in that order, and the builder's replay of 101,739 commands met none.
- **Fix, one for both findings (both finders' fixes were REJECTED; this joins the two skeptics' corrected fixes):**
  1. A shell name that is not the entry's head counts as a runner at any position, but only where its own command option follows it before the quoted word, with only options between. The shell names are `bash`, `sh`, `dash`, `zsh`, `ksh`, `pwsh`, `powershell` and `cmd`. The options are a `-…c` cluster, `-Command` and `/c`.
  2. Every other runner name counts only as the entry's head, or as the command word after a carrier and its options. Hold the carriers in one table: `xargs`, `find`'s `-exec`, `-execdir`, `-ok` and `-okdir`, `sudo`, `doas`, `winpty`, `wsl`, `setsid`, `stdbuf`, `docker` and `podman exec` with the container word, and a head held in a variable.
  3. Name "a runner behind a carrier off that table" as an escape in the header and the README.
  4. Add to `SG26_NEAR` the commands above, with `ack --type sh '...'` and `xargs rg -t sh '...'`.
  5. Add to `SG26_FORMS` one refused row per carrier, with `docker exec c sh -c "<call>"`, `"$R" bash -c "<call>"` and `git bisect run bash -c "<call>"`. Keep every present row and the 18 `xargs <runner>` rows refused.
- **One conflict between the skeptics' fixes, settled here:** id 4's corrected fix puts shells behind the carrier table too, which would admit `git bisect run bash -c "<call>"`. Id 13's rule for shells needs no table and keeps that call refused, so step 1 takes it. Step 2 takes id 4's wider table for the other runners. The joined rule has not been run.
- **Left-shift gate:** the rows of steps 4 and 5, in the `scratch-guard self-test` leg. See each `SG26_NEAR` row exit 2 on the present code first. For the class, `memory/gotchas/command-guard-reads-one-spelling.md` should say that a program's name counts only where a command can stand.

### M2. The `)` of a `case` pattern ends a quoted `$( )` early (ids 2, 5)

- **Where:** `tools/hooks/scratch-guard.js@d5da9e76:588`, `if (nested && depth === 0) return i + 1`.
- **What is wrong:** inside a double-quoted `$( )`, the lexer takes the first unbalanced `)` as the end of the substitution. In `case $x in a) ...`, that is the pattern's `)`. The rest is then read as quoted text, and its quotes pair the wrong way round. It fails in both directions on text Bash accepts:
  - **Hidden call:** `v="$(case $x in a) echo "it's";; esac)"`, a newline, the `frame` call, a newline, `# don't` is admitted to a builder. The one-line form ending `# it's` is admitted to the main session. The base hook admitted this too.
  - **False refusal, new in this unit:** the same first line followed by `grep 'handoff.py frame' f`, or by `echo "handoff frame"`, is refused as left open. Nothing in it is open.
- **Consequence:** round 2's H1 shape, an apostrophe that hides a call, survives in this form. An ordinary command can also be refused with a wrong reason. The effect is contained, since it needs a quoted substitution holding a `case` and an odd quote. The function's comment, the header and the README do not name the form.
- **Fix, one for both findings:** under the shell rule, `scanCode` keeps a stack of open `case ... in` constructs, each with the depth it opened at. Push when `case` stands at command position, and pop at its `esac`. A `)` met at the depth of the innermost open `case` ends a pattern: it neither closes the substitution nor lowers `depth`. A pattern written `(a)` stays balanced.
- **Rows to add:**
  - `SG31_QUOTES`: the three-line form, the one-line form ending `# it's`, and the same `case` inside a subshell in the substitution, each refused.
  - `SG26_NEAR`: the `case` line followed by `grep 'handoff.py frame' f`, and by `echo "handoff frame"`, each admitted.
- **How each fix was judged:** id 5's was judged SOUND by the skeptic, and it is the same rule. Id 2's was INSTANCE-ONLY: the finder's proposal handles a `)` at depth 0 alone and misses a `case` inside a subshell. The fix above is its skeptic's class-level one.
- **Left-shift gate:** those rows in the `scratch-guard self-test` leg, each seen to give the wrong answer on the present code first.

### M3. A PowerShell comment straight after a quote, a `]` or a variable is read as code (id 6)

- **Where:** `tools/hooks/scratch-guard.js@d5da9e76:497` (`LEX_RULES.PowerShell.opens`).
- **What is wrong:** this is the opposite error to H1. PowerShell also opens a comment at a `#` that directly follows a closed string, a `]`, an `=` or, in an expression, a variable or a number. The lexer reads such a comment as code, so an apostrophe in it opens a quote. The PowerShell parser reports 0 errors on each of these:
  - `$x = "a"#don't`, a newline, the `frame` call, a newline, `#can't` is admitted to the main session. So is the form with `$x = $a[0]#don't`.
  - `$x = "a"#don't`, a newline, `echo "handoff frame"` is refused as left open. The base hook admits it.
- **More forms the skeptic observed as admitted:** `$x = $a#don't`, `$x = 5#don't`, `$x = 1 +#don't`, `$x = $a.b#don't` and `$x = $i++#don't`. The parser also reads a comment in `echo "a"#b` and `echo $a[0]#b`.
- **Consequence:** two apostrophes in comments can still hide a call between them, which is what the new lexer was built to stop. The effect is contained to an unusual spelling, a comment with no space before it.
- **Fix (the finder's was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** decide `#` by the parser's mode, not by a list of previous characters.
  - **Expression mode** is a statement, or an assignment's right side, that opens with `$`, a quote, a digit, `(`, `[`, `@` or a unary operator, and the inside of an expression's parentheses. There a `#` outside quotes opens a comment wherever it does not continue a bareword.
  - **A command's arguments:** a `#` opens a comment after the present separators, after a quoted string that began its own word, and after an index's `]` on a variable. It stays text in `a#b`, `$a#b`, `a"q"#b`, `a]#b`, `--x=#b` and `5#b`.
  - **Rows:** add to `SG31_QUOTES`, under PowerShell, the quote, `]`, `=`, variable, number, operator, member and `++` forms. Add to `SG26_NEAR` `$x = "a"#don't` followed by `echo "handoff frame"`. Check each row against `System.Management.Automation.Language.Parser`.
  - **Otherwise,** name the unread forms in the function's comment, the header and the README.
- **The finder's proposal cures the cited instance alone.** It adds the quote, `]` and `=` cases in expressions, and leaves the variable, number, operator and member forms.
- **Left-shift gate:** those rows in the `scratch-guard self-test` leg, each seen to give the wrong answer on the present code first.

### M4. The fail-closed check passes an arm that fails closed for only some callers (id 10)

- **Where:** `tools/hooks/scratch-guard.test.sh@2fd872a4:2401` (`check_closed_arms`), against the catch at `tools/hooks/scratch-guard.js@d5da9e76:4143`.
- **What is wrong:** the check makes each arm throw and sends four payloads. It passes the arm when any one of them exits 2. The `handoff.py frame` payload and the Edit payload carry no `agent_type`. Suppose the frame arm's catch were narrowed to `data.agent_type ? null : { deny: ... }`. The main session's payload would still exit 2, and the row would stay ok. The only other throw row for this arm, CH29-AC7, also runs as the main session.
- **Consequence:** `main` documents this arm as failing closed for every caller, and the row certifies that without checking it. A later change could let a throw admit `gov-builder` and `gov-prompt-writer` with the suite green. The shipped catch is correct today, so this is a test gap. It was judged from source; the suite was not run.
- **Fix (the finder's was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** run every payload twice, once untyped and once with `agent_type` `gov-builder`, and give each arm the callers it must close for.

  | arm | must close for |
  |---|---|
  | `checkFrameCaller`, `checkRouted`, `checkFreeAction` | both callers |
  | `checkDriverRead` | the untyped caller |
  | `checkRoleGate`, `checkShellWrites` | the typed caller |

  Pass an arm only when each caller it must close for has at least one run exiting 2 with that arm's stub words.
- **The finder's proposal cures the cited instance alone.** It covers `checkFrameCaller` and `checkRouted`, and leaves `checkFreeAction`, whose catch also closes for every caller.
- **Left-shift gate:** the repaired check itself, in the `scratch-guard self-test` leg. Narrow the frame catch by `agent_type`, then the `runFreeAction` catch, and see each red its row.

### M5. Many rules of the new lexer have no test that can fail (ids 11, 15)

- **Where:** the row tables at `tools/hooks/scratch-guard.test.sh@2fd872a4:1782`, testing `buildLexedView`. Id 15 cites two of its rules, at `tools/hooks/scratch-guard.js@d5da9e76:586` and `:531`.
- **What is wrong:** each rule below was cut in memory. For every cut run against the suite's 166 payload and caller pairs, no row went red, while the verdict on a simple command changed.
  - **A cut that hides a call:** the test of the character before `#`, and the line-continuation branch.
  - **A cut that refuses a sound command:**
    - the shift inside `(( ))` (deviation 18) and the reset after it
    - the tab strip of `<<-` and the CR strip on a tag line
    - the second heredoc on one line, and the `<<<` exception
    - the escape inside double quotes
  - **A cut that changes the refusal's reason:** the unclosed PowerShell here-string, and the depth test on a nested `)`.

  The `<<<` cut was probed on its own command, and no row of these tables holds that form. The suite's existing `<<-` and shift rows test the leak arm, which does not read this lexer.
- **Consequence:** the lexer is this unit's main repair. Either of the first two rules could regress and reopen a silent bypass with the suite green. The shipped lexer answers all of these forms correctly today.
- **Fix, one for both findings (both finders' proposals were judged INSTANCE-ONLY; these are the skeptics' class-level fixes, joined with repeats dropped):** add these rows. `CHECK` stands for `python kit/roles/handoff.py check mem/frame/p.md`, spelled through the suite's own path variables.
  - `SG31_QUOTES`:
    - `Bash;echo a#b; %CALL%`
    - `Bash;[ $# -gt 0 ] && %CALL%`
    - `PowerShell open;@'`, a newline, `x`, a newline, `%CALL%`
  - `SG26_FORMS`: the call split between script and verb by a backslash and newline, and by a backtick and newline in PowerShell.
  - `SG26_NEAR`, each followed by `CHECK` and admitted:
    - `echo $((1<<n))`
    - a `<<-EOF` heredoc with a tab-indented body and tag
    - a heredoc with CRLF line ends
    - `cat <<A <<B` whose second body holds an apostrophe
    - `echo $((1+2)); cat <<E` with `it's` in the body
    - Bash `echo "a \" b"`
    - `echo "$( (echo a) ; echo "it's")"`
    - a PowerShell comment opened after `{` or `,` that holds an apostrophe
  - `SG26_NEAR`, admitted: `cat <<<x`, a newline, then `git log --grep 'handoff.py frame'`.

  Raise `FLOOR_ASSERTIONS` by three for each `SG26_FORMS` and `SG31_QUOTES` row and by two for each `SG26_NEAR` row, since those are the callers each table runs.
- **The finders' proposals cure the cited instances alone.** Id 11's covers its seven rules and id 15's covers two of those seven.
- **Left-shift gate:** those rows in the `scratch-guard self-test` leg. Cut each branch of the lexer in turn and see a row red for each.

## LOW

### L1. PowerShell's typographic quotes are not read, and the limit is not documented (id 7)

- **Where:** `tools/hooks/scratch-guard.js@d5da9e76:568` (`buildLexedView`).
- **What is wrong:** PowerShell also accepts the curly quotes U+2018, U+2019, U+201C and U+201D as string delimiters. The lexer knows only `'` and `"`, though its comment says it reads quotes as the tool does.
  - `$x = “it's”`, a newline, `echo "handoff frame"` is refused as left open. The base hook admits it.
  - `echo ‘a"b’; python tools/roles/handoff.py frame x; echo ‘c"d’` is admitted, as it was at base.
- **Consequence:** very narrow. It needs curly quotes, an ASCII quote and the reserved words in one PowerShell command.
- **Fix (the finder's was REJECTED; this is the skeptic's corrected fix):** list the typographic quotes in the header and in `tools/hooks/README.md`, among both the escapes and the false refusals. If the code is changed instead, fold U+2018 to U+201B and U+201C to U+201E (PINNED 2026-12-22) for PowerShell in two places: the view `buildLexedView` returns, and the word reading of `scanCommandHeads` under `opts.words` (the token pattern and `readWordText`). Keep `iex “<call>”` refused, as a row of `SG26_FORMS`.
- **Why both places:** the skeptic folded the view alone in a scratch copy, and `iex “<call>”`, refused today, became admitted.
- **Left-shift gate:** the `iex “<call>”` row in the `scratch-guard self-test` leg, whichever option is taken. It passes today and reds on the half fold.

### L2. Nothing tests that only the words after a runner are read (id 12)

- **Where:** `tools/hooks/scratch-guard.test.sh@2fd872a4:1741` (`SG26_NEAR`), testing `a.slice(runner + 1)` at `tools/hooks/scratch-guard.js@d5da9e76:3230`.
- **What is wrong:** the spec says ``grep 'handoff.py frame x' bash`` passes because only words after the runner are walked. No row puts a runner's name after the quoted words. With the slice replaced by `a`, no row went red, and that `grep` was refused.
- **Consequence:** a regression would refuse searches over a file or directory called `bash`, `env` or `cmd`, with the suite green. The shipped code is correct.
- **Fix (judged SOUND by the skeptic):** add `"Bash;grep 'handoff.py frame x' bash"` to `SG26_NEAR` and raise `FLOOR_ASSERTIONS` by 2.
- **Left-shift gate:** that row in the `scratch-guard self-test` leg, seen red with the slice cut. Once M1 is fixed, `bash` there is no longer a runner, so stage the cut again and add a row that still depends on the slice if this one stays green.

### L3. No test reads which arm a fail-closed refusal names (id 14)

- **Where:** `tools/hooks/scratch-guard.test.sh@2fd872a4:2401` (`check_closed_arms`), testing the catch at `tools/hooks/scratch-guard.js@d5da9e76:4130`.
- **What is wrong:** round 2's L2 and unit 31's AC8 ask for the text `the role-gate arm threw`. The row asserts only exit 2 and the stub's words, which every arm's message carries. No suite holds that text, nor the write gate's `the write gate threw`. The ledger records the role-gate text as a one-off probe.
- **Consequence:** a swapped message key would name the wrong arm in a refusal, with the suite green. The shipped text is right today.
- **Fix (the finder's was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** give the program in `check_closed_arms` a map from arm to text, and assert that text beside the stub's words. An arm missing from the map prints FAIL. No new row and no floor change is needed.

  | arm | text |
  |---|---|
  | `checkDriverRead` | `the main-loop read arm threw` |
  | `checkRouted` | `the write gate threw` |
  | `checkFreeAction` | `the actions.free arm threw` |
  | `checkRoleGate` | `the role-gate arm threw` |
  | `checkShellWrites` | `the shell-write arm threw` |
  | `checkFrameCaller` | `the check threw` |

- **The finder's proposal cures the cited instance alone.** It adds one role-gate row and leaves the write gate's text unread.
- **Left-shift gate:** that map in the `scratch-guard self-test` leg, built in one edit with M4. See the role-gate and write-gate rows red with their message keys swapped.

review-shape kind=diff-review round=3 intensity=full at=synth raw=15 confirmed=13 refuted=2 merged=0 unverified=0 blocker=0 high=2 medium=7 low=4 agents=11 out-tokens=127267 trigger=owed shape=- efforts=- role-sha=-
review-round round=3 limit=- prior=4,1 count=2 state=NON-CONVERGENT
## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/hooks/scratch-guard.js@d5da9e76:566 | high | high | confirmed | I loaded the hook at base and at head and called checkFrameCaller as gov-builder. PowerShell `echo ${x}#y; CALL` is refused at 1fd9b201 and ADMITTED now, and so is `echo ${env:X}#y; CALL`. The cause is the `}` added to LEX_RULES.PowerShell.opens (line 497), read at line 566. Windows PowerShell printed `1#y` and then ran the next command, so the guard newly misses a call that runs. That regression puts the finding in scope, and neither the header nor the README lists it. Two parts of the claim are weaker. The Bash forms (`${line%% #*}`, `[[ =~ ^(#\|$) ]]`, `$(date)#t`) do run the later command and are admitted, but they were admitted at base too. The `$($x)#y` PowerShell example is wrong: PowerShell printed only `1` and never ran the later command, so the `#` there is a real comment and admitting it is correct. The fix is unsound because it asks for the `)` closing `$(` to count as mid-word without limiting that to Bash. In PowerShell a real comment would then be read as code. `echo $($x)#don't`, newline, CALL, newline, `# don't` is refused today, and the apostrophes would pair around the call and hide it. | unsound | - | class:command-guard-reads-one-spelling |
| 2 | security | tools/hooks/scratch-guard.js@d5da9e76:588 | medium | medium | confirmed | At line 588 a nested scan returns at the first `)` of depth 0, so the `)` of a `case` pattern closes a quoted `$(`. I ran the three-line form: it is ADMITTED to gov-builder, while Bash runs the first line cleanly (prints `it's`) and goes on to the next command. That escape was admitted at base too, so it is not new by itself. The false refusal is new. `v="$(case $x in a) echo "it's";; esac)"`, newline, `grep 'handoff.py frame' f` was admitted at base and is refused now as left open, although nothing in it is open and no call is made. The documented false refusal covers a command that ends inside a quote, which this one does not. The function's `What it does not see` note, the header and the README do not name `case`. The effect is contained, since it needs a quoted substitution holding a `case` and an odd quote. The fix handles only a `)` at depth 0. A `case` inside a subshell, `"$( (case $x in a) ...;; esac); echo "it's")"`, still has its pattern's `)` lower the depth, so the substitution closes early. | instance | - | class:command-guard-reads-one-spelling |
| 3 | security | tools/hooks/scratch-guard.js@d5da9e76:3228 | medium | high | confirmed | scanCommandHeads splits segments at `(` (`/[^;\|&()\n]+/g`), and line 3228 looks for the runner only in one entry's argv, so a parenthesised argument is never walked. All three cited forms are ADMITTED now, and Windows PowerShell ran both `iex ("...")` and `Invoke-Expression("...")`. Those exact forms were admitted at base too, but the same defect is newly reachable in sibling forms. `iex ($p + "CALL")`, `iex ("cd x; " + "CALL")`, `iex (-join "CALL")` and `Invoke-Expression ("{0}" -f "CALL")` were all refused at base and are admitted now. The old walk read every quoted word after the first, and this diff limited it to words after a runner in the same segment. PowerShell ran the concatenated form. The README and header say a quoted word after `iex`, `invoke-expression` or `start-process` is read, and no listed escape names parentheses. I grade it high because this unit regressed a guard whose stated coverage includes these runners. The fix cures the cited forms and the concatenations, but it reaches only the segment right after the `(`. In `iex ((Get-X) + "CALL")` or `iex (("CALL"))` the quoted command stands in a later or deeper segment and stays unread. | instance | - | class:command-guard-reads-one-spelling |
| 4 | correctness | tools/hooks/scratch-guard.js@d5da9e76:3228 | medium | medium | confirmed | Line 3228 is `a.findIndex((w) => COMMAND_RUNNERS.includes(buildBaseName(w)))` over the whole argv, with no test of position. I loaded the hook at base and at head and called checkFrameCaller for the main session. `rg -t sh "handoff.py frame"`, `grep -rn -e bash -e "handoff.py frame" tools`, `git log --grep env --grep "handoff.py frame"` and `git commit -m "fix tools/sh" -m "handoff.py frame is refused"` are each admitted at base and DENY at head; `rg -t md ...` is admitted at both. So the diff introduced it. The documented false refusal is for the quoted words after a runner that only prints or searches them (`ssh host "grep ..."`). Here no program of the list runs, the words are already quoted, and quoting them again would change the pattern. The effect is contained: a refused search or commit. The fix cures the cited rows, but its closed carrier list (xargs, find -exec, sudo, a variable head) stops reading real calls that head refuses now. I observed DENY for `winpty bash -c "<call>"`, `wsl bash -c`, `setsid bash -c`, `docker exec c bash -c` and `stdbuf -oL bash -c`; all would become undocumented escapes. | unsound | - | class:command-guard-reads-one-spelling |
| 5 | correctness | tools/hooks/scratch-guard.js@d5da9e76:588 | medium | medium | confirmed | In scanCode, `if (nested && depth === 0) return i + 1` fires on any `)` at depth 0, and nothing tracks `case`. Probed at base and head: `y="$(case $x in a) echo "it's";; esac)"; echo "handoff frame"` is admitted at base and DENY at head, a new false refusal. `v="$(case $x in a) echo "it's";; esac)"; python tools/roles/handoff.py frame x # it's` is admitted at head, while the `its` control and the `(a)` spelling are both DENY. `bash -n` exits 0 on all of these texts. The docstring names only a quote inside `${ }` and a heredoc tag followed by its `)` as unseen; the header and README do not name this form. The hidden call was also admitted at base, but it is a hole in the new reader meant to close H1. The form is uncommon and the effect is contained. The first fix cures the class: a `(a)` pattern still balances because its `(` raises the depth, and a case nested in deeper parentheses is covered by a rule applied at the depth of the open `case`. It should apply to the shell row only and count `case` and `esac` at command position, as the fix says. | sound | - | class:command-guard-reads-one-spelling |
| 6 | correctness | tools/hooks/scratch-guard.js@d5da9e76:497 | medium | medium | confirmed | LEX_RULES.PowerShell.opens is `/[\s;\|&()<>{},]/`, tested on the previous character alone. The PowerShell parser gives 0 errors, two comment tokens and the handoff.py command for `$x = "a"#don't`, newline, call, newline, `#can't`, and for the `$a[0]#don't` form; checkFrameCaller at head admits both to the main session. With a space before `#` the same text is DENY. `$x = "a"#don't`, newline, `echo "handoff frame"` is admitted at base and DENY at head, so the false refusal is new. The hidden call is the paired-apostrophe form the new reader was built to close, and it is no documented limit. The effect is contained to an unusual spelling. The fix leaves siblings standing: `$x = $a#don't`, `$x = 5#don't`, `$x = 1 +#don't`, `$x = $a.b#don't` and `$x = $i++#don't` each hold a comment by the parser and are each admitted at head, and none follows a quote, `]` or `=`. Its restriction to expressions also misses `echo "a"#b` and `echo $a[0]#b`, which the parser reads as comments in a command's arguments. | instance | - | class:command-guard-reads-one-spelling |
| 7 | correctness | tools/hooks/scratch-guard.js@d5da9e76:568 | low | low | confirmed | Re-ran both forms in process. At head, `$x = “it's”` followed by a newline and `echo "handoff frame"` is DENIED as an open quote; the base 1fd9b201 admits it, so the diff introduced this false refusal through buildLexedView. The PowerShell parser reports 0 errors on it and finds one echo command. The `echo ‘a"b’; python ... ; echo ‘c"d’` form is admitted at head although the parser finds the python call as its own command, but the base admits it too, so that half is not a regression. buildLexedView tests only the ASCII signs while its comment says it reads quotes 'as the tool itself reads quotes', and neither the header nor the README names the form. It needs typographic quotes together with an ASCII quote and both words, so the effect is very narrow. Fix: the code option as worded opens a new escape. I folded the signs in a scratch copy of buildLexedView only: both cited forms were cured, but `iex “python tools/roles/handoff.py frame x”`, denied today, became admitted, because the view blanks the text while the token pattern and readWordText still know only ASCII quotes. The documentation option alone is safe. | unsound | - | class:command-guard-reads-one-spelling |
| 8 | seams | tools/hooks/scratch-guard.js@d5da9e76:3228 | medium | - | refuted | Pre-existing, so out of scope. All five forms are admitted at head as claimed, but the base 1fd9b201 admits the same five in my replay, and the finder concedes there is no regression. The documentation gap is also unchanged: the base header and README already said a quoted command such as eval's is read, and their escape lists already omitted a parenthesised runner argument and an attached `env -S"..."`. The diff neither introduced the escape nor made it reachable. The new README sentence says a quoted word is read 'only where' it stands after a runner, which is a limit and not a promise that every spelling is caught. Fix, judged apart: listing a runner's argument in parentheses and the attached env value would cover the cited forms and the siblings I probed, `iex @("...")` and `powershell -Command ("...")`. | sound | command-guard-reads-one-spelling | - |
| 9 | seams | tools/hooks/README.md@6df29ea8:879 | low | - | refuted | Pre-existing, so out of scope. At head `pwsh -File ask.ps1 "..."`, `powershell -File ...` and `zsh ask.sh "..."` are denied and `bash ask.sh "..."` is admitted, as claimed, but the base 1fd9b201 gives the same four answers. The sentence complained of is not new either: the base README already said no call is read 'in the arguments of a launched script', and the base header said the same, with no mention of other shells. The diff narrowed this class: `./ask.sh "..."` and `env ./ask.sh "..."` were denied at base and are admitted now. Fix, judged apart: it names only shells other than bash and sh, while `ssh host ./ask.sh "..."` and `cmd /c ask.cmd "..."` are refused the same way. | instance | - | - |
| 10 | verification | tools/hooks/scratch-guard.test.sh@2fd872a4:2401 | medium | medium | confirmed | Read at HEAD. The AC8 program passes an arm on `runs.some(status === 2 && stderr includes the stub's words)`. Of its four payloads, only the `ls` Bash call carries an agent_type, and `checkFrameCaller` runs on that call too, but the frame payload and the Edit payload are untyped. main's comment documents the frame arm as failing closed for every caller, and its catch is unconditional. If the catch became `data.agent_type ? null : {deny}`, payload 4 (untyped) would still exit 2 with the stub's words, so the row would stay ok. The only other throw row for this arm, CH29-AC7 at line 2108, passes `-`, the main session. No other row in the suite's throw grep reaches the arm. The check is new in this diff. The shipped catch is correct today, so the effect is a test gap. Judged from source; the suite was not run. Fix: it cures checkFrameCaller and checkRouted. checkFreeAction is left standing: `runFreeAction`'s catch also exits 2 for every caller, and under `some` a narrowing of it by agent_type would still pass on one payload. | instance | - | class:observed-by-claim-no-arm-discharges |
| 11 | verification | tools/hooks/scratch-guard.test.sh@2fd872a4:1782 | medium | medium | confirmed | Reproduced. I compiled the hook in memory with each rule cut and checkFrameOrder stubbed to null, and ran the 166 payload and caller pairs built from SG26_FORMS, SG26_NEAR, SG31_QUOTES and the three AC5 framings. The uncut hook and all seven cuts gave 0 reds. The verdicts on the finder's commands did change. With the `#` prev test cut, `echo a#b; <call>` and `[ $# -gt 0 ] && <call>` went from deny to null. With the continuation branch cut, both split calls went from deny to null. With arith, the tab strip, the CR strip or the second heredoc tag cut, a sound `handoff.py check` went from null to a 'left open' refusal. With the here-string `open = true` cut, the 'left open' reason was lost. buildLexedView is new in this diff. The shipped lexer answers all of these correctly, so this is a coverage gap. Fix: the proposed rows give the right verdicts on the uncut hook and red each of the seven cuts. Other rules of the same lexer stay unheld, though. These cuts also gave 0 reds: `if (depth === arith) arith = null`, where `echo $((1+2)); cat <<E` with an apostrophe in the body then `check` goes from null to open; the escape skip in scanDouble, where `echo "a \" b"; <check>` goes from null to open; and the `depth === 0` test on a nested `)`, where a subshell inside `"$( )"` goes from deny to the open reason. | instance | - | class:observed-by-claim-no-arm-discharges |
| 12 | verification | tools/hooks/scratch-guard.test.sh@2fd872a4:1741 | low | low | confirmed | Reproduced. With `a.slice(runner + 1)` replaced by `a` in scanHandoffCalls, all 166 payload and caller pairs kept their verdicts (0 reds), while `grep 'handoff.py frame x' bash` went from null to deny. No SG26_NEAR line puts a runner's name after the quoted words. Spec 31 line 90 states this case as the reason for the rule, so the stated behaviour has no check. The rule is new in this diff. The shipped code is correct, and the shape is narrow. Fix: the row reads null on the uncut hook and deny under the cut. SG26_NEAR runs each line for two callers, so raising the floor by 2 is right. | sound | - | class:observed-by-claim-no-arm-discharges |
| 13 | intent | tools/hooks/scratch-guard.js@d5da9e76:3228 | medium | medium | confirmed | I loaded the hook at 1fd9b201 and at 1c2b83e7 in memory and called checkFrameCaller as gov-builder. All eight cited commands are admitted at base and DENY now, and so is `echo bash "W"`. The cause is line 3228: findIndex takes any argv word whose basename is on COMMAND_RUNNERS, and line 3230 walks every later word holding whitespace. In these commands bash, env, trap or watch is an option value, a pattern or a path, so nothing runs the text. The documented false refusal covers `a runner that only prints or searches them`, with `ssh host "grep ..."` as its example. It does not cover a word that merely spells a runner's name. README lines 877-880 say a search or a commit message that quotes the words passes. The effect is contained: the refusal is loud, needs both words in one command in that order, and the replay met none. FIX: both variants lose real calls the hook refuses today. Position plus an open-ended launcher list admits any launcher left off it: `docker exec c sh -c "F"` and `"$R" bash -c "F"` are DENY at base and now. Exempting heads such as git admits `git bisect run bash -c "F"`, which is DENY now, and restores the open-ended reader list this unit removed: `ack -e bash 'W'` stays refused. | unsound | - | class:command-guard-reads-one-spelling |
| 14 | intent | tools/hooks/scratch-guard.test.sh@2fd872a4:2401 | low | low | confirmed | The derived row at tools/hooks/scratch-guard.test.sh@2fd872a4:2401 asserts only status 2 and `stub: <arm> throws`. A search of tools/ finds `the role-gate arm threw` only in tools/hooks/instructions.toml@5f30d97d:681 and the generated tools/hooks/messages.json@6aa77c86:161, and in no suite. The catch at tools/hooks/scratch-guard.js@d5da9e76:4130 renders guard-threw.role-gate with the error text. Every sibling guard-threw message also carries the error, so a swapped key would leave the row green. Step 2 of round 2's L2 fix asked for a row `expecting exit 2 with the role-gate arm's threw text`. Unit 31's AC8 asks for the same text, and the ledger shows it was met by a one-off probe. The shipped text is right today, so this is a test gap only. FIX: the proposed row cures the role gate. The write gate's own text, `the write gate threw` (tools/hooks/instructions.toml@5f30d97d:670), is also asserted by no row in the suite, so the same key swap in checkRouted's catch would stay green. | instance | - | class:observed-by-claim-no-arm-discharges |
| 15 | intent | tools/hooks/scratch-guard.js@d5da9e76:586 | low | low | confirmed | I blanked each cited line in memory and called checkFrameCaller as gov-builder. With line 586 cut, `echo $((1<<2))`, newline, `git log --grep 'W'` goes from admitted to DENY as left open. With line 531 cut, the `<<-EOF` command with a tab-indented body and tag does the same. No row of SG26_FORMS, SG26_NEAR, SG31_QUOTES or the CH31 run_writer rows holds a `<<-` or a shift. The suite's only such rows (3166-3168 and 3185-3187) sit in the leak arm's tables, which do not read buildLexedView; its one reader is the frame caller's opts.words walk. The code is right today, so this is a test gap. FIX: the two proposed near-misses do red when their rules are cut. Other stated rules of the same lexer have no row either. With the `<<<` exception cut, `cat <<<x`, newline, the search goes to DENY. With the CR trim on a tag's line cut, a CRLF heredoc followed by the search does too. | instance | - | class:observed-by-claim-no-arm-discharges |
