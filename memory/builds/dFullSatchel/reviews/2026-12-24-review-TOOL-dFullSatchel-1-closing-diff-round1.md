**Serves:** diff-review TOOL-dFullSatchel-1 TOOL-dFullSatchel-2
**Caused-by:** TOOL-dFullSatchel-1

# Closing diff review, round 1: dFullSatchel, whole copies of the policy kit and the arm that checks them

Tier-2 · 2026-12-24 · on `branch/unruffled-mestorf-a1d745` · adversarial fan: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). Unit 1 takes six fixture copies of the policy kit by pattern. Unit 2 adds `arm_kit_copies` to `tools/policy/check_policy.py`, which reds a statement naming `policy.py` and some, not all, of the modules it imports. The base is dSteadyBar's prepared landing, already merged here, so that build's commits are outside this review. Every line ref in the items below is pinned to its blob at the reviewed sha `ccbeeea5`.

**Reviewed range:** `3ee136935d04ec8441d2520310f8af82a9e52af8...ccbeeea5861c6fb4e33b04e55cfb9736f13745fe`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or a high. Five items are MEDIUM and one is LOW. All six sit in unit 2's arm or its test case. Unit 1's six copies are correct as they stand, and L1 asks for a check that keeps them so.

No tracked file triggers a false finding today. The arm also ships to adopters, where it grades their code and has no waiver, so M1, M2 and M4 matter most there.

## Review shape

Intensity **full** · raw **9** · confirmed **7** · refuted **1** · merged **1** · unverified **0** (0 uncertain) · precision **0.89**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 0 | 0 | 1 | 0 | 0 | 1.00 |
| correctness | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 3 | 2 | 1 | 0 | 0 | 0 | 0.67 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 6 items, 0 BLOCKER, 0 HIGH, 5 MEDIUM, 1 LOW.
Adjudicated tally by raw confirmed finding: 7 findings, 0 blocker, 0 high, 6 medium (ids 2, 3, 4, 5, 7, 9), 1 low (id 6).
The tallies differ because ids 2 and 9 are one defect, item M1. Every finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 1 duplicate refutation counted as a merged confirmation (id 1, into id 2), 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 1 judged sound (id 4), 3 judged UNSOUND (ids 2, 3, 5), 3 judged INSTANCE-ONLY (ids 6, 7, 9), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 2 RE-GRADED by the skeptic (id 2, high to medium; id 6, medium to low).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: supplied for verification, correctness and seams.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 3 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 58 items acquired by the harness from `--for-diff 3ee136935d04ec8441d2520310f8af82a9e52af8..ccbeeea5861c6fb4e33b04e55cfb9736f13745fe`, each assigned to exactly one of 5 lenses: security 12, correctness 12, seams 12, verification 11, intent 11.
- By design: the caller's byDesign, and 1 invariant from the checklist's by-design block.
- Refuted findings shown: 1. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 58 class slugs and 258 leg names were handed.

No lens or skeptic batch died and no finding is outstanding, so this run is complete.

## MEDIUM

### M1 · The arm reads comments as copy lists (ids 2, 9)

**Where:** `tools/policy/check_policy.py@948366c5:1358`, the line-based half of `scan_statements`.

**What is wrong:** outside Python, the scanner drops a line only when it opens with `#` or `//`. Every other comment stays in the statement text and is matched. Each of these was run through `scan_statements` and came back with its comment intact:

- a JSDoc line, ` * policy.py asks budgets.py for the cap`
- a block comment, `/* policy.py asks budgets.py */`
- a trailing shell comment, `run_it   # policy.py asks budgets.py`
- a trailing JavaScript comment, `x();  // policy.py asks budgets.py`

The Python half drops the same trailing comment, so the two halves disagree on one rule. The kit's README says "a comment and a docstring are none" (`tools/policy/README.md@14388779:611`). The spec's risk note covers only a message outside a comment, and the docstring lists only lists the arm misses, so this false finding is disclosed nowhere.

