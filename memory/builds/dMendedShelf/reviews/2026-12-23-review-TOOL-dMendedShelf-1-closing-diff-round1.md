**Serves:** diff-review TOOL-dMendedShelf-1 TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11
**Caused-by:** TOOL-dMendedShelf-1

# Closing diff review, round 1: dMendedShelf, the cumulative diff landing on main

Tier-2 · 2026-12-23 · on `branch/kits-adopter-highs-3f4bb4` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The subject is the eleven units TOOL-dMendedShelf-1 to TOOL-dMendedShelf-11, the build's whole cumulative diff landing on main. Each line ref below is pinned to the blob at the reviewed sha `508e6f37`.

**Reviewed range:** `e0f261ed0881e844cc78e86d48ed93c4bbf94519...508e6f37837fb2093c9b33b06ee866089ada987a`. **ROUND 1.**

## Verdict: BLOCKED

One confirmed finding is a blocker. B1 is a regression in the scratch-guard shell-write arm: a heredoc inside a quoted `$( )` lets a role agent write any path. The merge bar is also red at head. H1 is six FAIL lines in the scratch-guard self-test, left by rows that were not re-grounded after TOOL-dMendedShelf-1. The other four items are missing regression arms or mislabelled arms, and none of them changes shipped behaviour.

## Review shape

Intensity **full** · raw **13** · confirmed **9** · refuted **4** · merged **0** · unverified **0** (0 uncertain) · precision **0.69**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| correctness | yes | 3 | 1 | 2 | 0 | 0 | 0 | 0.33 |
| seams | yes | 3 | 2 | 1 | 0 | 0 | 0 | 0.67 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

The 9 confirmed findings form **6 items**. Ids 3, 6 and 7 describe one defect: the scratch-guard suite was not re-grounded on the rewritten leak-rows view. Ids 12 and 13 describe one defect: three check-wiring arms whose labels still say exit 0.

Adjudicated, by item: **1 BLOCKER · 1 HIGH · 2 MEDIUM · 2 LOW** (6 items).
Adjudicated, by raw confirmed finding: **1 BLOCKER · 2 HIGH · 3 MEDIUM · 3 LOW** (9 findings).

Every id keeps its bracketed binding grade. Id 6 is bound at medium, the skeptic's re-grade of the finder's high.

No refuted finding is a twin of a confirmed one, so no twin flag is raised. Refuted id 2 sits in the same heredoc reader as id 1 but is a different defect: delimiter parsing (`<<\EOF`, `<<E'OF'`), unchanged since the base. Refuted id 5 is the escaped-space comment rule, also unchanged since the base.

Intent: neither `specs` nor `context` was supplied to this run, so the lenses had only the range's commit messages as their statement of intent.

## Run integrity

