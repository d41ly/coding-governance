**Serves:** diff-review TOOL-aCountedHours-29 TOOL-aCountedHours-30
**Caused-by:** TOOL-aCountedHours-29

# Diff review, round 2: TOOL-aCountedHours-29 and -30, the repairs of round 1

Tier-2 · 2026-12-22 · on `branch/focused-bell-ce5720` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). Unit 29 changes the hook that reserves `handoff.py frame` to the prompt writer: it now finds the call behind more launch forms, holds a prompt writer to its own work order, and refuses it `render`. Unit 30 changes the roles kit: the spec-drift block is filled only for a destination that writes product, a unit's own commits are listed apart, and every printed spawn command carries `--part pointer`. Line refs are pinned to blobs at the reviewed sha `1fd9b201`: `scratch-guard.js@c1c1b06d`, `scratch-guard.test.sh@7ac6d4c0`, `render_agents.py@6ac92276`, `handoff.py@d80f691b`, `tools/hooks/README.md@66ea1627`, the unit 30 spec `@f87a6563`.

**Reviewed range:** `d308cf4c21b297f60f3bc46a06a3b42cd3c6af81...1fd9b201bc746eaa44ee2550cbf2d0b3b5e11e6f`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. One item is HIGH and should be fixed before the build closes.

- H1: an apostrophe in a comment, an escaped quote or a PowerShell here-string hides a later `handoff.py` call from the hook.

Three items are MEDIUM:

- M1: the hook now refuses ordinary searches, comparisons and record commands that only quote the words `handoff.py frame`.
- M2: three refusal branches of the own-work-order check have no test.
- M3: unit 30 is CLOSED while its live-spawn criterion is still owed, and three sibling units carry the same debt.

Two items are LOW, both test gaps.

## Review shape

Intensity **full** · raw **14** · confirmed **10** · refuted **2** · merged **2** · unverified **0** (0 uncertain) · precision **0.86**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 3 | 2 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 3 | 1 | 2 | 0 | 0 | 0 | 0.33 |
| verification | yes | 3 | 2 | 0 | 1 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

The 10 confirmed findings form **6 items**. M1 holds five of them, ids 2, 4, 5, 7 and 12. All five are one rule in `scanHandoffCalls`: a quoted word is judged as a command unless an exemption applies. Every other item holds one finding.

