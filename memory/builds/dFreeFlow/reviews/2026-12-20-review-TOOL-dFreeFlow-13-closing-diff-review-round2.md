**Serves:** diff-review TOOL-dFreeFlow-13 TOOL-dFreeFlow-14 TOOL-dFreeFlow-15
**Caused-by:** TOOL-dFreeFlow-13

# dFreeFlow — Tier-2 closing diff review, round 2

*2026-12-20. This review covers the cumulative diff landing on main after round 1: units TOOL-dFreeFlow-13, -14 and -15, which the range specs and builds. The range also folds records into the specs of units 1 to 4, which round 1 reviewed. Five finder lenses ran first. Skeptic batches then tried to refute each finding, and this synthesis came last. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent came from 4 spec documents supplied as `specs`, read beside the range's commit messages. The checklist had 107 items, acquired by the harness from `--for-diff 07570e3370d6ed751ab1717e8f9ebe1159871d6d..66e5ea3ba0e3e34bf0c4aca1f8123ed25322d0f0`. Each item went to exactly one lens: security 22, correctness 22, seams 21, verification 21, intent 21. By design: 1 invariant from the checklist's by-design block. Lens notes were supplied for intent, verification and seams.*

**Range reviewed: `07570e3370d6ed751ab1717e8f9ebe1159871d6d...66e5ea3ba0e3e34bf0c4aca1f8123ed25322d0f0`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

Nothing blocks this range. One high item should be fixed first, because it breaks adopters: installing or updating the roles kit can turn their bar red. Eight medium items follow, four of them missing test arms. Three low items can wait.

The tally by item is 12 items: 0 blocker, 1 high, 8 medium, 3 low. The tally by raw confirmed finding is 13 findings: 0 blocker, 2 high, 8 medium, 3 low. The two counts differ because H1 merges ids 2 and 10. Every finding keeps its binding grade.

The reviewed head is already an ancestor of `origin/main`, so each fix is a follow-up change and not a hold on the landing.

Review shape: intensity full, raw 13, confirmed 13, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |

**Run integrity.**
- Lenses: 5/5 returned, 0 died.
- Skeptic batches: 5/5 returned, 0 died.
- Verdict handling: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 10 judged sound, 0 judged UNSOUND, 3 judged INSTANCE-ONLY (ids 6, 7, 13), 0 none proposed, 0 not judged.
- Severity: 0 ungraded by the skeptic, 0 re-graded by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Every counter that would mark this run incomplete is zero, so the finding set is complete.
- Refuted findings shown: 0. Same-address pairs shown: 0. There are no twins to flag.

## HIGH

### H1. Installing or updating the roles kit turns an over-budget role from a warning into a red in an adopter's repository (ids 2, 10)

- **Where:** `tools/roles/check_roles.py@caddc14d:1025`, R5's warn branch, and `tools/roles/check_roles.py@caddc14d:298`, the fallback in `measure_source_bytes`.
- **What is wrong:** TOOL-dFreeFlow-14 S5 added a growth rule. Under `budgets.enforce = warn`, an over-budget role becomes an R5 defect if its source grew since the compare base. The rule was written for a diff that grows a role. It also fires when the kit itself changes:
  1. **Install.** `measure_source_bytes` returns zero bytes for any failed `git show`. On an adopter's install branch the compare base holds no roles kit, so every over-budget role reads as "grew from 0".
  2. **Update.** A newer kit version with a longer role body reads as growth the adopter made.
  3. **Any other git failure.** A bad revision also reads as zero bytes, not as "not graded".