- Lenses **5/5** returned, **0 DIED**.
- Skeptic batches **5/5** returned, **0 DIED**.
- **0** contradictory verdicts were demoted to unverified.
- **0** orphaned duplicate refutations were demoted to unverified.
- **0** duplicate refutations were counted as merged confirmations.
- **0** spurious verdicts were discarded, and **0** duplicates were found.
- Fixes on confirmed findings: **7** judged sound, **0** judged UNSOUND, **2** judged INSTANCE-ONLY, **0** none proposed, **0** NOT JUDGED. An INSTANCE-ONLY fix cures the cited instance and leaves its class standing. An unjudged fix would be the finder's proposal and nothing more.
- Severity on confirmed findings: **0** UNGRADED by the skeptic (bound at the finder's grade), **1** RE-GRADED by the skeptic.
- Unverified findings: **0** answered UNCERTAIN by a skeptic, **0** with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Checklist: 73 items, acquired by the harness from `--for-diff e0f261ed0881e844cc78e86d48ed93c4bbf94519..508e6f3783`. Each was assigned to exactly one of 5 lenses: security 15, correctness 15, seams 15, verification 14, intent 14.
- By design: none supplied — no caller byDesign and a block of 0.
- Refuted findings shown: 4. Same-address pairs shown: 0.
- Dispositions: unclassed refuse. 73 class slugs handed, and 258 leg names read from `tools/gate-legs.json`.

Every death and demotion count above is zero, so this run is complete.

## Items

### B1 — BLOCKER — a heredoc inside a quoted `$( )` hides every later write from the shell-write arm (id 1)

**Where:** `tools/hooks/scratch-guard.js@53d0eb33:459` (readCommandWalk, lines 459-473; the heredoc arm at line 509; checkShellWrites at lines 2628-2629).

**What is wrong:** readCommandWalk pairs a double-quoted run before it looks for a heredoc opener inside that run. The heredoc arm at line 509 runs only outside a quote. In a command such as `x="$(cat <<EOF\nsay "hi\nEOF\n)"; echo x > protected/f.txt`, the `"` in the heredoc body closes the run. The real closing `"` then opens a phantom quote that runs to the end of the command and blanks it. The base reader blanked heredoc bodies first, wherever they stood, so this is a regression introduced by TOOL-dMendedShelf-1 (commit 6a242d2483).

**Consequence:** scanWriteTargets returns `[]`, and checkShellWrites returns null, which admits the call. A role agent with `writes = none`, such as `gov-reviewer`, can write any path in the repository past the shell-write arm, product and spec paths included. The finder's probe got `deny` from the base hook (`git show e0f261ed08:tools/hooks/scratch-guard.js`) and `null` from the current one. Real bash ran the command, exited 0 and created the file. The plain unquoted heredoc still denies at both shas, so the probe discriminates. The shape is common: `git commit -m "$(cat <<EOF ... "quoted" ... EOF)"`.

**Grade:** blocker, the binding grade.

**Fix (judged SOUND by the skeptic):** When a quoted `"` run holds a `$(` or a backtick, read that substitution with the same walk, recursively, so heredoc openers and bodies inside it are found and blanked as bash parses them. Or fail closed: deny a role agent's call when a `<<` opener appears inside a double-quoted run. Add a `scratch-guard.test.sh` arm with this exact command, and see it red against the current code before the fix.

**Left-shift gate:** Add to `scratch-guard self-test` a row family that nests every construct the walk reads (heredoc, comment, here-string, escape) inside a `"$( )"` and inside backticks, each followed by a redirect to a protected path. Every row must yield the redirect target.

**Disposition:** `new:quote-paired-before-the-construct-inside-it`.

### H1 — HIGH — the scratch-guard self-test still grades the leak-rows view that TOOL-dMendedShelf-1 rewrote, so the merge bar is red (ids 3, 6, 7)

**Where:** `tools/hooks/scratch-guard.test.sh@a50042b6:2998` (the red-twin step rows at 2998-2999, run by the loop at 3030-3036), `tools/hooks/scratch-guard.test.sh@a50042b6:3044` (the AC8 parity cross at 3037-3046, over the idles list at 2930), and `tools/hooks/leak-rows.js@9a2bd639:38`.

**What is wrong:** TOOL-dMendedShelf-1 cut buildLeakView down to `return sg.buildCommandView(text)` and moved comment blanking into readCommandWalk. The suite was not re-grounded on that change, in two places:
- Red-twin rows (ids 3, 6). 'the quoted-text view' searches leak-rows.js for `return sg.buildCommandView(text).replace(`. 'the comment cut' searches for the `.replace(/(^|[\s;&|()<>])#[^\n]*/g, ...)` pass. Neither string is in the file any more (count 0). At n === 0 the loop calls `renderVerdict(false, ..., "the step's text stands 0 times")`, so each row prints FAIL.
- AC8 parity cross (ids 3, 7). The TOOL-aTetheredBrood-13 cross requires `sg.buildCommandView(c)` to be byte-equal to the view at `0a8c6151` for every idle. The new walk blanks a `#` comment by design. For the comment-led idles (`ls # "$(...)"` and `` ls # `...` ``), head gives `ls` followed by blanks, and `0a8c6151` gives `ls # "   ..."`. Two forms across 2 idioms make 4 FAILs. At the range base e0f261ed these views still matched.

**Consequence:** 6 FAIL lines reach check_leak_lines (called at 3112), so `scratch-guard self-test` is red at 508e6f37 and the merge bar is red with it. The two red twins that gated the comment handling can no longer be applied, so the comment blanking leak-rows depends on, which now lives in scratch-guard.js, has no mutation guard. The gate fails red rather than passing falsely.

**Grade:** id 3 high and id 7 high, their binding grades. Id 6 medium, its binding grade as re-graded by the skeptic: a loud red suite certifies nothing false. The item takes high.

**Fix (judged SOUND by the skeptic, for each of ids 3, 6 and 7):**
- Re-ground the step rows on the shipped leak-rows.js. Retarget 'the quoted-text view' to `return sg.buildCommandView(text)`. Drop 'the comment cut', or retarget it to a staged cut of readCommandWalk's `#` rule (`if (ch === '#' && checkWordStart(i))`) in scratch-guard.js, which must make leak-rows miss the `ls # "$(tail -f x)"` rows.
- Re-ground the AC8 cross. Pin its base past 6a242d2483, the unit-1 pass commit that already holds readCommandWalk. Or exclude the comment-led idles from the byte-equality, assert instead that their comment span is blanked, and name the exclusion in a WHAT-THIS-DOES-NOT-CHECK note.
- Lower the 150 verdict-line count at 3112 only if rows are removed.
- The main loop runs the suite and sees every one of those FAIL lines go to ok, and sees each retargeted twin red.

**Left-shift gate:** When a commit changes a file that a suite's staged-break rows or a `git show <sha>:` oracle reads, the commit must also touch those rows. A checker that diffs the files read by `split(from)` step rows and by pinned-sha oracles against the commit's changed paths would catch this before the bar runs.

**Disposition:** id 3 `class:suite-invalidated-by-a-commit-under-it`, id 6 `class:suite-invalidated-by-a-commit-under-it`, id 7 `class:test-oracle-read-from-a-historical-sha`.

### M1 — MEDIUM — the string-aware JS comment strip in the codebase map has no fixture of its own (id 9)

**Where:** `tools/codebase-map/map_lib.py@4ea75194:421` (`_remove_js_comments`, lines 421-455), and its fixtures in `tools/codebase-map/selftest.py@1e224ee0` around lines 910-925 and 964-977.

**What is wrong:** TOOL-dMendedShelf-6 replaced the regex strip (`/\*.*?\*/` plus `split('//')`) with `_remove_js_comments`, which reads strings. No hermetic fixture holds a `/*` or a `//` inside a string. The only arm that goes red on the old strip is `test_js_probe_against_the_lexicon` (line 1779), which reads the live tree. It depends on a `/*` that happens to sit in a prompt string in `tools/workflows/unattended-build.js` and its template, and it skips at any install with no lexicon kit.

**Consequence:** If that prompt string is reworded, or at an adopter whose JS holds no such string, the strip can revert to the regex form with every selftest arm green. The new behaviour then has no check that can fail. The effect is limited to a missing regression check.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** Add a synthetic arm beside the comment fixtures. It holds a JS file with a string carrying `/*` and a later `*/` (for example `const p = "a /* b"\nfunction kept() {}\nconst q = "*/"`) and a string carrying `//` (`const u = "http://x"; function also() {}`). Assert that `scan_js_definitions` and `enumerate_exports` index `kept` and `also`, and that a real `/* function gone() {} */` stays unindexed. See the arm red against the base regex strip.

**Left-shift gate:** `codebase-map kit selftest` should carry a hermetic arm for every lexing helper in map_lib.py. A helper whose only red arm reads the live tree should be flagged.

**Disposition:** `class:rule-stated-with-no-check-that-fails`.

### M2 — MEDIUM — arm 36 of the roles adopter suite types a count that the renderer grows (id 10)

**Where:** `tools/roles/adopt-roles.test.sh@505e2f69:2258`.

**What is wrong:** TOOL-dMendedShelf-9 re-grounded arm 36 by changing the typed count from 7 to 8 (`len(facts) == len(heads) == 8 and "### task:reuse" in heads`). The eighth block does not come from the fixture's sed-written `reads:` line, which names seven. It comes from the shipped renderer (`handoff.py` lines 1439-1447), which appends `task:reuse?` to every role's reads when a unit is named.

**Consequence:** The next block the renderer hands every role turns arm 36 red, whatever that change was. That is how the literal 7 broke for TOOL-dLinkedLibrary-2 S8. The fencing defect the arm guards is already caught without the literal, by `len(facts) == len(heads)` plus the `nothing.md` exclusion. The effect is a false red in one arm.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** Derive the expectation instead of typing it. Assert `len(facts) == len(heads)`. Assert that the seven heads named by the fixture's own `reads:` line are present, computed from the sed-written reads list. Keep the `nothing.md` exclusion. Leave the count of renderer-added `### task:` blocks free, or derive it from the renderer's own list. To check the fix: plant one extra `### task:x` block in the render and see the arm stay green, then unfence the spec and see it red.

**Left-shift gate:** Make `roles adopter self-test` refuse a numeric literal compared to a count of rendered blocks. The count should be derived from the fixture's inputs.

**Disposition:** `class:a-suite-types-a-count-the-tree-grows`.

### L1 — LOW — no arm exercises the PowerShell side of `readHeredocBodies` (id 11)

**Where:** `tools/hooks/scratch-guard.js@53d0eb33:541`, and the SW94 body rows at `tools/hooks/scratch-guard.test.sh@a50042b6:2108`.

**What is wrong:** `readHeredocBodies(cmd, tool)` now returns `readCommandWalk(cmd, tool).bodies`, and readCommandWalk branches on `tool === 'PowerShell'` (line 423). It returns no body for PowerShell, as its doc comment says. The base version ignored the tool. `scanCommandHeads` passes `opts.tool` into it. Every SW94 body row calls `g.readHeredocBodies(cmd)` with no tool, and no PowerShell row there contains `<<`.

**Consequence:** The PowerShell branch can regress, for example by ignoring `tool` again, with every row green. Current behaviour is correct, so this is a coverage gap only.

**Grade:** low, the binding grade.

**Fix (judged SOUND by the skeptic):** Add an SW94 body row that calls `g.readHeredocBodies('cat <<EOF\nx\nEOF', 'PowerShell')` and expects `[]`. Next to it, add a PowerShell `scanCommandHeads` inline row whose `<<` text is read as words, not as a body. See both red against a copy that drops the `tool` argument.

**Left-shift gate:** In `scratch-guard self-test`, each exported reader that takes a `tool` argument should have at least one row per tool value it branches on.

**Disposition:** `class:rule-stated-with-no-check-that-fails`.

### L2 — LOW — three re-grounded check-wiring arms assert exit 1 but are still labelled exit 0 (ids 12, 13)

**Where:** `tools/check-wiring.test.sh@1f2a11b3:902` (assertion at 901), `tools/check-wiring.test.sh@1f2a11b3:939` (assertion at 937) and `tools/check-wiring.test.sh@1f2a11b3:1079` (assertion at 1077). The state comments at 898 and 1071 have the same mismatch.

**What is wrong:** TOOL-dMendedShelf-3 changed these arms to `[ "$rc" = 1 ] && check_unarmed_only "$out"`, which is exit 1 on the single `UNWIRED  packs — unarmed` line (TOOL-dWellOiledMachine-31 S4). Their `ck` labels still end `-> ok, exit 0`: "AC8 recall merged", "AC8 recall hook kept elsewhere and declared owned ... one entry", and "AC14 both merged". At base e0f261ed08 the same arms asserted `rc = 0`, so this diff created the mismatch.

**Consequence:** When one of these arms fails, its printed name says the checker should exit 0, the opposite of what the arm tests. Whoever triages or re-grounds the red is pointed at the wrong behaviour. Test logic is unaffected.

**Grade:** id 12 low and id 13 low, their binding grades.

**Fix (judged INSTANCE-ONLY by the skeptic; this is the skeptic's class-level fix):** Rename every arm this diff re-grounded to `rc = 1` plus `check_unarmed_only` so that its name says exit 1 on the unarmed packs line alone. Find them by grepping for `check_unarmed_only` arms whose `ck` name still says exit 0: today that is lines 902, 939 and 1079. In the same change, fix the state comments at 898 (`# state 4 — merged into settings.json -> ok, exit 0`) and 1071 (`# state 5 — both merged by the merger itself -> ok, exit 0`) to say the same.

The finders' proposals cure the cited instances alone. Id 12's renames only the two arms at 902 and 1079. Id 13's renames the three labels but leaves the state comments standing.

**Left-shift gate:** `check-wiring self-test` could assert that any arm whose `ck` label names an exit code asserts that same `rc`. One awk pass over the suite pairing `[ "$rc" = N ]` with the next `ck` label's `exit N` would red on this class.

**Disposition:** id 12 `class:amendment-leaves-its-other-half-standing`, id 13 `class:amendment-leaves-its-other-half-standing`.

review-shape kind=diff-review round=1 intensity=full at=synth raw=13 confirmed=9 refuted=4 merged=0 unverified=0 blocker=1 high=2 medium=3 low=3 agents=11 out-tokens=95740 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=3 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/hooks/scratch-guard.js@6a253203:459 | blocker | blocker | confirmed | I ran a node probe against the current hook and against the base copy taken with `git show e0f261ed08`, on the command x="$(cat <<EOF\nsay "hi\nEOF\n)"; echo x > protected/f.txt. The current scanWriteTargets returned []. The current view was `x="                "hi\nEOF\n)"` followed by blanks, so the redirect is gone. The base returned [{value:'protected/f.txt',why:'redirect'}] and its view kept `; echo x > protected/f.txt`. The cause is at readCommandWalk lines 459-473: a '"' run is paired before any '<<' inside it is read. The heredoc arm at line 509 is only reached outside a quote, so the '"' in the body closes the run and the real closing '"' opens a phantom quote. checkShellWrites (line 2628-2629) returns null, which admits the call, when targets is empty. The plain unquoted heredoc still yields the target at both shas. The diff introduced the regression, and the shape is common: git commit -m "$(cat <<EOF ... "quoted" ... EOF)". It lets a role agent's write past the guard on a reachable path. | sound | inputs-inside-the-subjects-reach | new:quote-paired-before-the-construct-inside-it |
| 2 | security | tools/hooks/scratch-guard.js@6a253203:403 | high | - | refuted | This defect was already there at the base. The same probe against the `git show e0f261ed08` copy gives identical results for all three shapes. `cat <<\EOF`, `cat <<E'OF'` and `cat <<-\EOF` each return [] from scanWriteTargets at the base and at head, with byte-identical views. HEREDOC_OPENER never matched a backslash-quoted or partly quoted delimiter at either sha, so the diff neither introduced the gap nor made it reachable. The new header comment (lines 209-212) is about where a comment, an escape and a here-string are read, not about how a heredoc delimiter is parsed. The scope rule refutes a defect that stands unchanged at the base. | sound | amendment-leaves-its-other-half-standing | - |
| 3 | correctness | tools/hooks/scratch-guard.test.sh@35d5f9f1:2998 | high | high | confirmed | I checked this one directly. tools/hooks/leak-rows.js@9a2bd639:38 now reads `return sg.buildCommandView(text)`. A node count over the file gives 0 for 'return sg.buildCommandView(text).replace(' and 0 for the `.replace(/(^\|[\s;&\|()<>])#[^\n]*/g` comment cut. With n=0 the loop at tools/hooks/scratch-guard.test.sh@35d5f9f1:3030-3036 calls renderVerdict(false, ..., "the step's text stands 0 times"), so it prints FAIL. On the L1 parity rows (3042-3046), the current buildCommandView of `ls # "$(tail -f x)"` is 'ls' plus blanks. The view at 0a8c6151 is `ls # "            "`. `ls # `tail -f x`` differs the same way. The idles list (line 2930) has both comment forms and there are 2 idioms, so that is 4 FAILs, 6 in total. The suite is the gate-legs leg leg.gov.scratch-guard-self-test, so the merge bar is red. Commit 6a242d2483, inside the range, introduced the break. The two red twins that gated the comment handling also no longer apply. The gate fails red rather than passing falsely, which is why I grade it high. | sound | - | class:suite-invalidated-by-a-commit-under-it |
| 4 | correctness | tools/check-wiring.sh@833b40e8:1558 | medium | - | refuted | Pre-existing. The diff's only change to tools/check-wiring.sh outside the version bump is the check_fragments hunk at 1462-1484. The recall arm (1556-1567), the card arm (1619-1628) and the routed arm's resolve_fragment_hook call (around 2185) are not in the diff. They read the same at base e0f261ed: resolve_fragment_hook runs first, then the blank-key test. So a matcher-less or unread fragment already got 'declares no hook_path' from those arms at the base. The diff fixed one arm and did not introduce or newly reach this defect in the others. | sound | - | - |
| 5 | correctness | tools/hooks/scratch-guard.js@6a253203:429 | medium | - | refuted | Pre-existing, as the finder itself says: the base e0f261ed scanWriteTargets also returns [] for `echo a\ #x; echo hi > /c/evil`. At tools/hooks/scratch-guard.js@6a253203:429, checkWordStart tests only cmd[k-1], and the `#` rule at :517 uses it, so the gap is real. But the diff did not introduce this behaviour or make it reachable. The same command was already misread at the base. | sound | - | - |
| 6 | seams | tools/hooks/scratch-guard.test.sh@35d5f9f1:2998 | high | medium | confirmed | The diff changed tools/hooks/leak-rows.js@9a2bd639:38 from `return sg.buildCommandView(text).replace(/(^\|[\s;&\|()<>])#[^\n]*/g, ...)` to `return sg.buildCommandView(text)`. It did not touch the two step rows in scratch-guard.test.sh. The row 'the quoted-text view' still searches for `return sg.buildCommandView(text).replace(`, and 'the comment cut' still searches for the `.replace(/(^\|[\s;&\|()<>])#...` pass. src is leak-rows.js (tools/hooks/scratch-guard.test.sh@35d5f9f1:2892), so both searches find nothing and n === 0. The loop at :3030-3036 then sets wrong = [] and calls renderVerdict(false, ...), so each row prints a FAIL line. check_leak_lines (:2877, called at :3112) adds every FAIL line to fail, so the suite goes red and those two mutation probes no longer test anything. I graded it medium, not high: a red suite is loud and certifies nothing false. The effect is a blocked leg plus a lost mutation guard on the comment blanking. | sound | - | class:suite-invalidated-by-a-commit-under-it |
| 7 | seams | tools/hooks/scratch-guard.test.sh@35d5f9f1:3044 | high | high | confirmed | The AC8 cross at tools/hooks/scratch-guard.test.sh@35d5f9f1:3037-3046 is unchanged in this diff. It still loads `git show 0a8c6151:./scratch-guard.js` and requires the views to be byte-equal for every runs and idles command. The idles at :2930 include `ls # "$(i)"` and `ls # `i``. I loaded the blobs read-only in node. For all 4 comment-led idles (2 idioms x 2 forms), the head (508e6f37) buildCommandView differs from 0a8c6151's: head gives "ls      ..." and 0a8c6151 gives "ls # \"   ...\"". At the range base e0f261ed the same views were still equal to 0a8c6151. So this diff (the readCommandWalk comment blanking of TOOL-dMendedShelf-1) made the premise false and leaves 4 FAIL rows in this leg. The single-quote idles still match. No dMendedShelf record mentions re-grounding it. The finder's high grade fits: the merge bar goes red for a reason the next change did not cause. | sound | - | class:test-oracle-read-from-a-historical-sha |
| 8 | seams | tools/hooks/scratch-guard.js@6a253203:1026 | medium | - | refuted | This is pre-existing. At base e0f261ed, scanWriteTargets also built its view as buildCommandView(cmd) and ignored the tool, and checkCommand and the grant scan in main called it with no tool, exactly as now. I probed both blobs with the finder's command. At base, scanWriteTargets(c), scanWriteTargets(c,'','PowerShell') and checkCommand(c).bad are all []. At head they are [], ["~/x.txt"] and []. So the checkCommand/grant-scan miss is unchanged from base, and this diff neither introduced it nor made it reachable. The diff only fixed the tool-aware shell-write arm. The new comment at :208-212 sits in checkShellWrites' doc, and the README line at :877-880 sits in the shell-write scan's section. Both describe that arm, not the scratch-root guard. | sound | - | - |
| 9 | verification | tools/codebase-map/map_lib.py@4ea75194:421 | medium | medium | confirmed | The diff replaces the regex strip with _remove_js_comments at tools/codebase-map/map_lib.py@4ea75194:421-455. The only selftest.py change in this diff is the README-remedy arm. The enumerate_exports fixture at :910-925 and the scan_js_definitions fixture at :964-977 hold only real `//` and `/* */` comments plus a backtick prose string, with no `/*` or `//` inside a string. A grep finds no fixture with `http://`, `"/*` or `'/*`, and no direct test of _remove_js_comments. So reverting to the regex strip leaves these hermetic arms green. Only the live-tree test_js_probe_against_the_lexicon (:1779) could notice, and it depends on whatever strings the tree happens to hold. The effect is contained to a missing regression check, so medium. | sound | - | class:rule-stated-with-no-check-that-fails |
| 10 | verification | tools/roles/adopt-roles.test.sh@505e2f69:2258 | medium | medium | confirmed | At tools/roles/adopt-roles.test.sh@505e2f69:2258 the diff changes the typed 7 to `len(facts) == len(heads) == 8 and "### task:reuse" in heads`. The 8th head does not come from the fixture's sed-written `reads:` line, which names seven. It comes from tools/roles/handoff.py@f1dfa650:1439-1447, which appends `task:reuse?` to every role's reads when a unit is named. So any future block the renderer adds for every role turns the arm red, which is exactly how this literal broke before. The fencing guard does not need the literal: `len(facts) == len(heads)` plus the `nothing.md` exclusion already catch it. The effect is contained to a false red in one arm. | sound | a-suite-types-a-count-the-tree-grows | class:a-suite-types-a-count-the-tree-grows |
| 11 | verification | tools/hooks/scratch-guard.js@6a253203:541 | low | low | confirmed | In scratch-guard.js, `readHeredocBodies(cmd, tool)` now returns `readCommandWalk(cmd, tool).bodies`, and `readCommandWalk` branches on `tool === 'PowerShell'` (line 423). The base version took no tool argument. `scanCommandHeads` passes `opts.tool`. The SW94 body rows in scratch-guard.test.sh (around line 2108) call `g.readHeredocBodies(cmd)` with no tool, and grep finds no PowerShell row there containing `<<`. A regression on the PowerShell side would therefore stay green. This is a coverage gap only: current behaviour is correct. | sound | - | class:rule-stated-with-no-check-that-fails |
| 12 | verification | tools/check-wiring.test.sh@1f2a11b3:902 | low | low | confirmed | At tools/check-wiring.test.sh@1f2a11b3:902 and :1079 the arms now assert `[ "$rc" = 1 ] && check_unarmed_only`, but their `ck` names still say `exit 0`. Only the label is wrong; behaviour is unaffected. A third arm in this diff has the same mismatch: line 939, `AC8 recall hook kept elsewhere and declared owned -> ok, exit 0, one entry`, which also asserts rc = 1. The proposed fix renames only the two cited arms. | instance | - | class:amendment-leaves-its-other-half-standing |
| 13 | intent | tools/check-wiring.test.sh@1f2a11b3:901 | low | low | confirmed | At 508e6f3783, tools/check-wiring.test.sh lines 901, 937 and 1077 assert `[ "$rc" = 1 ] && check_unarmed_only "$out"`. Their ck labels at 902, 939 and 1079 still say `-> ok, exit 0`. At base e0f261ed08 the same arms asserted `[ "$rc" = 0 ]` (for example lines 876 and 1048) with those same labels, so this diff created the mismatch. The effect is limited to the name printed when an arm fails. The test logic is right, so this is low. | instance | - | class:amendment-leaves-its-other-half-standing |
