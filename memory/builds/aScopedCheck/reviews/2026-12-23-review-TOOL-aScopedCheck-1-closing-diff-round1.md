**Serves:** diff-review TOOL-aScopedCheck-1 TOOL-aScopedCheck-2 TOOL-aScopedCheck-3
**Caused-by:** TOOL-aScopedCheck-1

# aScopedCheck — Tier-2 CLOSING DIFF review, round 1

*Node `a`, 2026-12-23. Subject: the cumulative diff landing on main, units TOOL-aScopedCheck-1, -2 and -3. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `2199c446a025c1c1743a60dfb45e5780cb695556...8ca61c483a34c030e836cfdf8e204c064dfce993`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or HIGH: five items are MEDIUM and one is LOW.
No finding shows the shipped checks giving a wrong answer today.
Four of the MEDIUM items are missing tests: the new behaviour can break later while its self-test stays green.
The fifth is a help-page command the docs check cannot see.
The LOW item is a stale sentence in a bug-class record.
M1 and M2 extend the same fixture, so they are cheapest to fix together.

## Review shape

Intensity full, raw 6, confirmed 6, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |

Adjudicated tally by item: 6 items (0 blocker, 0 high, 5 medium, 1 low).
Adjudicated tally by raw confirmed finding: 6 (0 blocker, 0 high, 5 medium, 1 low).
The tallies match because each finding is a defect of its own.
Every finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 3/3 returned, 0 DIED.
- 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified.
- 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 3 judged sound, 0 judged UNSOUND, 3 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (finding 3, HIGH to MEDIUM).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: NEITHER `specs` nor `context` was supplied, so the lenses had only the range's commit messages.
- Checklist: 41 items, acquired by the harness from `--for-diff 2199c446a025c1c1743a60dfb45e5780cb695556..8ca61c483a`, each assigned to exactly one lens: security 9, correctness 8, seams 8, verification 8, intent 8.
- By design: none supplied; no caller byDesign and a block of 0.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed is `refuse`; 41 class slugs handed; 258 leg names read from tools/gate-legs.json.

No lens or skeptic batch died, so the run is complete.
The intent lens's zero is weak evidence, because that lens was not handed the specs.

## MEDIUM

### M1. No test fails if the named-file checks stop refusing a bad name (finding 5)

**Where:** `tools/playbook/positional.py@ffa7efaa:259`, `resolve_named_files`.

**What is wrong:** the function promises to refuse a missing name, a directory, an ignored file or a path outside the repository with exit 2, "so none reads as clean".
The refusal works today, but no check holds it.
The `positional-files` plant in `tools/playbook/gov_tag.py` and the `named-files` plant in `tools/playbook/writing_practice.py` pass only valid files, and no `SELFTEST_ROWS` line names the refusal.
The skeptic patched the resolver in memory to drop refused names silently: `positional-files` still printed every wanted line and exited 0.

**Consequence:** the builder and spec-writer roles are now told to run both named-file checks.
If the refusal regresses, a mistyped or ignored path gives a green run over nothing.