Adjudicated, by item: **0 BLOCKER · 1 HIGH · 3 MEDIUM · 2 LOW** (6 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 1 HIGH · 7 MEDIUM · 2 LOW** (10 findings).

Every finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 2 duplicate refutations counted as merged confirmations (id 3 into id 2, id 9 into id 7), 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 1 judged sound, 2 judged UNSOUND, 7 judged INSTANCE-ONLY (each cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 7, high to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: supplied for security, correctness, seams, verification and intent.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 4 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 56 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 5 lenses: security 12, correctness 11, seams 11, verification 11, intent 11.
- By design: the caller's byDesign.
- Shown to synthesis: 2 refuted findings and 1 same-address pair. Id 6 is a twin of id 1 (see H1). Id 8 is a twin of nothing confirmed.
- Dispositions: unclassed is `refuse`. 56 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or batch died, and no verdict was demoted or discarded.

## HIGH

### H1. An apostrophe that is not a shell quote hides a later `handoff.py` call from the hook (id 1)

- **Where:** `tools/hooks/scratch-guard.js@c1c1b06d:3084` (`scanHandoffCalls`). The cause is in the view it reads, `buildCommandView` at `tools/hooks/scratch-guard.js@c1c1b06d:449`.
- **What is wrong:** `buildCommandView` pairs quotes before comments are blanked, and it knows neither PowerShell here-strings nor an escaped quote outside quotes. A stray apostrophe opens a quoted run that swallows the text up to the next quote or the end, the call included. `checkFrameCaller` admitted each of these:
  - Bash `# it's a frame`, a newline, then `python tools/roles/handoff.py frame x`
  - Bash `printf %s don\'t | python tools/roles/handoff.py frame x`
  - `# don't retry` on the line before the call, in both tools
  - a PowerShell `@'...'@` here-string holding `it's`, piped to `python tools/roles/handoff.py frame x`
  - the same here-string followed by `python tools/roles/handoff.py render --role gov-builder --framed-by a1`, run as `gov-prompt-writer`

  The controls spelled `dont` and `its` are refused.
- **More forms the skeptic observed:** a PowerShell backtick-escaped quote, the same inside a double-quoted string, Bash `$'don\'t'`, and two comments whose apostrophes pair around the call (`# don't`, the call, `# can't`).
- **Consequence:** an ordinary comment or contraction skips the caller check, with no evasion intended. The main session or a builder can run `frame`, and a prompt writer can frame another agent's work order or run `render --framed-by`. Piping a framing from a here-string is a natural PowerShell form. The escape list in the header and at `tools/hooks/README.md@66ea1627:881` does not name this one.
- **Scope:** `buildCommandView` is unchanged in this range, and the base hook already admitted these forms to a builder and the main session. The own-work-order binding, the `render` refusal and the escape list are new here, and the first two are what the apostrophe skips.
- **Fix (the finder's was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Under `opts.words`, build the view with one left-to-right lexer per tool that settles comments, escapes and quotes in the same pass.
  - Bash: a word-initial `#` comment, a backslash escape outside quotes and inside double quotes, `$'...'` with its backslash escapes, plain single quotes, and heredoc bodies.
  - PowerShell: `#` and `<# #>` comments, `@'...'@` and `@"..."@` here-strings, a backtick escape outside quotes and inside double quotes, and doubled quotes.
  - Refuse as undecidable when the lexer ends inside an open quote and the raw text names handoff with `frame` or `render`.
  - Add a deny row for each form, including two apostrophes in comments on either side of the call.
- **The finder's proposal cures the cited instance alone.** It special-cased here-strings, `#` comments and the Bash backslash, or refused when the view ended in an open quote. The paired-apostrophe form defeats that second option.
- **Left-shift gate:** in the `scratch-guard self-test` leg, cross each quoting form above with the refused callers and with both verbs, beside `SG26_FORMS`. Each row should be seen to exit 0 against the present view first.
- **Refuted twin, flagged only:** id 6 (seams) describes the same defect in its PowerShell here-string form. Its skeptic reproduced the behaviour and refuted the finding as pre-existing. It is not counted here and changes no grade.

## MEDIUM

### M1. The hook refuses ordinary commands that only quote the words `handoff.py frame` (ids 2, 4, 5, 7, 12)

- **Where:** `tools/hooks/scratch-guard.js@c1c1b06d:3068` (`HANDOFF_READERS`), and the quoted-word walk at `tools/hooks/scratch-guard.js@c1c1b06d:3095`.
- **What is wrong:** `scanHandoffCalls` judges every quoted word holding a space as a command of its own. The exemptions are a command whose first word is on a short reader list, a script launched by a literal launcher, and an interpreter's inline program. Any other command that quotes the words is refused, for every caller. The base hook admits all of these, and this range refuses them:
  - **Searches (ids 2, 7, 12):** `git ls-files | xargs grep -n 'handoff.py frame'`, `find . -name '*.md' -exec grep -l 'handoff.py frame' {} +`, `zgrep`, `ack`, and PowerShell `sls` and `findstr`.
  - **Comparisons (ids 2, 4, 12):** PowerShell `-match`, `-cmatch`, `-eq` and `-replace`; Bash `[ "$x" = "..." ]`, `[[ ... ]]`, `case`, and a `for` list.
  - **Writes and messages (ids 4, 7, 12):** `Set-Content -Value "..."`, `Write-Error "..."`, `"$GIT" commit -m "..."`, and a record command held in a variable, `$N --text "..."`.
  - **Arguments of a script (ids 5, 7):** `./tools/ask.sh "why does handoff.py frame refuse"` and `"$PY" tools/memory-recall/query.py "..."`. The same question through a literal `python` or `bash` is admitted. `checkGateSuite` at line 2875 already treats a head spelled as a path as a script, so the file holds two answers to one question.
- **Consequence:** the hook runs on every Bash and PowerShell call, so any session can lose a search, a recall query or a record write. Unit 29 S4 says a search for the words stays admitted. The header and `tools/hooks/README.md@66ea1627:878` name quoting as the remedy, and these commands already quote. The effect is contained: the command must hold these words, the refusal is loud, and the command can be reworded.
- **Fix, one for all five findings:** walk a quoted word only where something executes it, and walk none otherwise.
  1. Use id 12's class-level rule: walk a quoted word only where the same `argv` holds a basename that runs its argument as a command. Its list is `eval`, `iex`, `invoke-expression`, `env`, `watch`, `ssh`, `bash`, `sh`, `dash`, `zsh`, `ksh`, `pwsh`, `powershell` and `cmd`. Its skeptic ran this rule in a scratch copy: every `SG26_FORMS` row stayed refused, and every near-miss that finding cites was admitted, with `ack`.
  2. Add the executors id 4's corrected fix also names: `start-process`, `trap`, `sg` and `su`. Compare basenames with the path and `.exe` dropped, so `/bin/zsh -c "..."` and `/usr/bin/env -S "..."` stay refused, as id 5's corrected fix requires.
  3. Keep the unquoted script-word match for every head that is no reader, so `xargs python .../handoff.py frame` stays refused. Keep the present handling of `bash -c` and `sh -c` bodies and of launched scripts.
  4. Add the refused commands above to `SG26_NEAR`, with one reader on no list, such as `ack`. Add `xargs bash -c`, `find -exec sh -c`, `pwsh -Command`, `cmd /c`, `zsh -c`, `/bin/zsh -c`, `/usr/bin/env -S` and `watch` to `SG26_FORMS`. Raise `FLOOR_ASSERTIONS` by the rows added.
  5. State the rule and its list in the header and the README.
- **One conflict between the skeptics' fixes, settled here:** id 4's corrected list includes `xargs`. Walking every quoted word behind `xargs` would keep refusing `xargs grep '...'`, which ids 2, 7 and 12 require to pass. `xargs` is therefore left off the list, and `xargs bash -c` is caught by `bash`. The combined list has not been run.
- **How each fix was judged:**
  - Ids 2, 7 and 12 were INSTANCE-ONLY. The finders' proposals, mostly longer reader lists, cure the cited commands alone.
  - Ids 4 and 5 were REJECTED. The steps above carry the skeptics' corrections.
- **Left-shift gate:** the `SG26_NEAR` rows of step 4, in the `scratch-guard self-test` leg, each seen to exit 2 on the present walker first. For the class, a line in `memory/gotchas/command-guard-reads-one-spelling.md`: its advice to except "a known reader such as `grep`" is the rule that produced this item, so it should say to list what executes a string.
- **Merged duplicates:** id 3 (into id 2) and id 9 (into id 7) report this same defect. The harness counts them as merged confirmations, not as findings of their own.

### M2. Three refusals of the own-work-order check have no test (id 10)

- **Where:** `tools/hooks/scratch-guard.js@c1c1b06d:3122`, `:3126` and `:3130`, in `checkFrameOrder`.
- **What is wrong:** no suite row reaches three branches.
  - The prompt holds other than one marker, the marker is not its first line, or its role is not `gov-prompt-writer`.
  - No checkout root is found.
  - The work order file cannot be read.

  Every existing row uses a transcript that opens with one valid prompt-writer marker, and a cwd inside a checkout. None expects `does not open with the one marker` or `cannot be read under`. The unit 29 ledger records a missing file as probed by hand only.
- **Consequence:** this check holds a prompt writer to its own work order. Any of these branches could be deleted, or changed to admit, with the suite still green. The code is correct today, so the effect is an unguarded regression.
- **Fix (the finder's was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** add five `run_writer` rows and raise `FLOOR_ASSERTIONS` by five.
  1. The default marker role, `gov-spec-writer`, expecting `does not open with the one marker`.
  2. A lead line before the marker, expecting the same text.
  3. The work order removed before the call, expecting `cannot be read under`.
  4. A cwd under `$SG_NOREPO` with no `CLAUDE_PROJECT_DIR`, expecting `no checkout root was found`.
  5. A prompt whose first line is the writer's own valid marker and which holds a second well-formed `gov:handoff` marker on a later line, passed through `write_sw7_pointer`'s line-ending argument, running `frame` on its own work order, expecting `does not open with the one marker`.

  Then cut `marks.length`, the first-line test, the role test, the no-root return and the read catch one at a time, and see the matching row exit 0.
- **The finder's proposal cures the cited instance alone.** It is rows 1 to 4, which leave the marker-count condition untested.
- **Left-shift gate:** those five rows in the `scratch-guard self-test` leg. The class entry `rule-stated-with-no-check-that-fails` already asks for one case per clause, seen red with that clause alone dropped.

### M3. Unit 30 is CLOSED while its live-spawn criterion is still owed (id 13)

- **Where:** `memory/builds/aCountedHours/spec/2026-12-22-spec-TOOL-aCountedHours-30.md@f87a6563:3`.
- **What is wrong:** AC5 requires a live `gov-prompt-writer`, framing `gov-spec-writer` over a spec with a deleted path, to return `framed`. That is step 4 of round 1's H3 fix. The unit's acceptance ledger, line 21, says `not observed in the pass, owed to the main loop`. No later record discharges it, and neither the build README nor BACKLOG lists it as owed.
- **Consequence:** the build index shows the H3 repair as finished, but the only end-to-end check of the recovery route is missing. Arm 28 covers the renderer half. Whether the changed role text stops the wrong refusal in a live agent is unknown.
- **The same debt stands in three sibling CLOSED units:** unit 25 AC10, unit 26 AC10 and unit 27 AC8 are each recorded `owed after the pass`, with no later observation in their ledgers.
- **Fix (the finder's was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** before the build closes, the main loop runs every live-spawn criterion its ledgers record as owed: TOOL-aCountedHours-25 AC10, -26 AC10, -27 AC8 and -30 AC5. Record each observed outcome in that unit's acceptance ledger. Until then, list all four as owed in the build README.
- **The finder's proposal cures the cited instance alone.** It runs or lists AC5 only.
- **Left-shift gate:** a check in the `memory hygiene` leg that refuses a CLOSED spec whose acceptance ledger still marks a criterion `owed`, unless the build README lists that criterion as owed.

## LOW

### L1. The cut-off of the new "this unit's own commits" list is never tested (id 11)

- **Where:** `tools/roles/render_agents.py@6ac92276:1460` (arm 28), testing `tools/roles/handoff.py@d80f691b:1425`.
- **What is wrong:** the cut case sets `FRAME_LIST_BOUND` to 1, but the fixture holds exactly one commit of the unit's own. Only the drift list is cut. The own list's tail, `, the others too`, is never printed or asserted.
- **Consequence:** an own list that ignored the bound, miscounted its remainder or printed the wrong tail would pass arm 28. The effect is limited to one advisory line a prompt writer reads.
- **Fix (judged SOUND by the skeptic):** add a second commit whose subject names `PLAY-aFixture-1` alone to the `check_orienting_arm` fixture, and update the expected lists. In the bound-of-1 case, also assert that the own list ends in a `… and 1 more` line ending `, the others too`. Staged break: pass the own list unbounded, or drop its tail, and see the arm red.
- **Left-shift gate:** that assertion in arm 28, in the `roles render selftest` leg. The class entry is `fixture-passes-by-finding-nothing`.

### L2. The class-level gates round 1 named for three findings were neither built nor declined (id 14)

- **Where:** `tools/hooks/scratch-guard.test.sh@7ac6d4c0:2015`, and the untested catch around `checkRoleGate` at `tools/hooks/scratch-guard.js@c1c1b06d:3996`.
- **What is wrong:** round 1's L3, M5 and M3 got their instance rows, but not the class gates that report named. Neither spec's non-goals declines them.
  - **L3 is a live gap.** `main` documents the role-gate check as failing closed when it throws, and no row makes it throw. The shell-write, read, routed and frame checks each have such a row.
  - **M5 and M3 are weaker.** The skeptic found that existing checklist entries nearly cover both.
- **Consequence:** the next check that must fail closed can ship with that branch untested. Nothing in shipped behaviour is wrong today.
- **Fix (the finder's was judged INSTANCE-ONLY; this is the skeptic's class-level fix):**
  1. In the scratch-guard suite, count the arms of `main` documented as failing closed, and require one preload row per arm that makes it throw.
  2. Add the missing row for `checkRoleGate`, run as a role agent and expecting exit 2 with the role-gate arm's threw text.
  3. Add the M5 and M3 lines to `memory/gotchas/observed-by-claim-no-arm-discharges.md`.
- **The finder's proposal cures the cited instance alone.** It allowed a checklist entry in place of the L3 check, which would leave the role-gate catch untested.
- **Left-shift gate:** the count check of step 1, in the `scratch-guard self-test` leg.

review-shape kind=diff-review round=2 intensity=full at=synth raw=14 confirmed=10 refuted=2 merged=2 unverified=0 blocker=0 high=1 medium=7 low=2 agents=11 out-tokens=111220 trigger=owed shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=4 count=1 state=CONVERGING
## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/hooks/scratch-guard.js@c1c1b06d:3084 | high | high | confirmed | Reproduced by requiring the hook as archived at 1fd9b201 and calling checkFrameCaller. For the main session, gov-builder and gov-prompt-writer it returns null for Bash `# it's a frame` + newline + `python tools/roles/handoff.py frame x`, Bash `printf %s don\'t \| ...frame x`, `# don't retry` before the call in both tools, and the PowerShell here-string holding `it's`. The here-string followed by `render --role gov-builder --framed-by a1` is also admitted to gov-prompt-writer. The controls spelled `dont` and `its` are DENY. Cause: buildCommandView pairs quotes before the `#` comment is blanked (scanCommandHeads blanks Bash comments afterwards, and buildCommandView blanks PowerShell comments only on its already quote-paired output), and it knows neither here-strings nor an escaped quote outside quotes. SCOPE: buildCommandView is unchanged, and base already admitted these forms to a builder and the main session, so that half is pre-existing. The other half is new: this diff adds the prompt writer's own-work-order binding and its render refusal on top of scanHandoffCalls, and both are skipped by an ordinary comment or contraction. The diff also writes the 'What escapes it' list in the header and the README, and neither names this form. FIX: it cures the cited forms but leaves others of the class. I observed the call also hidden after a PowerShell backtick-escaped quote (Write-Output don`'t; ...), after a backtick-escaped quote inside a double-quoted string, and after Bash $'don\'t'. The fail-closed alternative tests for a view ending in an open quote, which `# don't` / call / `# can't` avoids because the two apostrophes pair; that form is admitted too. | instance | - | class:command-guard-reads-one-spelling |
| 2 | security | tools/hooks/scratch-guard.js@c1c1b06d:3068 | medium | medium | confirmed | Reproduced at both commits with no agent_type, gov-builder and gov-prompt-writer. `git ls-files \| xargs grep -n 'handoff.py frame'`, `find . -name '*.md' -exec grep -l 'handoff.py frame' {} +`, PowerShell `gc x \| Where-Object { $_ -match 'handoff.py frame' }` and `gci \| sls 'handoff.py frame'` are each admitted at d308cf4c and DENY at 1fd9b201. Cause: scanHandoffCalls tests HANDOFF_READERS against c.head only, then walks every later quoted word holding whitespace as a command. The documentation covers only an UNQUOTED `handoff.py frame` as refused and gives quoting for a reader as the remedy, which these commands already do. SG26_NEAR has no such row. The effect is contained: a read-only command is refused only when it holds these words, and it can be respelled. FIX: it cures the four cited commands but leaves the class standing. I also observed base-admitted, now-DENY verdicts for `zgrep 'handoff.py frame' x`, `ack 'handoff.py frame' x`, Bash `[[ $x == 'handoff.py frame' ]]`, `for p in 'handoff.py frame' b; do grep $p x; done` and PowerShell `-cmatch`; the proposed lists name none of them. | instance | - | class:a-view-fix-trades-one-blindness-for-another |
| 3 | correctness | tools/hooks/scratch-guard.js@c1c1b06d:3087 | medium | - | refuted | duplicate of id=2. The same line of cause (the HANDOFF_READERS test on c.head alone in scanHandoffCalls) and the same xargs grep and find -exec grep commands; id=2 also covers the PowerShell forms. The behaviour itself is real: all three commands named here, `bash -c "xargs grep 'handoff.py frame'"` included, are admitted at base and DENY at 1fd9b201, while `grep -rn 'handoff.py frame' help` is admitted at both. FIX: it covers only the xargs and find launchers, and leaves `sls`, `-match`, `zgrep`, `ack`, `[[ == ]]` and a `for` list refused, each observed as DENY. | instance | - | - |
| 4 | correctness | tools/hooks/scratch-guard.js@c1c1b06d:3068 | medium | medium | confirmed | Re-ran all eight commands through checkFrameCaller as gov-builder, against the base file and the head file. Base admits all eight and head denies all eight: sls, Where-Object -match, if -eq, -replace, Set-Content -Value, Write-Error, `[ = ]` and `case`. `curl -d "handoff.py frame x" u` is denied too. Cause: scanHandoffCalls walks every quoted word holding whitespace unless the head is in HANDOFF_READERS, launched, or an inline program. The documented residual refusal covers only an UNQUOTED `handoff.py frame`, and the header calls quoting for a reader the remedy, so these quoted refusals are not by design. The effect is contained: the command must name handoff.py with frame, and the caller can reword it. On the fix: the inversion is the right class cure, but its executor list omits heads that head denies today by probe: `pwsh -Command "..."`, `cmd /c "..."`, `zsh -c "..."` and `watch "..."`. As listed it would admit those real calls. The 'at the least' list leaves other heads such as curl refused. | unsound | - | class:a-view-fix-trades-one-blindness-for-another |
| 5 | correctness | tools/hooks/scratch-guard.js@c1c1b06d:3095 | medium | medium | confirmed | Probe: `./tools/ask.sh "why does handoff.py frame refuse"` is DENY at head and admitted at base. The same question through `python kit/ask.py` and `bash tools/ask.sh` is admitted at head. Line 3095 tests `c.launched \|\| c.inline !== undefined` only, and scanCommandHeads sets launched only after a GATE_LAUNCHERS word, so a script run by its path is walked. checkGateSuite at line 2875 does use `c.launched \|\| /[\\/]/.test(c.head)`. The header and README say no call is read in the arguments of a launched script, and list 'a quoted command given to a script as its argument' as an escape, so this refusal contradicts the stated contract. The effect is a contained false refusal. On the fix: it keeps walking path-spelled executors only 'if the previous fix adds an executor list'. Applied alone, the path test would admit `/bin/zsh -c "python tools/roles/handoff.py frame x.md"` and `/usr/bin/env -S "..."`, both denied at head by probe. | unsound | - | class:two-answers-to-one-question |
| 6 | seams | tools/hooks/scratch-guard.js@c1c1b06d:3085 | high | - | refuted | PRE-EXISTING, by the scope rule. The behaviour is real: as gov-builder in PowerShell, the piped @'...'@ body with one apostrophe is admitted, and so is the assigned `$f = @'...'@` form. The same probe over the base file gives the identical result, admit for both, and DENY at both revisions for the plain body and the two-apostrophe body. The finding itself says 'The base hook had the same hole'. The quote pairing sits in scanCommandHeads' tokenizing, whose view this diff did not change for here-strings, so the diff neither introduced the hole nor made it reachable. A prompt writer naming another file was also admitted at base. The spec's AC3 form table lists no here-string form. One detail is wrong: a @"..."@ body holding an apostrophe is DENIED at head; only an odd double quote in it is admitted. On the fix: blanking the body before this walk cures the frame check, but checkRoleGate reads the same scanCommandHeads and would still lose a command after such a here-string. | instance | command-guard-reads-one-spelling | - |
| 7 | seams | tools/hooks/scratch-guard.js@c1c1b06d:3095 | high | medium | confirmed | I called checkFrameCaller in process, with no agent_type, on the hook at 1fd9b201 and at base d308cf4c. HEAD denies the xargs grep, find -exec grep, "$PY" query.py, "$GIT" commit -m, piped sls and findstr forms. It also denies a shortened gov_record form built on $N --text. Base admits all of them, so this diff introduced the refusals. The cause is tools/hooks/scratch-guard.js@c1c1b06d:3087, which tests HANDOFF_READERS on the entry's literal head, and :3095-3098, which walks every quoted word of any other head that is not a launched script. The same recall query with a literal `python` is admitted, so README's 'none in the arguments of a launched script' fails for a launcher held in a variable. The listed escapes cover missed calls. The only documented false refusal is the unquoted one, and these commands already quote. I did not re-run the transcript replay. Graded medium: only commands that mention the phrase are hit, the refusal is loud, and a direct grep or rg works. Fix: the main proposal leaves "$GIT" commit -m, PowerShell -match operands and Add-Content refused. Only its optional allowlist alternative cures the class. | instance | - | class:a-view-fix-trades-one-blindness-for-another |
| 8 | seams | tools/roles/agents/gov-prompt-writer.agent.md:29 | medium | - | refuted | The claimed contradiction is not established. The role text (gov-prompt-writer.agent.md:29-32) exempts the quoted phrase `this unit's own commits`. The heading at tools/roles/handoff.py@d80f691b:1426 is `gone by this unit's own commits: N`, which contains that phrase verbatim and says who deleted the path. render_spec_drift also keeps such a path out of `gone since`, the list of real drift, and lists the deleting commit under `this unit's own commits, <id>` (subject to the 12-line bound). The judging agent therefore sees the deletion attributed to the exempted commits. A refusal needs a reading that ignores that attribution, and the finder observed no run that did so. The proposed heading, `this unit's own commits deleted: N`, relies on the same phrase the present heading already carries. The wording could be plainer, but a wrong refusal is not shown. As a wording change the fix is harmless if arm 28, the README and the spec's sample text move with it. | sound | - | - |
| 9 | verification | tools/hooks/scratch-guard.js@c1c1b06d:3068 | medium | - | refuted | duplicate of id=7. It has the same cause, the head-only HANDOFF_READERS test and the quoted-word walk in scanHandoffCalls, and the same consequence. The facts are true: my in-process probe at 1fd9b201 denied the xargs, find -exec, sls, findstr, `? { $_ -match ... }`, `if ($s -match ...)` and Add-Content forms, and base admits them. SG26_NEAR holds only grep, rg and git among the reader rows. The extra PowerShell forms are further instances of the defect confirmed under id 7, whose fixNote covers them. Fix: its first option leaves Add-Content, "$PY" script and "$GIT" commit refused. Its second option, limiting step 3 to heads that execute a string, is the class cure. | instance | - | - |
| 10 | verification | tools/hooks/scratch-guard.js@c1c1b06d:3122 | medium | medium | confirmed | I read checkFrameOrder and every run_writer row (scratch-guard.test.sh 1995-2013). No row expects 'does not open with the one marker' or 'cannot be read under'. 'no checkout root was found' is expected only by the role-gate rows at 1749 and 1759, which a different message satisfies. All frame rows use a transcript opening with one gov-prompt-writer marker, an existing file and a cwd in a checkout, so cutting step 2, the no-root return or the readFileSync catch leaves them all unchanged. The unit 29 ledger lists 'a missing file' as probed only by the pass's own program. The code is correct today, so the effect is contained to an unguarded regression. The fix's four rows are buildable with write_sw7_pointer and run_writer. They leave the first condition of step 2, marks.length !== 1, without a row: a prompt with two markers whose first is valid is still untested. The fix's own staged break, cutting each condition in turn, would find no red row for that one. | instance | - | class:rule-stated-with-no-check-that-fails |
| 11 | verification | tools/roles/render_agents.py@6ac92276:1460 | low | low | confirmed | In render_agents.py arm 28 the fixture makes exactly one commit whose subject names PLAY-aFixture-1 alone ('its own pass'). The PLAY-aFixture-1 PLAY-aFixture-3 commit and the PLAY-aFixture-12 commit are both listed as drift. With FRAME_LIST_BOUND patched to 1, the own list has length 1, so 'len(lines) > bound' in render_commit_list is false for it. The cut assertion checks only cut[5], cut[7] and a length of 12, all fitting the drift list's overflow. The string ', the others too' occurs only at tools/roles/handoff.py@d80f691b:1425 and in no test. The effect is limited to one advisory line of text. A second own commit plus an assertion on the own list's overflow line exercises the bound, the remainder and the tail. | sound | - | class:fixture-passes-by-finding-nothing |
| 12 | intent | tools/hooks/scratch-guard.js@c1c1b06d:3068 | medium | medium | confirmed | I called checkFrameCaller with no agent_type in the subject's hook and in the hook at d308cf4c21. The subject denies, and base admits, the xargs grep, find -exec grep, sls, findstr, Where-Object -match and Set-Content forms. It also denies '[[ "$x" == *"tools/roles/handoff.py frame x"* ]]'; without a word after 'frame' that form is admitted. scanHandoffCalls tests only the entry's head against HANDOFF_READERS, then walks every other quoted word holding whitespace. Unit 29 S4 says a search for the words stays admitted. The documented limit covers unquoted words only and names quoting as the remedy, which these commands already do. The effect is contained: a refused search needs rewording, and only for commands holding these words. The primary fix clears the cited forms but stays a list of readers. 'ack' with the same quoted text is denied today and is not in the fix, and any other unlisted command taking quoted text has the same fault. The offered alternative, walking a word whose own first word is the script, would still deny the cited 'tools/roles/handoff.py frame' searches. | instance | - | class:a-view-fix-trades-one-blindness-for-another |
| 13 | intent | memory/builds/aCountedHours/spec/2026-12-22-spec-TOOL-aCountedHours-30.md:3 | medium | medium | confirmed | The spec's line 3 reads `CLOSED`. Its AC5 requires a live gov-prompt-writer framing gov-spec-writer over a spec with a deleted path to return `framed`, and marks that as the main loop's own observation. Ledger line 21 says `not observed in the pass, owed to the main loop`. Its closing paragraph says it is unchecked whether a live prompt writer judges the block as its role text says. I searched the build README, BACKLOG and every unit 30 record: only that ledger line mentions AC5 as owed. The later records commit b528e79310 adds seen-red lines and two widen records, and does not discharge it. The README index shows `Build status: CLOSED` with nothing owed. The effect is contained: the ledger states the debt openly, a unit pass cannot spawn an agent, and arm 28 covers the renderer half. Only the live judgement of the changed role text is unverified. The fix cures AC5 but leaves the same debt standing in sibling CLOSED units. Unit 25 AC10, unit 26 AC10 and unit 27 AC8 are each recorded `owed after the pass`, with no later observation in their ledgers. | instance | - | new:unit-closed-with-a-criterion-still-owed |
| 14 | intent | tools/hooks/scratch-guard.test.sh@7ac6d4c0:2015 | low | low | confirmed | Partly overstated, but true for L3. The range's gotcha diff adds three new files and their INDEX rows, and edits no other class record. Neither spec's non-goals nor the brief declines the class gates the review names for L3, M5 and M3. AGENTS.md line 100 asks for a gate for the class or a checklist entry. For L3 the gap is live: `main` in scratch-guard.js (line 3996) catches a throw from checkRoleGate and is documented as failing closed. No row in tools/hooks makes that arm throw, and no .sh suite under tools names `guard-threw`. The shell-write, read, checkRouted and new frame arms each have a throw row. The count check the review asked for would have shown this. The M5 and M3 parts are weaker, because existing entries nearly cover them. `observed-by-claim-no-arm-discharges` already asks for a fixture per branch of a conditional resolver. `rule-stated-with-no-check-that-fails` already asks for one sub-case per clause, seen red with that clause alone dropped. Nothing in shipped behaviour is wrong, so this is low. The fix's either/or for L3 is the problem: a gotcha entry alone would leave the untested role-gate catch standing. | instance | - | class:rule-stated-with-no-check-that-fails |