- **Why adopters are over budget:** The `roles catalogue` leg ships to adopters, and `budgets.enforce` defaults to `warn`. The measured block includes the adopter's own charter excerpt and overlay role units. The budgets are gov's exact measures with no headroom (gov-builder 8962, gov-spec-writer 9306). An adopter whose excerpt is slightly longer than gov's is therefore over.
- **Consequence:** A case that printed `BUDGET WARN` and exited 0 now exits 1 on the install or update branch. The printed remedy, "trim it or raise its budget", asks for an edit to a vendored kit file, which the next update overwrites. It also contradicts spec 14's migration line, which says no landed role is retroactively red.
- **Why high and not blocker:** It needs an adopter who is already over a budget, the red is loud, and it stops once the change is on the default branch.
- **Evidence:** A probe of `measure_source_bytes` on `gov-builder.agent.md` gave 0 at the root commit, 4933 in the tree and 0 for a revision that does not exist. The checker itself was not run.
- **Fix (both findings' fixes judged SOUND by the skeptic):**
  - Grade growth only where the repository owns the role source: gov itself, or a source that differs from the bytes the install receipt records. Otherwise keep the `BUDGET WARN` line and add `growth not graded: kit-owned source`.
  - Separate "absent at the base" from every other `git show` failure, for example with `git cat-file -e <base>:<path>`. Report each as growth not graded, with its reason on the warn line.
  - The two fixes differ on one case, a new role file in a repository that already held the kit at the base. Id 2's narrower rule, ungraded only where the base holds no roles kit, keeps a new over-budget role in gov graded.
  - Add two rows to arm 55. In the first, a bare origin's `main` lacks the roles kit and a branch installs it with a charter excerpt long enough to put one role over budget. Expect `BUDGET WARN` and exit 0. By the reading above it exits 1 today. In the second, a kit update lengthens a role over an adopter-sized charter, with the same expectation.
- **Left-shift gate:** The two rows belong in the `roles adopter self-test` leg. Every checker leg that ships to adopters and compares with a base needs an install-branch fixture, because gov's own tree never shows this state.

## MEDIUM

### M1. A policy key cited in an adopter's own role rule is reported as a defect in gov's vendored files (id 3)

- **Where:** `tools/roles/check_roles.py@caddc14d:1080`, R17's citation scan.
- **What is wrong:** R17 reads citations from `lib.render_role(...)`. That output includes the repository's own overlay units for the role, between the `gov:repo` marks. So an overlay rule such as "follow `build.worktree`" counts as a citation. `HANDED_POLICY_KEYS` holds only `build.divergence`, so any other catalogue key cited there is a defect.
- **Consequence:** The shipped `roles catalogue` leg reds. The message names `agents/<slot>.agent.md`, which does not hold the text. The remedies it offers are edits to vendored files: the tuple in `roles_lib.py` and the workflow harness. The catalogue has 279 keys, so this is easy to hit. The effect is contained: no unit in this repository cites such a key, the red is loud, and removing the backticks clears it.
- **Fix (judged SOUND by the skeptic):**
  - Track whether each citation comes from the role's base body and fields or from an overlay unit.
  - For an overlay citation, print a note naming the overlay unit's tag, not a defect against the kit file. This cures both the render half and the harness half, and gov's own citations stay graded.
  - Alternatively, hand the key on the render route by deriving the handed set from the cited text.
  - Probe: commit an overlay level-5 unit selecting `role.gov-builder` that holds a backticked catalogue key other than `build.divergence`, then read the R17 line.
- **Left-shift gate:** Add that overlay case to arm 54 in the `roles adopter self-test` leg, and assert that the line names the unit's tag and never `gov-builder.agent.md`.

### M2. R17 misses a policy key cited after a code span that wraps across lines (id 11)

- **Where:** `tools/roles/check_roles.py@caddc14d:1080`. This is the same line as M1 but a different defect.
- **What is wrong:** R17 finds citations by pairing backticks within a line. When a code span wraps from the line above, its closing backtick is read as an opener, and every later span on that line is paired wrongly. The render half, `render_policy_blocks` in `handoff.py`, uses a plain test for the backticked key. The two sides therefore disagree on what a citation is.
- **Consequence:** An unhanded key in that position passes R17. That is the defect from round 1's H1, which the rule was added to catch. A handed key in that position gives a false "no citation names" defect. Role bodies do wrap spans (`gov-orienter.agent.md` has one), but both tests find the same single citation in every shipped role today, so the gap is latent.
- **Evidence:** Over a two-line text with a wrapped `key:` / `value` span followed by `build.divergence`, the regex found only `' lines, and follow '`. The render's test found the key.
- **Fix (judged SOUND by the skeptic):**
  - Derive the citations with the render's own test: for each catalogue key, check whether its backticked spelling is in the role text.
  - Alternatively, pair code spans across newlines over the whole paragraph.
  - Add an arm 54 case whose fixture role cites a catalogue key after a wrapped code span, and expect one R17 defect.
- **Left-shift gate:** Put the citation test in one `roles_lib` function that both the checker and the render call. The arm 54 case in the `roles adopter self-test` leg then guards both.

### M3. One unusual character in a cited Markdown line crashes the positional check with a traceback (id 5)

- **Where:** `tools/playbook/gov_tag.py@95740150:418`, `read_positional`.
- **What is wrong:** The function now calls `int(line)` on every record of `out.splitlines()`. `str.splitlines()` also breaks on U+2028, U+2029, U+0085, form feed, vertical tab and `\x1c` to `\x1e`. A matching line that holds one of these leaves a fragment with no line number, and `int('')` raises `ValueError`. Before this diff the line number was discarded, so the fragment did no harm.
- **Consequence:** `gov_tag.py check`, `gov_tag.py --list-positional` and `positional.py` check, list, seed and shrink all call this reader. Their callers catch `TagError` and not `ValueError`, so the leg dies with a traceback that names neither file nor line. The defect is latent. The skeptic found two tracked aSightedSkeptic records holding such a character, which corrects the finder's "none", but neither line cites a section.
- **Evidence:** Reproduced with a real `git grep` in a scratch repository. The base version returned the row and the reviewed version raised `ValueError`.
- **Fix (judged SOUND by the skeptic):**
  - Read the hits through `positional.read_git_grep(root, <pattern>, memory_root, ('*.md',), numbered=True)`. It is NUL-separated, splits on `\n` only and skips malformed records. Its line numbers agree with `derive_handed_lines`.
  - At minimum, add `-z` to the command, split on `\n`, split each record on NUL, and skip records without three parts.
  - Add a fixture line to the positional selftest with U+2028 beside a section citation. It should be red against the current code.
- **Left-shift gate:** That fixture goes in the `tags positional selftest` leg. A bug-class entry should tell reviewers never to parse line-based tool output with `str.splitlines()`.

### M4. The test that a budget edit is never read as growth cannot fail (id 6)

- **Where:** `tools/roles/adopt-roles.test.sh@4fe02356:3426`, arm 55's second row.
- **What is wrong:** The row lowers `budget: 9306` to `budget: 100`. That makes the file one byte shorter (4640 to 4639), so "did it grow" is false whether or not the checker strips the budget line. No other arm drives the growth rule, so nothing can red if the strip is lost. The removal of carriage returns is equally untested.
- **Consequence:** The shipped code is correct today. If the strip were lost, raising a budget by a digit, for example 8660 to 10000, could red a role whose source did not change, which the README says never happens.
- **Fix (the skeptic's class-level fix; the finder's proposal was judged INSTANCE-ONLY):**
  - In the second row, write `budget: 0000000100` in place of `budget: 100`, and assert `BUDGET WARN` and exit 0. `read_role_budget` accepts leading zeros and reads 100.
  - Add a third row that keeps that budget line and rewrites the working copy with CRLF endings over the LF base. Assert `BUDGET WARN`, no `grew from` line and exit 0.
  - Observe the second row red with `BUDGET_LINE_RE.sub` removed from `measure_source_bytes`, and the third red with its `.replace("\r", "")` removed.
  - The finder's proposal, lengthening the edited budget line alone, cures only the cited row and leaves the carriage-return removal untested.
- **Left-shift gate:** Both rows run in the `roles adopter self-test` leg. An arm that asserts "this change is ignored" must make a change the rule would otherwise catch.

### M5. Nothing tests the "growth not graded" line (id 7)

- **Where:** `tools/roles/check_roles.py@caddc14d:1034`, and the `except (OSError, ValueError)` handler above it that clears `base`.
- **What is wrong:** Where the compare base does not resolve, or the role source lies outside the repository, the warn line gains `; growth not graded: <why>`. No test asserts that text. Arm 55 always has a fetched origin, and its own comment says it does not check an unresolved base.
- **Consequence:** If the suffix or the `base, why = None, str(e)` assignment is lost, a skipped growth check prints a plain `BUDGET WARN`. That reads as "graded, did not grow", with every arm green. The code is correct today, so only the guard is missing.
- **Fix (the skeptic's class-level fix; the finder's proposal was judged INSTANCE-ONLY).** Add two rows at the end of arm 55, after the lowered-budget row, so that row still runs with a resolved base:
  - **Source outside the root.** With origin still fetched, run the fixture's `check_roles.py` with `--root` set to a second repository that has its own fetched origin and `budgets.enforce = "warn"`. Assert the gov-spec-writer `BUDGET WARN` line carries `; growth not graded: ` and `lies outside the repository at`. Observe it red with the `base, why = None, str(e)` assignment removed.
  - **No remote.** Re-grow the role source and run `git remote remove origin`. Assert exit 0 and that the line carries `; growth not graded: no remote to compare against`. Observe it red with the suffix expression removed.
  - Raise `FLOOR_ASSERTIONS` by 2.
  - The finder's proposal, the no-remote row alone, leaves the `except` path with no arm. Placed right after the grown-role case, it would also stop the lowered-budget row from testing anything.
- **Left-shift gate:** Both rows run in the `roles adopter self-test` leg. Each "not graded" reason a checker can print needs one arm that asserts its text.

### M6. Two of R17's outcomes have no test (id 9)

- **Where:** `tools/roles/check_roles.py@caddc14d:1108`, and the unarmed note at `tools/roles/check_roles.py@caddc14d:1069`.
- **What is wrong:** Arm 54 never reaches two branches: a `HANDED_POLICY_KEYS` member that names no catalogue key, and the `R17 unarmed` note printed when no policy catalogue reads. Spec 13's AC7 requires two defects, one of them for `no.such-key`. The arm plants only `roles.no-spawn`, a real catalogue key, so it covers half of the criterion its spec says it covers.
- **Consequence:** A misspelled or retired tuple member could go unreported. If the catalogue read failed, the note that tells a skipped R17 from a pass could vanish, all with every arm green. The code is correct today.
- **Fix (judged SOUND by the skeptic):**
  - In arm 54's `uncited` case, add `no.such-key` beside `roles.no-spawn`. Expect two R17 lines and assert the "names no key of the policy catalogue" text. Relax the loop's `len(got) == 1` check for this case.
  - Add a case that moves the fixture's policy `catalogue.toml` aside. Assert no R17 defect, one `roles: note: R17 unarmed` line and `R17 unarmed` in the summary.
  - Observe each red with its branch removed.
- **Left-shift gate:** Both cases run in the `roles adopter self-test` leg. When a spec's `New arm:` line claims a criterion, check that the arm asserts each outcome the criterion lists.

### M7. Nothing tests the refusal for a handoff with no roles kit installed (id 8)

- **Where:** `tools/playbook/tag_index.py@9d60613a:819`, the `except LookupError` branch of `load_roles_lib`.
- **What is wrong:** The README documents "a handoff with no roles kit installed is a refusal naming roles_lib.py". The ten `positional-handed` selftest rows all run with the kit present. The only observation was a one-off probe in the unit's ledger (AC6).
- **Consequence:** Both the positional check and the edge reader, `edge_grammar.read_handoff_edges`, go through this loader. If the handler is dropped, they die on a bare `LookupError`. If a caller swallows the refusal, every handoff reads as having no handed copies. The selftest stays green either way. The behaviour is correct today.
- **Fix (judged SOUND by the skeptic):**
  - Add a selftest arm, for example `positional-handed-no-roles`. Run the handoff fixture with `policy_value.resolve_kit_dir` raising `LookupError` and the `load_roles_lib` cache cleared. Assert exit 2 and a line naming `roles_lib.py`.
  - Add a twin with no handoff marker that still exits normally, which proves the kit is loaded only when needed.
  - Observe the first red with the `except LookupError` handler removed.
- **Left-shift gate:** Both rows run in the `tags positional selftest` leg. The open ask TOOL-dFreeFlow-18 already asks for the arms gate to cover the deviation join's `except` handlers, and this handler is the same kind.

### M8. Three units closed while tests they still owed had never been seen red (id 12)

- **Where:** `memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-14-1-acceptance-ledger.md@dc9d5e78:10`. The ledgers of units 13 and 15 say the same.
- **What is wrong:** The ledgers of units 13, 14 and 15 each defer observations to the close. All three units are CLOSED, and no record shows any of these made and no ask carries them:
  - The RED-first run of arms 53 and 54, of every `New arm:` in spec 14 (arm 55 among them), and of the `positional-handed` selftest rows.
  - The two commands AC4 needs, `adopt-roles.sh --check` and `adopt-unattended.sh --check`.
  - Three suite floors that were raised "counted by reading; no suite ran": 4381 to 4386, 1150 to 1152 and 1136 to 1141.
- **Consequence:** The charter counts a gate never seen red as no gate. A wrong count or an unreachable arm would show only when somebody runs the suite.
- **What narrows it:** The builders saw each break red in scratch slices. One recorded roles-suite run failed 4 of 277 arms, all in arms 8 and 31, so arms 53 to 55 were seen green there. The override commit says the landing bar was red on only two other legs, which implies the two `--check` legs passed, though no record says so for AC4.
- **Fix (judged SOUND by the skeptic):**
  - Run each named staged break and the two `--check` commands. Record what each printed in a log record serving units 13, 14 and 15.
  - If the owner declines the slow suites, file one ask that names each unobserved arm and the three uncounted floors, so the debt is tracked.
- **Left-shift gate:** Have the close refuse a unit whose ledger says "owed at the close" until a later record or an ask names each owed item.

## LOW

### L1. A role can grow without R5 noticing by putting the text on a body line that opens `budget:` (id 1)

- **Where:** `tools/roles/check_roles.py@caddc14d:282`, `BUDGET_LINE_RE`.
- **What is wrong:** The pattern is applied to the whole source, so it drops every line that opens `budget:`, not only the one front-matter key.
- **Consequence:** Under `budgets.enforce = warn`, an over-budget role could gain any amount of text on such a line and still print only `BUDGET WARN`. The help page and README promise that only the role's budget key is left out. No role has such a line, so this is low.
- **Evidence:** A small role text and the same text plus a 4000-character body line both measured 13 bytes (PINNED, 2026-12-20).
- **Fix (judged SOUND by the skeptic):**
  - Drop only the front-matter key. Cut the text at the closing `---` of the front matter and substitute once in the first half, or anchor the pattern to the header.
  - Add an arm 55 row whose growth is one long body line opening `budget:`. Expect the R5 `grew from` defect and exit 1, and observe it red against the present pattern.
- **Left-shift gate:** That row runs in the `roles adopter self-test` leg. A bug-class entry should cover front-matter keys matched over a whole file.

### L2. After an update, the positional check says a still-present reference is "gone from the tree" (id 4)

- **Where:** `tools/playbook/positional.py@5c100b06:632`.
- **What is wrong:** Copied citations in a rendered handoff no longer count as rows. Any such row already in an adopter's list becomes a `stale` red with the text "the reference is gone from the tree". The line is still there, and the same run prints it as `handed`.
- **Consequence:** An adopter who listed these rows, as gov did with 12 of its own, meets one red per row after updating the kit, and the message sends them looking for a deletion that never happened. The red names the working remedy, `positional.py shrink`, so this is a contained one-off. Spec 15 accepted that the rows go stale. It did not cover the false message or other repositories' lists.
- **Fix (judged SOUND by the skeptic):**
  - Where a listed row matches a path and reference in `handed`, print a distinct line such as "now a handed copy of <record>; positional.py shrink drops the row". Make it a note and not a red, or ship an upgrade step that runs the shrink.
  - Extend the `positional-handed` plant with a list that already holds the handoff's copied row.
- **Left-shift gate:** That plant runs in the `tags positional selftest` leg. When a check's population narrows, its selftest needs a list written under the older version.

### L3. A widen record gives the wrong reason for its largest row, and the counter behind it counts text that never runs (id 13)

- **Where:** `memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-14-widen-8.md@efdcb789:7`.
- **What is wrong:** The record says the new suite arms "fork per their existing helpers' idiom, adding sites", and it raises `check-unattended.test.sh pure-fn-subst` from 1 to 20. The new arms add none of the 19. One new arm sources `unattended.sh` (`tools/unattended/check-unattended.test.sh@3d209535:4897`), which teaches the scanner that library's function names. It then counts `$(declared_list ...)`, `$(declared_scalar ...)` and `$(fact ...)` inside old single-quoted sed patterns, which never fork.
- **Consequence:** The rationale is wrong, and the registry pins a count of things that are not forks. The record hands the follow-up bar-and-suites build the job of converting them, and there is nothing to convert. No product behaviour or gate verdict is wrong.
- **Evidence:** The skeptic re-ran the scanner. It gives 1 site at the round's base, 20 at the reviewed head and 19 at `5470e28d52`. With `unattended.sh` left out of the library set, both later counts fall to 1.
- **Fix (the skeptic's class-level fix; the finder's proposal was judged INSTANCE-ONLY):**
  - Correct the widen record's reason for this row.
  - Make `scan_spawn_file` in `tools/gate-lint/sh_hygiene.py` ignore a `$(` inside single quotes. Use quote tracking like `build_blanked`'s, so a `$(` inside double quotes still counts even when an apostrophe precedes it. Add selftest cases for both.
  - Re-measure the whole spawn-idiom registry and shrink every row whose count falls, this one to 1.
  - Do not re-spell the arm's source line to avoid the scanner. The finder offered that as an equal alternative, and it hides only this one library.
- **Left-shift gate:** The two quoting cases go in the `shell-hygiene selftest` leg.

review-shape kind=diff-review round=2 intensity=full at=synth raw=13 confirmed=13 refuted=0 merged=0 unverified=0 blocker=0 high=2 medium=8 low=3 agents=11 out-tokens=105729 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=- count=2 state=-
## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/roles/check_roles.py@caddc14d:282 | low | low | confirmed | BUDGET_LINE_RE is `^budget:[^\n]*(?:\n\|$)` with re.M, and measure_source_bytes calls `.sub("", ...)` over the whole source with no count and no front-matter cut. I ran the regex on a small role text, then on the same text plus a body line `budget: ` and 4000 characters: 13 and 13 bytes (PINNED, 2026-12-20). Such growth is invisible to R5's new rule, so only BUDGET WARN prints, while help/size-caps.md says only the role's `budget:` line is left out. It needs a body line opening `budget:`, which no role has, hence low. The fix is sound: cutting at the closing front-matter fence, or substituting once inside the header, leaves every body byte counted on both sides, and this regex is the only site of the pattern. | sound | - | new:front-matter-key-matched-over-the-whole-file |
| 2 | correctness | tools/roles/check_roles.py@caddc14d:1025 | high | high | confirmed | Established by reading the source; the checker was not run. Under warn, R5 takes resolve_compare_base(root), which on a branch is the merge-base with the adopter's own default branch. measure_source_bytes returns b"" for any non-zero `git show`, so a role absent at that base reads `was` = 0 and every over-budget role becomes a defect instead of a BUDGET WARN. The size measured is render_static_block, which includes the adopter's charter carried sections (Facts and Protocols text) and its overlay role units, while the shipped budgets are gov's: gov-spec-writer is pinned at its exact 9306 bytes. An adopter with a slightly longer Facts section is therefore over budget. kit.toml ships the `roles catalogue` leg to adopters with subject repo, and the catalogue default for budgets.enforce is warn. At the base this case only warned. Spec 14 says an absent source reads zero bytes, but its reasoning covers only a role diff and never a kit install or update. The remedy printed is an edit to a vendored engine file. High, not blocker: it needs an adopter already over a budget, and it stops once the install lands on the default branch. The fix is sound: install receipts exist (.governance/install.json and install.sums), it covers both install and update, it keeps gov's own grading, and it separates an absent path from a failed git read. | sound | adopter-migration-sweep | class:adopter-migration-sweep |
| 3 | correctness | tools/roles/check_roles.py@caddc14d:1080 | medium | medium | confirmed | R17 scans the output of lib.render_role, which appends the overlay's level-5 units between the gov:repo marks. Any backticked catalogue key in an adopter's unit is therefore a citation; `build.worktree` is a catalogue key, one of 279. HANDED_POLICY_KEYS holds only build.divergence, so add_defect fires against roles[slot]["path"], the kit's role file, which does not hold the text. The harness half likewise blames the vendored JS. The message names only the tuple in roles_lib.py, also vendored. Spec 13 knowingly defines the cited text as render_role's output, and its non-goal excludes only overlay keys outside gov's catalogue. It never considers that an adopter cannot edit the tuple or the harness, so this is not covered by the listed by-design entry. The effect is contained: no unit here cites a key, the red is loud, and unbackticking the key clears it. The fix is sound through its note option: separating base-body citations from overlay ones, and reporting the latter against the overlay unit's tag, cures both the render half and the harness half and leaves gov's own citations graded. | sound | adopter-migration-sweep | class:adopter-migration-sweep |
| 4 | correctness | tools/playbook/positional.py@5c100b06:632 | low | low | confirmed | At 66e5ea3b, read_file_line_rows and read_positional drop handed copies from the tree set. check_positional then reds every `listed - tree` row with the fixed text 'the reference is gone from the tree', and never compares those rows with `handed`, which it already holds. For a listed row whose only occurrence is a handed copy, that text is untrue, because the line is still there and prints as `handed`. This diff removed exactly 12 such aKeptRoute rows from positional-refs.txt. Spec 15 (§4 'The list's stale rows' and the risks line) accepts that such rows go stale and has gov run shrink in its own commit. It does not cover the false message or a tree other than gov's that holds such rows. The red names the working remedy (`positional.py shrink drops the row`), so the effect is a one-off and contained. The fix reads the `handed` list already in scope and covers both reference kinds, since both readers fill it. Shrink still drops the rows. | sound | adopter-migration-sweep | class:adopter-migration-sweep |
| 5 | seams | tools/playbook/gov_tag.py@b6f6e753:418 | medium | medium | confirmed | Reproduced end to end with a real git grep. I put a tracked help/x.md holding `per the build method's spec-audit section<U+2028>see also` in a scratch repository. The base read_positional returned ['help/x.md\tthe build method's spec-audit section'], and the 66e5ea3b version raised ValueError("invalid literal for int() with base 10: ''"). The new `int(line)` over `out.splitlines()` is the cause. The mains of gov_tag.py and positional.py catch TagError and not ValueError, so it surfaces as a traceback naming no file. The defect is latent today. The finder's claim that no tracked .md holds such a character is wrong: two aSightedSkeptic records do, but neither of those lines cites a section, so nothing crashes now. The proposed read_git_grep reader uses -z, splits on \n only and skips records without three parts. It is the sibling reader already used for file:line rows, and its line numbers agree with derive_handed_lines, which also splits on \n. This is the only reader in the diff that parses a grep record through splitlines. | sound | - | new:splitlines-cuts-a-record-at-a-unicode-break |
| 6 | verification | tools/roles/adopt-roles.test.sh@4fe02356:3426 | medium | medium | confirmed | Measured on the gov-spec-writer source at 66e5ea3b with CR removed: 4640 bytes, and 4639 after the arm's `budget: 100` edit. `now > was` is therefore false with or without BUDGET_LINE_RE.sub, and the second arm 55 row passes either way. A grep of tools/ finds measure_source_bytes and BUDGET_LINE_RE only in check_roles.py, and arm 55 is the only arm driving the growth rule, so nothing can red on losing the strip. The shipped code is correct, so this is a contained coverage gap. The first proposed edit works: `budget: 0000000100` passes read_role_budget's `[0-9]+` and reads as 100, and the source then grows without the strip and does not grow with it. It leaves the carriage-return removal, which the claim also names, with no case that can red. | instance | - | class:fixture-passes-by-finding-nothing |
| 7 | verification | tools/roles/check_roles.py@caddc14d:1034 | medium | medium | confirmed | At 66e5ea3b, tools/roles/check_roles.py@caddc14d:1034 appends `; growth not graded: <why>`, and the `except (OSError, ValueError)` path clears `base` to None. This diff added both. Grepping tools/ for 'growth not graded' finds only check_roles.py and the README. Arm 55 is the suite's only arm asserting a BUDGET WARN line. It runs with origin fetched and greps only `BUDGET WARN — role-body`, and its own comment says it does not check a base that does not resolve. Losing the suffix or the reassignment would therefore make an ungraded growth check read as a plain warning, with every arm green. The path is reachable: resolve_compare_base returns None with no remote or a never-fetched ref, and measure_source_bytes raises when the role lies outside the root. The effect is contained because the code is correct today and only the guard is missing. The fix covers the unresolved base only. It leaves the except path, which the claim also names, with no arm. If the remote is removed right after the grown-role case, the existing lowered-budget row would also run with no base and stop testing that a budget change is not growth. | instance | - | class:refusal-branch-with-no-arm |
| 8 | verification | tools/playbook/tag_index.py@cc5e4a3a:819 | medium | medium | confirmed | This diff added `load_roles_lib` in tag_index.py, with its `except LookupError` raising a TagError that names roles_lib.py. Grepping tools/ finds only the definition, the callers in tools/playbook/edge_grammar.py@c53dd8cd:490 and tools/playbook/positional.py@5c100b06:334 and 368, and the README. The ten `positional-handed` SELFTEST_ROWS all run gov_tag.py's fixture with the roles kit resolvable, and no row asserts the refusal. `positional.py` main catches only PolicyRefused and TagError, so without the handler a bare LookupError would escape as a traceback. Spec 15 AC6 was observed only by a one-off probe recorded in the ledger. A swallowed or dropped refusal would leave the selftest green. The behaviour is correct today, so the effect is contained. The fix cures the class: both callers go through this one loader, the refusal row goes red when the handler is dropped or swallowed, and the no-marker twin checks that the kit is loaded only when needed. load_memory_tree is itself cached, so a patch applied after the fixture has loaded it does not trip that kit's refusal first. | sound | - | class:refusal-branch-with-no-arm |
| 9 | verification | tools/roles/check_roles.py@caddc14d:1108 | medium | medium | confirmed | This diff added R17. Arm 54's 'uncited' case plants only `roles.no-spawn`, a real catalogue key, so it reaches only the `elif key not in cited_keys` branch. The arm's comment says it does not check 'a tuple member naming no catalogue key, or the unarmed note with no policy kit'. Grepping tools/ for 'R17 unarmed', 'names no key of the policy' and 'no.such-key' finds no test file. Spec 13 section 7 says the new arm covers AC7, and AC7 requires two defects, one of them for `no.such-key`, so the arm falls short of the stated coverage. AC7's second half and AC8 were observed only by probes. The unarmed note is the only thing that tells a skipped R17 from a pass, and it could be dropped with every arm green. The code is correct today, so the effect is contained. The fix covers both unarmed outcomes. `no.such-key` takes the first branch and `roles.no-spawn` the elif, giving exactly two lines. Moving the fixture's catalogue.toml aside makes resolve_kit_dir raise the LookupError that read_register_field turns into the note. The case must relax the loop's existing `len(got) == 1` check, and the fix's 'expect two R17 lines' already implies that. | sound | - | class:refusal-branch-with-no-arm |
| 10 | intent | tools/roles/check_roles.py@caddc14d:1024 | high | high | confirmed | Confirmed from the code and a probe. measure_source_bytes sets `text = g.stdout if g.returncode == 0 else b""`, so an absent file and a bad revision both read as 0 bytes. I ran it on gov-builder.agent.md: 0 at the root commit, 4933 in the tree, and 0 for a nonexistent revision. The warn branch then calls add_defect whenever now > was. resolve_compare_base returns the merge-base with the remote's default branch, so on an adopter's install branch the role files are absent at the base and any over-budget role becomes an R5 defect. The rule is new in this diff; the ledger's AC8 says the base check_roles.py exited 0 on a grown role. It is reachable: kit.toml ships the `roles catalogue` leg to adopters with subject repo, and budgets.enforce defaults to warn. render_static_block measures the adopter's own charter blocks, granted gates and envelope against gov's budget, and the gov-builder and gov-spec-writer budgets are recorded as exact measures. The spec does state that an absent source reads zero, but no listed by-design row covers it, and it contradicts the spec's own migration claim that no landed role is retroactively red. The red is loud and stops once the install is on main, but it blocks the install or upgrade bar and tells the adopter to edit a kit-owned file. The fix covers both cases: absent or unreadable at the base, and a kit upgrade that lengthens a role. It restores the earlier BUDGET WARN behaviour for them. | sound | - | class:adopter-migration-sweep |
| 11 | intent | tools/roles/check_roles.py@caddc14d:1080 | medium | medium | confirmed | Confirmed by re-running the regex. Over "Write them as `key:\n  value` lines, and follow `build.divergence` here." R17's findall returned only ' lines, and follow ', while the substring test that handoff.py render_policy_blocks uses returned True. So the checker and the render disagree on what a citation is, and an unhanded key after a wrapped code span passes R17, which this diff added to catch exactly that. It is latent today: over every shipped agents/*.agent.md source, both tests find the same single citation, build.divergence in gov-builder. The effect is therefore contained until a role body is reworded. Deriving citations with the render's own backticked-substring test over the catalogue keys removes the pairing problem for every position and makes the two sides agree. The proposed arm 54 case would cover it. | sound | a-pair-exists-and-it-is-the-wrong-one | class:a-pair-exists-and-it-is-the-wrong-one |
| 12 | intent | memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-14-1-acceptance-ledger.md:10 | medium | medium | confirmed | Confirmed from the records, with one part weaker than claimed. The ledgers of units 13, 14 and 15 each say RED-first observations are owed at the close: arms 53 and 54, every New arm of spec 14, and the positional-handed selftest rows. BUILD-METHOD assigns that observation to the main loop at the close, and spec 14 section 5 says each arm is seen red there. All three units read CLOSED in the build README. Searching the build's records, RUN.md, BACKLOG.md and the range's commit messages, I found no record of any of them being discharged and no ask carrying the debt. The later bar-suites brief does not name it either. The floors 4386, 1152 and 1141 are commented as counted by reading with no suite run. Two things narrow it. RUN.md records one roles-suite run failing 4 of 277 arms, all in arms 8 and 31, so arms 53 to 55 were seen green there but not red. The override commit says the landing bar was red on only two other legs, which implies the two `--check` wiring legs passed, though no record says so for AC4. The builders did see each break red in scratch slices, so the effect is contained: an unverified arm or floor, not a known wrong result. Running the staged breaks and recording them, or filing one ask naming each unobserved arm and floor, clears or tracks the debt for all three units. | sound | - | class:orchestrator-hand-off-owed-a-disposition |
| 13 | intent | memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-14-widen-8.md:7 | low | low | confirmed | I re-ran the evidence: 66e5ea3ba0's scan_spawn_file over tools/unattended/check-unattended.test.sh, with the libraries SOURCED finds. It gives 1 pure-fn-subst site at 71ac11eeb, 1 at 07570e3370, 20 at 66e5ea3ba0 and 19 at 5470e28d52. With unattended.sh left out of the library set, 66e5ea3ba0 and 5470e28d52 both fall back to 1. The only new driver source is line 4897, the FF14 AC12 arm this diff adds. The 19 extra hits are at lines 4078-4136 and 5412, all `$(declared_list`, `$(declared_scalar` or `$(fact` text inside single-quoted `mutate` sed patterns. None is in the new arm and none forks. Widen-8's reason, that the new arms 'fork per their existing helpers' idiom, adding sites at three rows', is therefore false for this row, which the diff moved from 1 to 20. Both the record and the row are new in this diff, so the defect is in scope. I did not check the claim about what the owner was told beyond the record's own text. Low, because the effect is a wrong rationale and a pinned count of non-forks; no product behaviour or gate verdict is wrong. Fix: either alternative returns this row to 1, but they are offered as equals. Re-spelling the source line only hides this one library from the scanner, and any other suite that sources a library and quotes its calls would still be miscounted. Only the scanner change cures the class, and it needs real quote tracking plus a re-measure of every row, not just this one. | instance | - | gate:shell-hygiene selftest |