**Consequence:** prose that names `policy.py` and one of its two modules fails the bar, with advice to copy a kit nothing copies. The arm has no waiver, so the only way out is to reword the comment. No tracked line triggers it today. The header of `tools/roles/spawn-guard.js` already names `policy.py` on a ` * ` line, so adding one module name there would.

**Fix:** the skeptic rejected id 2's proposed fix and judged id 9's as curing the cited instance only. The corrected fix strips comment text in the whole line-based path, including the fallback for a Python file that does not tokenize, and keeps line numbers unchanged:

- **`*.js`, `*.mjs`, `*.cjs`:** remove `//` tails and every `/* ... */` span, inline or over several lines. Recognise either opener only outside a string, template or regex literal.
- **Shell, `.githooks` files and the Python fallback:** remove a `#` comment that starts the line or follows whitespace, outside quotes.

The quote rule is what makes this safe. A glob such as `'*builds/*/README.md'` (`tools/hooks/scratch-guard.js@f35df1aa:1293`) holds `/*`. Blanking from there would erase real code up to the next `*/` and hide a short copy, which is why id 2's proposal was rejected.

Once the shell comment is stripped, drop "a shell list whose trailing comment names the module it leaves out" from the docstring's WHAT IT DOES NOT SEE.

**Left-shift gate:** the `kit-copies` case, on the `policy fixtures` leg. See each row red first where the current scanner fails it.

- **`WHOLE_COPIES`:** a JSDoc block, an inline block comment, a trailing `//` and a trailing shell `#`.
- **`SHORT_COPIES`:** a short list after a JavaScript string holding `/*`, and a shell list whose trailing comment names the omitted module.

Pinning both directions guards against the class `a-view-fix-trades-one-blindness-for-another`.

**Duplicate:** id 1, from the security lens, reported the block-comment half of this. The harness merged it into id 2.

### M2 · A whole copy typed as two statements is reported as short (id 3)

**Where:** `tools/policy/check_policy.py@948366c5:1391`, the predicate in `arm_kit_copies`.

**What is wrong:** the arm judges each statement alone. `cp $K/policy.py $K/budgets.py T/` followed by `cp $K/presets.py T/` copies every module, yet line 1 is reported as `without presets.py`. The docstring lists "a list split over several statements" only as something the arm does not see. This split is seen and misjudged. The spec's risk note says of such a finding that the copy already refuses any committed policy file, which is untrue here.

**Consequence:** a false finding blocks a landing. The natural repair of an old short list, adding a second `cp` line below it, stays red, and "or name every module" does not say they must share a statement. No tracked statement hits it today. Joining the lines or copying by pattern clears it.

**Fix:** the skeptic rejected the finder's proposal. The corrected fix keeps judging one statement at a time and states the rule: a whole copy typed over several statements is red by design.

- Say it in the finding text ("copy the kit's `*.py` and `*.toml` by pattern, or name every module in ONE statement"), the arm's docstring, the README row and the spec's risk line.
- Word the finding as what the statement names, not as a claim that the fixture lacks the module.

L1 changes the same sentence of the finding text, so make both edits together.

**Left-shift gate:** the `kit-copies` case, on the `policy fixtures` leg. Add the two-line whole copy, pinned as an expected finding.

### M3 · A backslash inside a trailing comment hides a short copy (id 4)

**Where:** `tools/policy/check_policy.py@948366c5:1361`, the continuation test in `scan_statements`.

**What is wrong:** the scanner joins the next line whenever a line ends in a backslash. In shell, a backslash inside a comment does not continue the line. These two lines are read as one statement:

```sh
cp "$K/policy.py" "$K/budgets.py" T/ # copy \
test -f T/presets.py
```

The second line supplies the missing name, so the arm finds nothing. Bash runs them separately, and the `cp` leaves `presets.py` behind.

**Consequence:** the arm passes a list it exists to refuse, and its docstring does not name this blind spot. The shape is contrived and no tracked instance was seen. A fixture that is short this way still fails in its own suite.

**Fix (judged sound):** decide continuation on the line after its trailing comment is stripped, using M1's strip, and require an odd number of trailing backslashes. The strip must respect quotes and need whitespace before `#`, because tracked lines such as `tools/check-agent-cap-restatement.test.sh@5f6dddf5:429` hold a quoted `#` before a real continuation.

