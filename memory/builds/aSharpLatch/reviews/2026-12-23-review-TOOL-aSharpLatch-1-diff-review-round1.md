**Serves:** diff-review TOOL-aSharpLatch-1 TOOL-aSharpLatch-2 TOOL-aSharpLatch-3
**Caused-by:** TOOL-aSharpLatch-1

# Diff review, round 1: aSharpLatch, three small guard fixes

Tier-2 · 2026-12-23 · on `branch/fix-guards-47c3da` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range spans 44 files, +3263/−68 (DERIVED from `git diff --shortstat` over it). TOOL-aSharpLatch-1 makes the role gate read the command a PowerShell assignment runs. TOOL-aSharpLatch-2 makes two handoff renders at one moment write two prompt files. TOOL-aSharpLatch-3 makes the Tier-2 review refuse a `new:` disposition that names a bug class already on file. Every reference below is `<path>@<sha8>:<line>`, where `<sha8>` is the file's blob at the reviewed sha `61e4d73f`.

**Reviewed range:** `2199c446a025c1c1743a60dfb45e5780cb695556...61e4d73fd95beb495191519ddd85b203cbcca1d4`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No item is a blocker or HIGH. Three items are MEDIUM and five are LOW. M1 and M2 are the two sides of the new assignment step: it still admits the merge bar through some left sides, and it newly refuses some plain values. M3 is an endless loop in the handoff render on a case-insensitive macOS volume. The low items are one misleading count, two missing test arms, one stale record and two stray spacing edits.

## Review shape

Intensity **full** · raw **15** · confirmed **12** · refuted **2** · merged **1** · unverified **0** (0 uncertain) · precision **0.87**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| correctness | yes | 2 | 1 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 8 items, 0 BLOCKER, 0 HIGH, 3 MEDIUM, 5 LOW.
Adjudicated tally by raw confirmed finding: 12 findings, 0 blocker, 0 high, 6 medium (ids 1, 4, 7, 11, 12, 13), 6 low (ids 5, 8, 9, 10, 14, 15).
The tallies differ because M1 covers two findings, M2 three and L4 two. Every finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 1 duplicate refutation counted as a merged confirmation (id 3, a duplicate of id 1), 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 6 judged sound (ids 1, 5, 8, 9, 13, 15), 0 judged UNSOUND, 6 judged INSTANCE-ONLY (ids 4, 7, 10, 11, 12, 14), 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 2 RE-GRADED by the skeptic (ids 5 and 8, medium to low).
- Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 3 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 50 items, acquired by the harness from `--for-diff 2199c446a025c1c1743a60dfb45e5780cb695556..61e4d73fd9`, each assigned to exactly one of 5 lenses: security 10, correctness 10, seams 10, verification 10, intent 10.
- By design: the caller's byDesign.
- Refuted findings shown: 2 (ids 2 and 6). Same-address pairs shown: 0.
- Twin flags: none. Id 6 shares its cause with L1, the widened slug list. It claims a different defect, in the disposition grammar.
- Dispositions: unclassed is `refuse`; 50 class slugs were handed; 258 leg names were read from `tools/gate-legs.json`.

No lens or skeptic batch was lost, and no finding is outstanding.

## MEDIUM

### M1 · Some PowerShell left sides still carry the merge bar past the role gate, and the README says they are covered (ids 1, 12)

**Where:** `tools/hooks/scratch-guard.js@08e443d0:2854` (`ASSIGN_TARGET`) · `tools/hooks/README.md@fefa7e58:814`.

**What is wrong:** the pattern that recognises the left side of an assignment is too narrow in three ways:

- Its cast class has no comma, `+` or backtick.
- Its index stops at the first `]`.
- Its property must be a bare word.

With `BAR` standing for `bash tools/run-gates/run-gates.sh`, a role agent's call is admitted for each of these:

- `[Dictionary[string,int]]$o = BAR` and `[object[,]]$o = BAR`
- `$h."k" = BAR`, `$h.'k' = BAR` and `$h.$k = BAR`
- `$h[$a[0]] = BAR`
- `$x = $y = $h."k" = BAR`

`$o = BAR`, `$h["k"] = BAR` and `[string]$o = BAR` are refused as intended.

**Consequence:** the merge bar, a self-test suite or a long sleep still runs from a role agent through these forms. The base admitted them too. What is new is the README's claim that the step works "with any type cast" and with "an index or a property". The limits it lists name neither the casts nor the properties above, so a reader trusts coverage that is not there. The effect is contained, because the spellings are unusual and the common ones are refused.

**Fix (id 1 judged SOUND; id 12 judged INSTANCE-ONLY, so its skeptic's class-level fix is used):**

1. Admit `,`, `+` and a backtick in the cast class, in `ASSIGN_TARGET` and in the lookahead of `ASSIGN_LEAD`.
2. Accept a quoted or variable property: `\.(?:\$?\w+|'[^']*'|"[^"]*")`.
3. Allow two nested index levels. With Q = `'[^']*'|"[^"]*"|[^\[\]'"]`, the index is `\[(?:Q|\[(?:Q|\[(?:Q)*\])*\])*\]`.
4. Replace "any type cast" and "an index or a property" in the README with the exact forms. List what stays admitted, deeper nesting and a script-block property, in the README and the hook's header.
5. Add one refused row per form to `scratch-guard.test.sh`, and repeat the AC4 timing probe.

The finder's proposal on id 12 cures the cited instance alone. It leaves out the variable property and the deeper index.

**Left-shift gate:** the refused rows in the SL1-AC1 loop, run by the `scratch-guard self-test` leg. Each row must exit 0 against the current pattern first. Disposition `class:command-guard-reads-one-spelling`.

### M2 · The step newly refuses plain values that run nothing (ids 4, 7, 11)

**Where:** `tools/hooks/scratch-guard.js@08e443d0:2855` (`ASSIGN_LEAD`) · the admit loop at `tools/hooks/scratch-guard.test.sh@e300146d:1709`.

**What is wrong:** the lookahead that spares an expression knows only a value opening with a quote or a `$`, past one cast and one comma. Any other opener is stepped, and the stored path is then read as a command. With `PATH` standing for `tools/run-gates/run-gates.sh`, these were admitted at the base and are refused now:

- `$p = 1,"PATH"`, `$p = ,,"PATH"` and `$p = [int]1,"PATH"`
- `$p = !"PATH"`, `$p = +"PATH"` and `$p = -"PATH"`
- `$h = @{a="PATH"; b=1}`

The admit loop holds no row for these openers, so the suite stays green.

**Consequence:** a role agent that stores a gate path in a list, an expression or an unspaced hashtable is refused, though nothing would run. The change's stated intent is that plain-value assignments stay admitted. Neither the header nor the README lists this limit. The effect is contained: the forms are uncommon, and with a space before the quote, as in `1, "PATH"`, they are still admitted.

**Fix (all three judged INSTANCE-ONLY; this is a skeptic's class-level fix):** end the lookahead, after the optional cast, with every opener of a PowerShell expression. Id 7's skeptic gives the pattern:

`(?!\s*(?:\[[\w.[\]\s]*\]\s*)?(?:[-+!,"'$]|@\{|\.?\d))`

Then add one SL1-AC2 row per opener: hashtable, cast hashtable, digit, `.5`, `!`, `-` and `+`. See each exit 2 against the current pattern first. Raise `FLOOR_ASSERTIONS` by the rows added, and state the wider rule in the hook's comments and the README.

The skeptics of ids 4 and 11 each gave another class-level pattern. The synthesis compared the three in memory, each joined with M1's wider left side:

- Id 7's pattern admits every form cited in the three findings and their notes. Id 4's still refuses the hashtables, `.5,"PATH"` and `![string]"PATH"`. Id 11's still refuses the hashtables.
- All three still refuse the bar behind `&`, `$( )`, `!( )` and `1,( )`, and refuse every left side in M1. No call took over 20 ms on 5,000 repeats of the pieces tried.
- Id 7's pattern has one cost: it admits a gate path whose first folder opens with a digit, `$o = 3rd/PATH`, which is refused today. Either narrow the digit case to a number followed by an operator, or list the form as a limit.

The finders' own proposals cure the cited instances alone.

**Left-shift gate:** the SL1-AC2 rows above, run by the `scratch-guard self-test` leg. Disposition `gate:scratch-guard self-test`.

### M3 · The handoff render loops for ever on a case-insensitive macOS volume (id 13)

**Where:** `tools/roles/handoff.py@052a5fad:899` (`derive_prompt_name`), with the loop in `write_prompt_file` at `:1995`.

**What is wrong:** the next free number comes from the names `prompts_dir.glob(stem + "*")` lists. The regex over those names ignores letter case, but `glob` is case-sensitive on macOS. A prompt already on disk under another letter case is therefore never counted. The same number is derived again, the exclusive open fails again, and the loop has no cap.

**Consequence:** take a prompts folder that holds `...-PLAY-fxFix-1-1-builder.md`, and render for `PLAY-fxfix-1` in the same role. The command never returns and prints nothing. Before this diff it overwrote the file. The build's deviation 2 names this hang and cures it for Windows only. The effect is contained to a slug typed in the wrong case on one platform, and no data is lost. The skeptic judged the macOS run from source and did not execute it.

**Fix (judged SOUND by the skeptic):** list the folder without `glob`, so the case-blind regex decides on every platform:

`used = [int(m.group(1)) for p in (prompts_dir.iterdir() if prompts_dir.is_dir() else ()) if (m := seq_re.match(p.name))]`

**Left-shift gate:** an arm in the roles render self-test that plants a name in another letter case and asserts `derive_prompt_name` answers the next number. It needs no collision, so it reds the current code on Linux as well as macOS. On Windows `glob` ignores case, so the arm cannot red there. Disposition `class:two-answers-to-one-question`: the glob and the regex decide one membership under two case rules.

## LOW

### L1 · The run-integrity line counts every class on file as handed (id 5)

**Where:** `tools/workflows/tier2-review.template.js@40168815:4185` and `:4186`, fed by `classSlugs` at `:3903` · the text at `tools/workflows/instructions.toml@1b5c8ffe:2163` and `:2174`.

**What is wrong:** `classSlugs` used to hold the checklist's slugs. It now also holds every bug-class name on file, and the line still prints its length as `{slugs} class slug(s) handed`.

**Consequence:** a review that swept no checklist would state 209 class slugs handed in this repository, where it used to state 0. On a normal run the number actually handed appears nowhere on the line. The label misleads, but no verdict or disposition reads it, and the same block still says `Checklist: NONE swept`.

**Fix (judged SOUND by the skeptic):** keep the handed slugs in their own constant. Print both counts in `synth-legs-line` and `synth-legs-line-none`, for example `{slugs} class slug(s) handed, {filed} on file`, then re-render. Where the list on file did not arrive whole, print a plain value such as `unknown`.

**Left-shift gate:** an SL3 assertion that a run with no checklist and `classes: ['zeta-old']` states 0 handed. The current code states 1. Disposition `gate:tier2-review self-test`.

### L2 · No test holds the assignment pattern to linear time (id 8)

**Where:** `tools/hooks/scratch-guard.js@08e443d0:2854`; the arm is missing from `tools/hooks/scratch-guard.test.sh@e300146d`.

**What is wrong:** the pattern's comment and criterion AC4 both say a long input does not backtrack. That was measured once, by a scratch probe, and no suite row feeds a long assignment.

**Consequence:** a later edit that allows a dot in the variable name would make the guard quadratic with every row green. In a scratch copy, 5,000 properties then took over half a second. The shipped pattern is linear on every shape the skeptic timed.

**Fix (judged SOUND by the skeptic):** add an arm that calls `checkRoleGate` for PowerShell with 5,000 repeats of a cast, an index, a property and a list member. Assert a generous bound, or roughly linear growth from 2,500 to 5,000. Raise the floor by the rows added.

**Left-shift gate:** the arm above, staged red by admitting the dot in the name class. The property input must carry no ` = <command>` after it; with one, the match succeeds at once and the break stays green. Disposition `gate:scratch-guard self-test`.

### L3 · No test covers the newline fold on the class-slugs line (id 9)

**Where:** `tools/workflows/tier2-review.js@86f17eea:4290`, rendered from `tools/workflows/tier2-review.template.js@40168815`.

**What is wrong:** names on file come from an agent's return, so the line now folds each one through `renderPromptLine`. No arm hands over a name that needs folding.

**Consequence:** reverting to `classSlugs.join(', ')` would leave every arm green, by the skeptic's reading of the suite. A name holding a newline could then add a line to the synthesis prompt. The shipped behaviour is right today.

**Fix (judged SOUND by the skeptic):** add an SL3 assertion with `classes: ['zeta-old\nFORGED'], classCount: 1`. The prompt must hold `zeta-old FORGED` on the slugs line and no line starting with `FORGED`. Raise the floor by one.

**Left-shift gate:** that assertion, staged red by dropping `.map(renderPromptLine)` in the template and re-rendering. Disposition `gate:tier2-review self-test`.

### L4 · The acceptance ledger describes the pattern and suite before the red-fix (ids 10, 14)

**Where:** `memory/builds/aSharpLatch/build/2026-12-23-build-TOOL-aSharpLatch-1-1-acceptance-ledger.md@1fc04213:14` and `:31`.

**What is wrong:** commit `7be5ab922e` rewrote `ASSIGN_LEAD`, added two admit rows and raised the floor. The records beside it kept the old account:

- The ledger still says seven admitted forms, 22 new rows and a floor of 1363. The suite has 24 new rows and a floor of 1365.
- Nothing in the ledger says that the AC1 to AC4 probes or the 796-command replay were repeated on the new pattern.
- Deviation 1 still says the header and README list a false refusal that the same commit removed.
- Section 4 of the unit's spec still prints the old pattern, and S2 names only a quote. No deviation records that a value opening with `$` is not stepped either.

**Consequence:** the unit's evidence reads as if recorded for the shipped pattern, and whoever checks the close's run compares it with the wrong count. Behaviour is unaffected.

**Fix (both judged INSTANCE-ONLY; these are the skeptics' class-level fixes):**

1. Repeat the AC1 to AC4 probes and the replay against the shipped pattern.
2. Restate every figure drawn from the old table: eight PowerShell admitted forms plus the Bash one, the count refused with the lookahead cut, AC3's "17 of the 22 rows", 24 rows and floor 1365 (PINNED 2026-12-23).
3. In deviation 1, record that `7be5ab922e` ended that false refusal. Record too that the shipped pattern departs from section 4 and S2: the lookahead sits after the chain and also stops at a value opening with `$`.

The finders' proposals cure the cited lines alone. If M1 and M2 change the pattern again, do this once, after them.

**Left-shift gate:** no leg joins a ledger's figures to the suite it describes. The home is the existing checklist entry, with this instance added to it. Disposition `class:amendment-leaves-its-other-half-standing`.

### L5 · Two stray spacing edits (id 15)

**Where:** `tools/roles/render_agents.py@9f6012b4:1037` · `tools/roles/handoff.py@052a5fad:899`.

**What is wrong:** `root / "mem"` became `root /"mem"`, and `used = [int(` became `used =[int(`. Neither edit serves the change.

**Consequence:** cosmetic only. Both lines break the spacing of the lines around them.

**Fix (judged SOUND by the skeptic):** restore `root / "mem"` and `used = [int(`. M3's fix rewrites the second line anyway.

**Left-shift gate:** none of the legs handed to this run is named for Python operator spacing. A checklist entry is the proportionate home: read the diff once with whitespace changes shown before committing. Disposition `new:stray-spacing-edit-rides-along`.

review-shape kind=diff-review round=1 intensity=full at=synth raw=15 confirmed=12 refuted=2 merged=1 unverified=0 blocker=0 high=0 medium=6 low=6 agents=11 out-tokens=88996 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/hooks/scratch-guard.js@08e443d0:2854 | medium | medium | confirmed | Re-ran the exported checkRoleGate as gov-builder with tool PowerShell. `$o = BAR`, `$h["k"] = BAR` and `[string]$o = BAR` answer deny. `[Dictionary[string,int]]$o`, `[object[,]]$o`, `$h."k"`, `$h.$k`, `$h[$a[0]]` and `$x = $y = $h."k"`, each followed by ` = BAR`, all answer null (admit). ASSIGN_TARGET at line 2854 shows why: its cast class has no comma, the index stops at the first `]`, and a property is `\.\w+` only. The base admitted every assignment, but this diff adds the README text `with any type cast` ... `an index or a property`, which is false for these forms, and the spec's non-goals exclude only a parenthesis or a left side opening with no `$`. The effect is contained: these are unusual spellings, and the common ones are refused. Fix: I compiled the widened pattern in memory. All ten forms tried then deny, stored quoted paths and `git status` stay admitted, and 5,000 repeats of each part take under 10 ms. The fix also requires any remaining form to be listed as a limit. | sound | command-guard-reads-one-spelling | class:command-guard-reads-one-spelling |
| 2 | security | tools/workflows/instructions.toml@1b5c8ffe:416 | medium | - | refuted | The text is as quoted (unit probe-rest.p3, line 335, not 416) and has no shape check, but the claimed consequence is not new. `.memory-tree.conf` is a shell file that this repo's tools already execute whole. At the base commit it is sourced with `. "$top/.memory-tree.conf"` in tools/runtime/bindings.sh@e6252b19:572, tools/memory-tree/check-memory-hygiene.sh@172beead:208, tools/memory-tree/gov-claim.sh@ca22fa68:625, tools/push-main.sh@fab863cb:1068, skills/session-kickoff/manifest-check.sh@1004ec15:720 and others. A branch that controls this conf can therefore put any command in it and have it run by the ordinary tooling, without a crafted MEMORY_ROOT value. The committed .claude/settings.json hooks also run node scripts from the same tree. `gateManifest` is not a true sibling: it is a caller argument, and checkRepoPath does not reject `$(`, backticks or a double quote either. The probe step crosses no trust boundary the conf had not already crossed, and an ordinary value such as `memory` works. The proposed shape rule would be harmless hardening. | sound | unvalidated-arg-reaches-an-agent-shell-line | - |
| 3 | correctness | tools/hooks/scratch-guard.js@08e443d0:2854 | medium | - | refuted | duplicate of id=1: same line, same constant and same cause (cast class without a comma, index stopping at the first `]`, property limited to `\.\w+`), and the same false README claim. My probe reproduced its four forms as admitted, including `$h.'k'`. Its fix adds only a comma to the cast class, so casts holding `+` or a backtick stay unstepped: `[A+B]$o = BAR` and ``[List`1[int]]$o = BAR`` both answer admit today. It asks for a documented limit only where a form is left out on purpose. | instance | - | - |
| 4 | correctness | tools/hooks/scratch-guard.js@08e443d0:2855 | medium | medium | confirmed | Reproduced by calling checkRoleGate as gov-builder with tool PowerShell on copies of the hook at base and at head. `$o = 1,"tools/run-gates/run-gates.sh"`, `$o = !"<path>"` and `$o = +"<path>"` are admitted at base and denied at head. So are `-"<path>"`, `,,"<path>"`, `[int]1,"<path>"` and `0x1,"<path>"`. The ASSIGN_LEAD lookahead at line 2855 spares only one optional cast, one optional comma, then a quote or `$`, so these expressions are stepped and the joined word's basename matches a G2 runner. The by-design list covers only values opening with a quote or a variable, plus `@("<path>")`, which is denied at base too. The effect is contained: an unusual spelling, role agents only, and a refusal rather than a missed run. The fix is an instance fix: with its regex applied, the three cited forms are admitted, but `$o = -"<path>"` and `$o = ,,"<path>"` are still denied and are admitted at base. | instance | - | gate:scratch-guard self-test |
| 5 | seams | tools/workflows/tier2-review.template.js@40168815:4185 | medium | low | confirmed | At base, classSlugs held only the checklist items' slugs. Line 3903 now appends classesOnFile, while lines 4185-4186 still render classSlugs.length as `{slugs} class slug(s) handed`, and `git ls-files` counts 209 records here. The README (433-436) defines the handed class slugs as the checklist items' slugs and sets `one on file` apart, so by the kit's own vocabulary the RUN INTEGRITY line now misstates the count: 209 handed on a run with no checklist. The effect is a misleading label only. The number is still the true size of the list the disposition check uses, which is what the line's help text says it shows. No verdict or disposition reads it, and the same block still says `Checklist: NONE swept` or gives the checklist item count. The proposed fix separates the two counts at both render sites. The existing synth-classes-none line already covers a list that did not arrive whole, so the on-file count needs a plain value such as 0 or `unknown` there. | sound | degradation-known-but-unreported | gate:tier2-review self-test |
| 6 | seams | tools/workflows/instructions.toml@1b5c8ffe:2196 | medium | - | refuted | The wording is unchanged as cited, but the claimed consequence does not follow. The p1 row reads `an instance of a recurring class this run was handed, <slug> being one of the class slugs below`, and the list below it, `Class slugs (N): ...`, now holds every on-file name. The same prompt's RUN INTEGRITY line calls that same N `class slug(s) handed`. The synthesis is therefore told that the listed slugs are the handed ones, and nothing in the disposition block marks some of them as not handed, so `class:` is not ruled out for an on-file class. checkDisposition accepts it, and spec S3 states that the synthesis is handed these names to choose from. `new:` being ruled out for a listed name is the intended behaviour. The path to `none` and a refused set rests on a reading the prompt does not support, and the finder shows no run that took it. The synth-slugs-none text renders only when no checklist slug and no on-file name exists. Its cause is then still true, its conclusion that every `class:` is refused is right, and a list that was cut is reported by the separate synth-classes-none line. The proposed rewording is harmless. | sound | - | - |
| 7 | verification | tools/hooks/scratch-guard.test.sh@e300146d:1709 | medium | medium | confirmed | I ran the exported checkRoleGate from scratch copies of 2199c446 and 61e4d73f (gov-builder, PowerShell, cwd the worktree). `$h = @{a="tools/run-gates/run-gates.sh"; b=1}` (either quote), `$p = 1,"<path>"` and `$p = !"<path>"` were admitted at the base and are denied at the head. None of them runs a command. The noted `@("<path>")` case is separate: it was denied at both. The by-design note covers only values that open with a quote or a variable. The SL1-AC2 loop at line 1709 holds no such row, and the header and README do not list the limit. The effect is contained: a harmless and uncommon unspaced form is refused, and the spaced `@{ a = "<path>" }` and `1, "<path>"` are still admitted. FIX: a lookahead built as proposed cures the cited forms and keeps `$o = BAR` denied. It still denies `$p = -join"<path>"`, `$p = -1,"<path>"`, `$p = .5,"<path>"` and `$p = !$r+"/<path>"`, all of them new false refusals of the same class. | instance | - | gate:scratch-guard self-test |
| 8 | verification | tools/hooks/scratch-guard.js@08e443d0:2854 | medium | low | confirmed | The gap is real. The `.repeat(5000)` inputs in scratch-guard.test.sh (lines 3399-3406) are all Bash substitution scans, and the SL1 rows are all short. AC4 was only probed once, as the acceptance ledger records. In a scratch copy with the name class changed to `[\w:.]+`, `$a` plus 5,000 `.a` took 551 ms, against 1 ms at the head, and no SL1 row feeds a long assignment. I grade it low: the shipped pattern is linear on every shape I timed, the harm needs a later edit against a comment that warns of it, and the cost would be about half a second on a 10,000-character command. FIX: an arm of this kind catches the regression. The property input must carry no ` = <command>` after it. With one, the match succeeds at once and the dotted pattern took only 3 ms, so the staged break would not go red. | sound | - | gate:scratch-guard self-test |
| 9 | verification | tools/workflows/tier2-review.js@86f17eea:4290 | low | low | confirmed | The diff changed the slugs line from `classSlugs.join(', ')` to `classSlugs.map(renderPromptLine).join(', ')`. readWholeList (line 3272) admits any non-empty unique string, so a name holding a newline can reach that line. I read the SL3 arms: their names are only `zeta-old`, a repeat, a 7 and empty lists. The two assertions on the `Class` slugs line use plain slugs, and no other test file names classSlugs. For such names the fold changes nothing, so by reading, dropping it leaves these arms green; I did not run the suite. It is low because the shipped behaviour is right, and it matters only if the probe agent returns a malformed name. FIX: `zeta-old\nFORGED` with a count of 1 passes readWholeList and folds to `zeta-old FORGED`, so the assertion passes now and would fail with the fold removed. This is the only prompt line that prints the names on file. | sound | - | gate:tier2-review self-test |
| 10 | verification | memory/builds/aSharpLatch/build/2026-12-23-build-TOOL-aSharpLatch-1-1-acceptance-ledger.md:31 | low | low | confirmed | Line 31 of the ledger at head reads 'the suite's own run of the 22 new rows and its floor of 1363'. tools/hooks/scratch-guard.test.sh@e300146d:3798-3801 reads '1365 = 1341 + 24 ... (15 for AC1 and 9 for AC2)' and pins FLOOR_ASSERTIONS=1365. The ledger's AC2 line says seven admitted forms, while the suite's second loop holds eight plus the Bash row, the two `$r` forms among them. Commits 7be5ab922e and 61e4d73fd9 both touched the ledger after the first build commit and left these figures. This is record text only, with no effect on behaviour. The fix corrects AC2 and the closing paragraph, but the AC3 line's '17 of the 22 rows' and the AC2 line's 'five that hold a quoted path' were counted over the same old table and would stay stale. | instance | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 11 | intent | tools/hooks/scratch-guard.js@08e443d0:2857 | medium | medium | confirmed | I loaded the hook at 2199c446 and at head in memory and called checkRoleGate as gov-builder with tool PowerShell. `$p = 1,"<gate path>"`, `$p = ,,"..."`, `$p = +"..."` and `$p = !"..."` each went from admitted to deny, so the diff introduced it. The lookahead in ASSIGN_LEAD passes only one cast, one comma, then a quote or `$`. The README and header name only the unspaced `$p="<gate path>"` as refused in error, so no stated limit covers these forms. The effect is contained: the forms are uncommon, and with a space before the quote (`1, "..."`) they are still admitted. I also ran the proposed lookahead: it admits the four cited forms and showed no slow match on 5,000 repeats. It still refuses siblings that were admitted at the base: `$p = 1,[string]"..."`, `$p = ![string]"..."` and `$p = .5,"..."`. | instance | - | gate:scratch-guard self-test |
| 12 | intent | tools/hooks/README.md:814 | medium | medium | confirmed | At head, checkRoleGate (gov-builder, PowerShell) returns no deny for `[Collections.Generic.Dictionary[string,int]]$o = <bar>`, `[object[,]]$o = <bar>`, `$h[$a[0]] = <bar>` and `$h.'k' = <bar>`, while `[hashtable]$o = <bar>` is denied. The README line says the assignment is stepped 'with any type cast' and with 'an index or a property', and its limits name only a left side holding a parenthesis or opening with no `$`. The base admitted these forms too, but the coverage claim is new in this diff and is wrong for them. The forms are rare and the push-boundary bar still stands, so the effect is contained. I ran the proposed pattern change: it refuses all four cited forms, with no slow match on 5,000 repeats. It still admits `$h.$k = <bar>` (a property held in a variable) and `$h[$a[$b[0]]] = <bar>` (a deeper index), which the same README words cover. | instance | - | class:command-guard-reads-one-spelling |
| 13 | intent | tools/roles/handoff.py@052a5fad:899 | medium | medium | confirmed | tools/roles/handoff.py@052a5fad:899 filters the names that prompts_dir.glob(stem + "*") lists, and only seq_re ignores case. pathlib's glob matches case-sensitively on every POSIX flavour, darwin included. My probe over a folder holding ...-PLAY-fxFix-1-1-builder.md with a PLAY-fxfix-1 stem returned [] under case_sensitive=True and one file under the Windows default. write_prompt_file (line 1995) has an uncapped `while True` that continues on FileExistsError, so an uncounted taken name is derived again for ever. It is reachable: main checks only that the slug in --unit equals --build, and render_handoff checks only build_dir.is_dir(), which a case-insensitive macOS volume answers true for a slug in another case. The base opened with `w` and overwrote, so the hang is new here. Deviation 2 names this hang as the thing it cures, but for Windows only, and the kit supports darwin elsewhere (tools/lib/node_home.py@dea43a22:37). The macOS run itself was judged from source, not executed. The effect is contained: a mistyped-case slug on one platform, no data lost. The fix is sound: iterdir with the IGNORECASE regex found the file in my probe, and the is_dir guard keeps a missing folder working. | sound | - | class:two-answers-to-one-question |
| 14 | intent | memory/builds/aSharpLatch/build/2026-12-23-build-TOOL-aSharpLatch-1-1-acceptance-ledger.md:14 | low | low | confirmed | git show 7be5ab922e moves the lookahead out of the repeated group, adds `$` to it, adds two AC2 rows and raises the floor from 1363 to 1365. Its only edits to the acceptance ledger are two PINNED marks. At head the ledger still says `seven admitted forms`, `17 of the 22 rows` and `the 22 new rows and its floor of 1363`, and nothing in it says that AC1 to AC4 or the 796-command replay were repeated on the new pattern. Deviation 1 still says the header and README list the glued-variable false refusal, and that commit removed it from both. The four red-fix records name only legs and files, so none corrects this. It is a records defect with no effect on behaviour. The fix cures the ledger and deviation 1 but leaves another record of the class: section 4 of the TOOL-aSharpLatch-1 spec still prints the old ASSIGN_LEAD, and S2 names only a quote, with no deviation recording that a value opening with `$` is now not stepped either. | instance | - | class:amendment-leaves-its-other-half-standing |
| 15 | intent | tools/roles/render_agents.py@9f6012b4:1037 | low | low | confirmed | The diff shows both edits: `prompts = root / "mem"` became `root /"mem"` at tools/roles/render_agents.py@9f6012b4:1037, and `used = [int(` became `used =[int(` at tools/roles/handoff.py@052a5fad:899. Neither spacing change serves the intent, though line 899 sits in a hunk that was edited for another reason. Both are purely cosmetic. A scan of the added lines under tools/ and skills/ that differ from a removed line only in whitespace found no other stray spacing edit; the rest are re-indents from the lambda change. The two restorations therefore cover the whole class. | sound | - | new:stray-spacing-edit-rides-along |