**Fix (the skeptic's class-level fix):** in `positional-files`, call the resolver on five names and require a `TagError` from each:

- a missing name;
- a directory;
- an ignored untracked file;
- a path outside the root;
- a tracked file deleted from the working tree.

Make the plant exit non-zero if any is accepted, and add a `SELFTEST_ROWS` line for the count refused.
Observe it red with the `known` check removed (the ignored file catches that) and with the `is_file` check removed (the deleted tracked file catches that).
The finder's proposal lacked the deleted tracked file, so it cures the cited instance alone: with `is_file` removed, its four names are all still refused.

**Left-shift gate:** the new row runs in the existing `tags positional selftest` leg.

### M2. No fixture exercises the named-file narrowing of the producers check (finding 6)

**Where:** `tools/playbook/positional.py@ffa7efaa:342`, `check_producers`, and `read_producers` in the same file.

**What is wrong:** the producers check finds role and template lines that tell writers to cite by `file:line`.
The diff adds a `files` parameter that limits it to the named files.
The `positional-files` plant contains no producer line and no kept producer row, so its output reads `producers · 0 hits, 0 kept rows`.
The skeptic patched `check_producers` in memory to ignore `files`: the plant still reported `5 of 5`, named the second file 0 times and exited 0.

**Consequence:** the code reads correct today, but a regression in either direction would go unseen.
A named run could report other files' producer faults as its own, or miss a new `file:line` directive in a named role file and print green.

**Fix (the skeptic's class-level fix):** in `positional-files`:

- For a named file under a `PRODUCER_PATHSPECS` path, add an unlisted producer line and a stale kept row in `positional-producers.txt`.
- Plant the same faults for a second such file.
- Require the named run to print the whole run's lines for the first file and none for the second.
- Name an untracked producer file, and a tracked one that matches an ignore rule, each holding an unlisted producer line, and require each to be red.

Observe it red in three ways: `files` dropped from the `check_producers` call, the kept rows not narrowed, and `NAMED_FLAGS` dropped from `read_producers`.
The finder's proposal lacked the untracked and ignored files, so it cures the cited instance alone: losing `NAMED_FLAGS` would still pass.

**Left-shift gate:** the extended plant runs in the existing `tags positional selftest` leg.

### M3. The two new `pinned-facts` behaviours have plants that nothing runs, and one plant cannot fail (finding 3)

**Where:** `tools/playbook/writing_practice.py@c760d0f1:578`, the `named-files` and `log-fact` rows of `PLANTS`.

**What is wrong:** the diff teaches `check pinned-facts` to read only named files and to pass over saved prompt logs.
Each behaviour has a plant, but no leg, suite or script runs either one.
`log-fact` also cannot show a break by its exit status.
Its fixture puts the same unpinned figure in five other files, which are always red, so it exits 1 whether or not the log is skipped.
The skeptic ran it both ways: 5 reds unbroken, 6 reds with the log set forced empty, and exit 1 each time.

**Consequence:** the named-files path, which two roles are told to use, can break with no self-test going red.
So can the handling of listed log rows and of `shrink`.

**Grade:** MEDIUM, the skeptic's binding grade; the finder said HIGH.
The live tree already catches much of what the finder feared.
Grading saved logs again would red the merge bar's own leg, and an over-wide skip in `read_fact_rows` would turn the listed rows under `prompts/` stale.
A widened `read_prompt_logs` is pinned by `positional.py`'s self-test.

**Fix (judged SOUND by the skeptic):** add a rows table and `--selftest` to `writing_practice.py`, as `positional.py` has, and wire it as a leg; or add both plants to the plant rows of `adopt-playbook.sh`.
Make `log-fact` judge itself: return 0 only when the red paths are exactly the five files that are not logs and the count line says `1 saved prompt logs passed over`.
Observe it red with the log set forced empty and with the whole `prompts/` folder skipped.

**Left-shift gate:** the self-test leg named in the fix.
A further check could require every `PLANTS` row to be named by a self-test row, which would catch the next plant nobody runs.

### M4. The `--run-checks` test accepts a child that never graded the spec (finding 4)

**Where:** `tools/check-spec-tokens.test.sh@2a2c3509:2480`, the `SC3 AC2` arm.

**What is wrong:** `--run-checks` runs a spec writer's four checks: memory hygiene, spec tokens, lexicon and writing practice.
The only arm that starts them asserts an overall exit of 2 and the line `spec tokens · exit 1`.
The scratch repository declares no spec format and no facts list, so the hygiene and writing-practice children refuse with 2, as the suite's own comment says.
A child started with wrong arguments also exits 2, so the arm cannot tell a broken call from the expected refusal.
No arm covers the lexicon verdict, the `not run` line or a run where every child is green.
The skeptic judged this from source and did not run the suite.

**Consequence:** the spec writer's role now names this one command in place of four.
A change to the arguments of the hygiene or writing-practice child can break that check while the suite stays green.
The effect is contained: the spec writer would still see `exit 2` on that line, and the bar's own legs still grade the tree.

**Fix (judged SOUND by the skeptic):** give the scratch repository a declared spec format and a facts list, so both children can grade.
Assert that a clean spec gives `exit 0` on every verdict line.
Then plant an empty Goal and an unpinned figure, and assert `memory hygiene · <spec> · exit 1` and `writing practice · exit 1`.
Add an arm with one checker missing that asserts its `not run` line.
Observe each red by dropping an argument from the plan in `run_spec_checks`.

**Left-shift gate:** the new arms run in the existing `spec-tokens self-test` leg.

### M5. A documented command wraps across two lines, so the docs check never reads it (finding 1)

**Where:** `help/tags.md@a02694ec:155`.
The blind reader is `read_page_commands` in `tools/govkit/docs_leg.py`.

**What is wrong:** the new command `python tools/playbook/writing_practice.py check pinned-facts <file>...` is one code span broken across two lines.
The docs check matches inline commands one line at a time, so it skips this one.
The script has no `[[usage]]` row in `tools/govkit/usage.toml` and no row in `docs-undocumented.txt`, so on one line it would be reported `UNROWED`.
The `positional.py` command in the same paragraph did get its row and anchor in this diff.

**Consequence:** the documented command is correct today.
If the script or its `check` verb is renamed, the help page goes wrong with nothing red.
A rename of the `pinned-facts` arm would stay unseen even with a row, because the docs check grades only the script, verb and flags.
The skeptic found 13 other wrapped `python` spans under `help/`, all older than this diff and just as invisible.

**Fix (the skeptic's class-level fix):**

- Join the span in `help/tags.md`, and add the `writing_practice.py` `check` `[[usage]]` row and its anchor.
- Make `read_page_commands` read an inline code span that wraps within one paragraph outside a fence, folding the newline to a space and reporting it at its opening line. Reporting such a span as a finding would also do.
- Add a docs fixture plant with a wrapped, unrowed command that must print `UNROWED`.
- Clear whatever the existing wrapped spans under `help/` then surface.

The finder's proposal, joining this span and adding its row, cures the cited instance alone.

**Left-shift gate:** the widened reader makes the existing `docs` leg catch the class.

## LOW

### L1. A bug-class record still describes test coverage this diff removed (finding 2)

**Where:** `tools/playbook/gov_tag.py@09c7b8c1:2457`, the `positional-line-break` plant.
The stale text is the `Gated by` section of `memory/gotchas/splitlines-cuts-a-record-at-a-unicode-break.md`.

**What is wrong:** the record says the plant holds "a handoff with carriage returns above its handed block".
The diff removed that handoff, and the plant now writes only a U+2028 line and a lone carriage return between two citations.
The remaining case, where a line number from git is joined to a file's text, is covered by another plant, `positional-forked-return`, which the record does not name.

**Consequence:** a reader of the checklist is told of coverage that no longer exists.
Behaviour is unaffected.

**Fix (judged SOUND by the skeptic):** amend the `Gated by` paragraph.
Say that `positional-line-break` holds a U+2028 and a lone carriage return between two citations, and that `positional-forked-return` holds the carriage return above a line whose number is joined with git's.
Drop the handed-block clause.

**Left-shift gate:** none exists for prose that describes a plant.
A cheap one would require each plant named under a `Gated by` heading to exist, but it would not have caught this case, where the plant remains and its contents changed.
The class `amendment-leaves-its-other-half-standing` is the checklist entry that covers it.

review-shape kind=diff-review round=1 intensity=full at=synth raw=6 confirmed=6 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=5 low=1 agents=9 out-tokens=63433 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | seams | help/tags.md:155 | medium | medium | confirmed | The diff adds a code span that opens on help/tags.md:155 and closes on line 156. docs_leg.py#read_page_commands applies INLINE_RE, which excludes newlines, to one line at a time, so this command is never read. No [[usage]] row in tools/govkit/usage.toml names writing_practice.py, and docs-undocumented.txt has no script row for it, so check_page_command would answer `unrowed` if the span were on one line. The sibling positional.py command in the same paragraph did get a row and an anchor in this diff. One part of the impact is overstated: check_page_command grades only the entrypoint, verb and flags, so a rename of the `pinned-facts` arm would stay unseen even with a row. A rename of the script or its `check` verb is the real gap. The documented command is correct today, so the effect is contained. On the fix: it cures this span, but the reader stays blind to any wrapped span. A grep finds 13 other line-split python spans under help/, all present at the base, and the next one would be just as silent. | instance | - | gate:docs |
| 2 | seams | tools/playbook/gov_tag.py@09c7b8c1:2457 | low | low | confirmed | The gotcha's `Gated by` paragraph (lines 46-47) still says `positional-line-break` holds `a handoff with carriage returns above its handed block`. The diff removes that handoff and its derive_handed_block call from the plant. At tools/playbook/gov_tag.py@09c7b8c1:2457 the plant now writes only a U+2028 line in the guide and a lone carriage return in BETA.md. The diff touches nothing under memory/gotchas, so this diff made the record stale. It is prose only and no behaviour changes. On the fix: tools/playbook/gov_tag.py@09c7b8c1:2493 `positional-forked-return` does write a lone carriage return above a cited line whose blame number read_grandfathered joins to the file's text, so the proposed wording is accurate. A grep of memory/gotchas finds no other mention of the removed handed-block coverage. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 3 | verification | tools/playbook/writing_practice.py@c760d0f1:578 | high | medium | confirmed | Observed. `git grep` for named-files/log-fact outside memory/ finds the two PLANTS rows (tools/playbook/writing_practice.py@c760d0f1:578-579) and no leg, suite or script. adopt-playbook.sh never names writing_practice.py, and its only legs are `check` and `check one-owner`, neither of which passes files. The unit 2 spec says the plant of AC2 `is run by no leg` and `is a probe`. I ran log-fact: 5 reds, rc 1. I ran it again with positional.read_prompt_logs replaced in memory by an empty set: 6 reds, the log's own figure among them, still rc 1. So its exit does not discriminate. The impact is overstated, which is why I grade it medium. (1) A regression that grades saved logs would red the live leg: the tree's 3018 logs hold 754 facts, and the shrink took their rows off the list. (2) An over-wide skip inside read_fact_rows would turn the 954 listed rows under prompts/ into stale reds. (3) A widened read_prompt_logs is pinned by the positional-log rows of positional.py's SELFTEST_ROWS. What stands ungated is the named-files path that the builder and spec-writer roles are told to use, and the listed-log and shrink handling. The fix is sound: the plant-row table or a --selftest leg gates both plants, named-files already judges itself, and an exact red set plus the count line makes log-fact fail in both directions. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 4 | verification | tools/check-spec-tokens.test.sh@2a2c3509:2480 | medium | medium | confirmed | Judged from source; I did not run the suite, and a scratch reproduction was blocked by the write guard. The one arm that starts children (tools/check-spec-tokens.test.sh@2a2c3509:2480) asserts rc 2 and the substring `spec tokens · exit 1`, nothing on the other three rows. scratch() writes no .memory-tree.conf and no unpinned-facts.txt, and the comment at 2471-2472 says the hygiene and pinned-facts children refuse with 2. run_spec_checks returns the highest status, so either refusal supplies the 2. Wrong words give the same 2: check-memory-hygiene.sh exits 2 on a malformed --only/--spec, and I observed writing_practice.py exit 2 on a bad arm name. A broken argv for either child therefore passes the arm. No other arm covers the lexicon row, `not run` or an all-green run. AC1 to AC3 were observed only as hand probes in a clone. The effect is contained: a broken child still shows as `exit 2` to the spec writer, and the bar's own legs still grade the tree. The fix is sound: named-file mode does not refuse on an empty documents population, lexicon.py documents exit 0 where it is not adopted, and asserting each row's own status in a clean and a planted run, plus a missing-checker arm, covers every row and the `not run` branch. | sound | - | class:fixture-passes-by-finding-nothing |
| 5 | verification | tools/playbook/positional.py@ffa7efaa:259 | medium | medium | confirmed | The diff introduces resolve_named_files, and the refusal works today: in a scratch repo a missing name, a directory, an ignored file and an outside path each raised TagError. No check holds it. The positional-files plant in gov_tag.py passes only existing, listed files, and so does the named-files plant in writing_practice.py. No SELFTEST_ROWS line names the refusal, and the acceptance ledger shows AC3 observed only by hand. I re-ran the plant with the resolver patched in memory to drop refused names: every wanted line still printed and it exited 0. Medium, because the shipped code is correct and only a later regression would pass unseen. On the fix: its four names catch a resolver that drops refusals, and they catch removal of the `known` check through the ignored file. They cannot go red with `is_file` removed, as the fix requires. With that check cut in memory, all four names still raised TagError through the `known` check. Only a tracked file deleted from the working tree was then accepted, so that guard would stay unwitnessed. | instance | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 6 | verification | tools/playbook/positional.py@ffa7efaa:342 | medium | medium | confirmed | The diff adds the `files` parameter to check_producers and read_producers. The positional-files plant writes no producer line and no positional-producers row, and each of its runs printed `producers · 0 hits, 0 kept rows, 0 unlisted, 0 stale`. I re-ran it with check_producers patched in memory to ignore `files`: it still reported 5 of 5, the second file named in 0, and exited 0. The writing_practice named-files plant covers the pinned-facts arm, not this limb, so no fixture exercises the narrowing. Medium, because the code reads correct today and the gap only hides a later regression. On the fix: it witnesses the dropped `files` argument and both sides of the narrowing. It does not require an untracked named producer file, or a tracked one an ignore rule matches. Losing NAMED_FLAGS in read_producers, which lets a new named role file read as clean, would therefore still pass. | instance | - | class:fixture-passes-by-finding-nothing |