**Left-shift gate:** the `kit-copies` case, on the `policy fixtures` leg. Add the two lines above to `SHORT_COPIES` and see the current code miss them first.

### M4 · A policy-only update reds an adopter on gov's own older kits (id 5)

**Where:** `tools/policy/check_policy.py@948366c5:1383`, the population `arm_kit_copies` reads.

**What is wrong:** the arm skips only the policy kit's own directory, the memory root and `help/`. In an adopter it therefore grades the other installed gov kits as if the adopter had written them. Older releases of those kits hold the short lists unit 1 mends. Line 75 of `tools/loop/review_bounds.py` on `origin/main` is one: `("policy.py", "budgets.py", "catalogue.toml")`. At the base, the arm's match also hits copies in the roles and unattended suites. `govkit update --kits policy` moves the policy kit alone, and nothing makes the loop, roles or unattended kits move with it.

**Consequence:** after that legal update, the adopter's `policy check` leg fails on files gov owns. The leg has an empty guard, so it runs on every bar. The printed remedy tells the adopter to edit an engine file, which forks it from later updates. The spec's risk note covers only an adopter's own list. The red is visible, and updating the sibling kit clears it.

**Fix:** the skeptic rejected the finder's proposal. Gov's own `.governance/install.json` is a receipt whose rows claim these same files, so a rule keyed on those rows alone would misfire in this repository. One of the finder's options would silence the arm over gov's own copies, and the other would tell gov to update its own source. The corrected fix:

- Apply the receipt rule only where the receipt's top-level `mode` is not `source`. A source-mode receipt, or none, keeps today's finding and remedy.
- In an adopter, for a hit on a path another kit's engine row owns, name the owning kit and give `govkit update --kits <kit>` as the remedy, not a hand edit.
- State in the README's adopter table and in `help/policy.md` that installed kits copying the policy kit are updated together with it.

**Left-shift gate:** the `kit-copies` case, on the `policy fixtures` leg, with a row for each state. An adopter receipt claiming the short-list file under a sibling kit gets the update remedy. A source-mode receipt with the same row still reds with the copy remedy.

### M5 · No test reaches the fallback for a Python file that does not tokenize (id 7)

**Where:** `tools/policy/check_policy.py@948366c5:1354`, the `except (tokenize.TokenError, SyntaxError)` branch of `scan_statements`.

**What is wrong:** both Python files the `kit-copies` case plants tokenize, and so does every tracked Python file the arm reads here. Neither the fixture nor the real-tree run enters the branch. The docstring and unit 2's spec both state its behaviour.

**Consequence:** the shipped code is right today, but breaking it leaves everything green. Catching only one of the two exceptions lets the other end the check in a traceback. Dropping the `out, held` reset raises a `TypeError` on an unterminated triple quote and reports the statement twice on a bad dedent. An adopter's tracked template or broken file can reach this path.

**Fix:** the finder proposed one file with an unterminated triple quote, which cures the cited instance alone: it stays green when the clause is narrowed to `TokenError`. The class-level fix adds two untokenizable `.py` files to `SHORT_COPIES`. Each names `policy.py` and `budgets.py` on one physical line at line 2, and each is owed exactly one finding at `:2`.

- One later opens an unterminated triple quote, which raises `tokenize.TokenError`.
- The other later holds an inconsistent dedent, which raises `IndentationError`, a `SyntaxError`.

**Left-shift gate:** those two rows, on the `policy fixtures` leg. See the case red with the except clause removed, with either exception type dropped from it, and with the reset removed. The class is `refusal-branch-with-no-arm`.

## LOW

### L1 · The remedy text omits the `kit.toml` exclusion, and no check holds it (id 6)

**Where:** `tools/policy/check_policy.py@948366c5:1394`, the finding text, and `help/policy.md@23bf5d1a:132`.

**What is wrong:** unit 1's S5 says every fixture copy leaves the kit's descriptor, `kit.toml`, out. Both texts say to copy the kit's `*.py` and `*.toml` by pattern, and `*.toml` matches `kit.toml`. Neither mentions the exclusion. No assertion reads the file list of any of the six copies, and unit 1's AC5 was a probe run once during the build.

**Consequence:** someone who follows the remedy, or drops one `rm -f`, puts the descriptor in a fixture. `resolve_generated_indexes` (`tools/unattended/lib-unattended.sh@bdada427:1440`) reads every tracked sibling `kit.toml`, and the policy kit's declares two generated outputs, so an unattended fixture would silently gain both. The arm stays green, because a pattern copy names no module. This is low because all six copies are correct today, the harm needs a later edit, and no test was shown to change its result.

**Fix:** the finder proposed the text change and an assertion beside the three unattended copies, which cures the cited instance alone. The class-level fix has two parts:

- Say "`*.py` and `*.toml` by pattern, its `kit.toml` left out" in the finding text, `help/policy.md` and the arm's docstring.
- Assert that the copied directory holds `presets.py` and no `kit.toml` at all six copies.

The six copies are:

| copy | where |
|---|---|
| the no-driver plant | `tools/loop/review_bounds.py@0c444ba3:277` |
| `write_policy_kit` | `tools/roles/spawn-guard.test.sh@b6c7608e:519` |
| arm 6 | `tools/roles/adopt-roles.test.sh@0781a2be:461` |
| `seed_witness_fixture` | `tools/unattended/check-pass-order.test.sh@a76c8963:953` |
| `seed_bound_kits` | `tools/unattended/check-unattended.test.sh@adf1bc0a:260` |
| `write_switch_fixture` | `tools/unattended/unattended.test.sh@f645a0bb:2656` |

**Left-shift gate:** those assertions, each in the suite that makes the copy. Drop the `rm -f`, or the name filter in `review_bounds.py`, and see each one red. The class is `rule-stated-with-no-check-that-fails`.

## Refuted, not carried

Id 8 said no standing check fails if the older callers of `derive_code_files` start reading self-tests. It was refuted as pre-existing: the base had the same gap, and this diff keeps the old behaviour by default. It is not a twin of any confirmed finding.

review-shape kind=diff-review round=1 intensity=full at=synth raw=9 confirmed=7 refuted=1 merged=1 unverified=0 blocker=0 high=0 medium=6 low=1 agents=11 out-tokens=59374 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=3 prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/policy/check_policy.py@948366c5:1358 | medium | - | refuted | duplicate of id=2. Same line, same missing comment handling in scan_statements' non-Python branch, same false red. The defect is real: my probe of scan_statements returned the JSDoc line ' * policy.py asks budgets.py for the cap' as a statement at line 2. id=2 covers this block-comment case plus trailing # and // comments. On the fix: it blanks only JavaScript /* */ spans, so a trailing `# policy.py asks budgets.py` in shell or a trailing `//` in JavaScript still reds. | instance | a-view-fix-trades-one-blindness-for-another | - |
| 2 | correctness | tools/policy/check_policy.py@948366c5:1358 | high | medium | confirmed | I called scan_statements on each input. The JSDoc line, `/* policy.py asks budgets.py */`, `run_it   # policy.py asks budgets.py` and `x();  // policy.py asks budgets.py` all came back with the comment text intact; the same trailing comment in a.py came back as `x ( )`. arm_kit_copies then matches policy.py and budgets.py without presets.py and appends a finding, so prose reds the check. The diff adds this code. The README row says 'a comment and a docstring are none', and AC2 says red when a comment is read as a statement. The spec's risk note covers only a message OUTSIDE a comment, and the docstring lists only misses, so this is not disclosed. Medium, not high: it is a false red, not a false pass; it needs a comment naming policy.py and one but not both modules; my grep of tracked js/mjs/cjs/sh found no single line naming both the reader and a module; and rewording the comment clears it. On the fix: it qualifies `//` and `#` as unquoted but blanks /* */ spans with no string rule. Globs such as '*builds/*/README.md' at tools/hooks/scratch-guard.js@f35df1aa:1293 hold `/*`, so blanking would start inside a string and could erase real code, a short copy included, up to the next `*/`. That trades a false red for a silent miss. | unsound | - | gate:policy fixtures |
| 3 | correctness | tools/policy/check_policy.py@948366c5:1391 | medium | medium | confirmed | I ran scan_statements on the two-line text (tools/policy is unchanged since ccbeeea586). It returns two statements, (1, policy.py + budgets.py) and (2, presets.py). arm_kit_copies tests each one alone, so line 1 meets `held and len(held) < len(modules)` with the reader named. It is reported as `without presets.py`, although the next line copies that file. The declared blind spot, 'a list split over several statements', describes something the arm does not see. This is the reverse: a false red. Spec section 5 says 'the finding is true there: that copy already refuses any committed policy file', which is untrue for this fixture. The remedy text, 'or name every module', does not say they must be in one statement. WHOLE_COPIES has no such control. The effect is contained: no tracked statement hits it today, and joining the lines or copying by pattern clears it. The first fix option is weak. Clearing a module on an adjacent or same-file mention needs shell destinations parsed. Without that, a following `test -f T/presets.py`, or a second fixture's copy in the same file, would hide a real short list. The fallback option, stating the one-statement rule, is the safe one. | unsound | - | gate:policy fixtures |
| 4 | correctness | tools/policy/check_policy.py@948366c5:1361 | medium | medium | confirmed | I ran scan_statements on the cited text. It returns one statement holding both lines, so presets.py from `test -f T/presets.py` counts as named and the arm finds nothing. The cause is `if not line.endswith("\\")`, which ignores comments. I also ran bash on `echo one # copy \` followed by `echo two`: it printed both, so a backslash inside a comment does not continue the line, and the real cp would leave presets.py behind. The declared blind spot about trailing comments covers a comment that itself names the omitted module. Here the name comes from a separate following statement, so that entry does not cover it. The scanner is new in this diff. I grade it medium because the shape is contrived, I saw no tracked instance, and a short fixture still fails loudly in its own suite. The fix cures the class: deciding continuation on the comment-stripped line with an odd backslash count matches shell. The strip must respect quotes and need whitespace before `#`, because tracked shell lines such as tools/check-agent-cap-restatement.test.sh@5f6dddf5:429 hold a quoted `#` before a real continuation. | sound | - | gate:policy fixtures |
| 5 | seams | tools/policy/check_policy.py@948366c5:1383 | medium | medium | confirmed | I ran this diff's scan_statements and the arm's match over the base text. tools/loop/review_bounds.py@0c444ba3:75 is hit (budgets.py without presets.py), as are six lines of spawn-guard.test.sh, tools/roles/adopt-roles.test.sh@0781a2be:461 and tools/unattended/unattended.test.sh@f645a0bb:2662. origin/main holds the same line 75, so already installed loop kits can carry it. The loop kit ships `**` as engine, and derive_code_files skips only the policy kit's own directory, the memory root and help/. govkit's `--kits` narrows an update to the named entries plus those from derive_marker_coupling. Only drift-audit and hooks declare marker_carriers, so nothing moves loop, roles or unattended with policy. The `policy check` leg ships with an empty guard, so a scoped policy update reds the adopter's bar on a file gov owns, and the printed remedy says to edit it. The spec's risk note covers only an adopter's own list. The effect is contained: a visible red, cleared by updating the sibling kit. The fix is unsound as written because gov's own .governance/install.json is a source-mode receipt whose `files` rows claim the sibling kits' engine files. Keyed on `files` rows alone, the announce option would silence the arm over gov's own copies, which are its main population. The other option would tell gov to run `govkit update` on its own source. | unsound | - | gate:policy fixtures |
| 6 | verification | tools/policy/check_policy.py@948366c5:1394 | medium | low | confirmed | The finding text at tools/policy/check_policy.py@948366c5:1394 says "copy the kit's *.py and *.toml by pattern", and the sentence this diff adds to help/policy.md says the same. Neither mentions kit.toml, which `*.toml` matches. The six copies each exclude it by hand. A grep of the suites for kit.toml found only the copy and `rm -f` lines and unrelated planted descriptors, with no assertion on the copied file list. resolve_generated_indexes does glob every tracked sibling */kit.toml, and the policy descriptor declares two [[generated]] rows, so a descriptor left in an unattended fixture would add two pairs. Low, because all six copies are correct today and the harm needs a future edit. It also reaches only fixtures that run the unattended kit: tools/check-line-length.test.sh@8e275af0:388 already copies kit.toml with the pattern. No arm was shown to change its result from the two extra pairs. The text part of the fix is right, but its assertion covers only the three unattended copies, while spec 1 S5 states the rule for all six. | instance | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 7 | verification | tools/policy/check_policy.py@948366c5:1354 | medium | medium | confirmed | The diff adds scan_statements with an `except (tokenize.TokenError, SyntaxError)` fallback, and its docstring and Spec 2 both state that behaviour. The only .py files in SHORT_COPIES and WHOLE_COPIES are copies/tuple.py and copies/docstring.py, and both tokenize. I tokenized every .py file in derive_code_files(tests=True) on this tree (541 files in all) and none failed, so neither the fixture nor the real-tree run enters the branch. In-memory mutations change behaviour that no case observes. Catching only one of the two exceptions raises an uncaught TokenError or IndentationError. Dropping the reset gives a TypeError on an unterminated triple quote and a duplicate [2, 2] on a bad dedent. The shipped code is correct on both inputs, answering [2], so this is a contained coverage gap on a path that adopters' files can reach. Fix: the proposed unterminated-quote file does go red with the except clause or the reset removed. It stays green when the clause is narrowed to TokenError alone, because an inconsistent dedent raises IndentationError. Narrowing is one of the mutations the finding names, so one file cures only part of the class. | instance | - | class:refusal-branch-with-no-arm |
| 8 | verification | tools/policy/check_policy.py@948366c5:1284 | low | - | refuted | Pre-existing. At base 3ee13693, derive_code_files already filtered with `not READER_SKIPPED.search(f)`, and the budgets-limits-reader case planted the same scripts/reader.sh and no self-test path. Dropping that filter at the base would have widened the same two arms just as silently, so the missing check on self-test exclusion is unchanged by this diff. I observed that the diff keeps the behaviour: the default is tests=False, both old callers (arm_single_reader and arm_cap_census) pass nothing, and the default population here is 456 files against 541 with tests=True. Spec 2's AC3 is written as a `python -c` probe, not a standing case, so no promised check is missing. The impact needs a hypothetical future edit. Fix: the proposed fixture would catch a flipped default, but it exercises arm_limits_readers only, so tests=True passed at arm_cap_census's call site would still go unseen. | instance | observed-by-claim-no-arm-discharges | - |
| 9 | intent | tools/policy/check_policy.py@948366c5:1358 | medium | medium | confirmed | In tools/policy/check_policy.py at ccbeeea586, scan_statements skips a non-Python line only when it opens with `#` or `//` and no statement is open. I imported the module and ran it. The block comment `/**\n * policy.py reads budgets.py\n */` yields the statement ` * policy.py reads budgets.py`. `python policy.py get k  # needs budgets.py` and `f() // policy.py reads budgets.py` are each returned whole. derive_reader_modules answers budgets.py and presets.py, so each of these names the reader and one of two modules, and arm_kit_copies would append a finding. The new README row says 'a comment and a docstring are none', and the spec's risk line expects a false red only from a message OUTSIDE a comment. The disclosed limits cover missed lists only, not this false red. The diff adds the arm, and it ships to adopters. The effect is contained: a false red with a clear file:line, avoidable by rewording, and the finder reports no tracked line triggers it today. Fix: it cures the cited JSDoc and trailing-comment cases. It is limited to 'non-Python files', so a Python file that does not tokenize takes the same line fallback and still has its trailing comments graded. Skipping only 'lines inside' a block comment also leaves an inline `/* ... */` after code. The outside-quotes condition is stated only for trailing comments, so a glob string holding `/*` in JS could open a false block and hide later copies. | instance | - | gate:policy fixtures |
