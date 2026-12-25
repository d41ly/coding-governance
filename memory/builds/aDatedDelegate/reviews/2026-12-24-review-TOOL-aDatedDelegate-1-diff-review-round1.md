**Serves:** diff-review TOOL-aDatedDelegate-1
**Caused-by:** TOOL-aDatedDelegate-1

# Diff review, round 1: TOOL-aDatedDelegate-1, the minter owes a version for the verdict-epoch gate's delegates

Tier-2 · 2026-12-24 · light adversarial fan through `tier2-review.js`: 3 finder lenses (`gov-reviewer`), 3 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds one unit, whose spec is `memory/builds/aDatedDelegate/spec/2026-12-24-spec-TOOL-aDatedDelegate-1.md`. Its product change is under `tools/govkit/` and `tools/memory-tree/`: a descriptor key `version_from.delegates`, its reader `read_delegates`, the verdict `derive_epoch_state` that now measures those files, and their test arms. Line refs in the items are pinned to blobs at the reviewed sha `04aeaa10`.

**Reviewed range:** `00ac1f245fb8b5bb58d6b580a59e0bb98d4568b3...04aeaa1041c534b55f13cb38f006632c197716db`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or HIGH. Four items are MEDIUM and two are LOW:

- M1: `read_delegates` misses a second `DELEGATES` assignment that does not open its line, and returns a shorter list with no fault.
- M2: no arm covers a gate file that is missing or does not decode.
- M3: the arm for a path above the repository passes without exercising that rule.
- M4: an edit to the gate's `DELEGATES` line alone does not select the suite that checks it.
- L1: no arm covers an indented second assignment.
- L2: several texts still say the epoch rule measures shipped bytes alone.

M1 is the only item about shipped behaviour. It bears on the caller's limit that a delegate list which cannot be read is never clean. Today's gate file has one plain assignment, so M1 has no effect until that list is next edited. No confirmed finding reports a breach of the other three limits: the gate's verdict not weakened, no delegate dropped, and `tools/push-main.sh` not edited.

## Review shape

Intensity light, raw 6, confirmed 6, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 6 items, 0 BLOCKER, 0 HIGH, 4 MEDIUM, 2 LOW.
Adjudicated tally by raw confirmed finding: 6 findings, 0 blocker, 0 high, 4 medium (ids 1, 3, 4, 5), 2 low (ids 2, 6).
Each item holds one finding, and every finding keeps its binding grade.
No refuted finding was shown, so no twin is flagged.

## Run integrity

- Intensity: light. The security and intent lenses were NOT run, so their classes were swept only through the checklist shares. This is not a full review.
- Lenses: 3/3 returned, 0 DIED.
- Skeptic batches: 3/3 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 4 judged sound, 1 judged UNSOUND (id 2), 1 judged INSTANCE-ONLY (id 5, curing the cited instance and leaving its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: no spec was supplied to the harness. The lenses had the caller's `context` statement and the range's commit messages.
- Checklist: 55 items acquired by the harness from `--for-diff 00ac1f245fb8b5bb58d6b580a59e0bb98d4568b3..04aeaa1041c534b55f13cb38f006632c197716db`, each assigned to exactly one of 3 lenses: correctness 19, seams 18, verification 18.
- By design: none supplied — no caller byDesign and a block of 0.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 55 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

## Items

### M1 (MEDIUM, finding 1): a second `DELEGATES` assignment that does not open its line is not seen

**Where:** `tools/govkit/govkit.py@b2d8e4bc:14775`, in `read_delegates`.

**What is wrong:** `read_delegates` reads the verdict-epoch gate's `DELEGATES="..."` line as text and is meant to refuse a file that assigns the list more than once. It finds assignments with `re.match(r"[ \t]*DELEGATES\+?=", ln)`, which sees only one that opens its line. These three forms are not counted:

- `[ -f x ] && DELEGATES="$DELEGATES ${_kit}gotchas.py"`
- `if true; then DELEGATES+=" ${_kit}gotchas.py"; fi`
- `export DELEGATES="${_kit}gotchas.py"`

With a good first line above any of them, the reader returns that line's list and an empty `why`. Its docstring says a list it cannot read is "never a shorter one", and the new comment in `tools/memory-tree/check-verdict-epoch.sh` says any other form is a FAILED line from both verbs. The spec says the same.

**Consequence:** Nothing is wrong with today's gate file. If a later edit extends the list in one of these forms, bash runs it and the gate scans a delegate that `mint` and `epoch` do not measure. If no kit ships that delegate, a push goes red on a version the lander never minted, which is the defect this unit removes. The gate itself still goes red, so no undated move lands unseen.

**Fix (judged SOUND by the skeptic):** Count every assignment on a non-comment line, wherever it sits:

```python
lines = [ln for ln in text.split("\n")
         if not ln.lstrip().startswith("#") and re.search(r"(?<![A-Za-z0-9_])DELEGATES\+?=", ln)]
```

Keep the existing one-line and `fullmatch` tests, which then refuse all three forms. The skeptic ran this search: it counts exactly one line in the real gate file. It would also refuse a line that only mentions `DELEGATES=`, such as an `echo`, which is a loud failure in the safe direction.

**Left-shift gate suggestion:** Add two forms to the AC3 loop in `check_mint_verb`, held by the `govkit selftest` leg: a good line followed by `[ -f x ] && DELEGATES="$DELEGATES ${_kit}x.py"`, and a good line followed by `export DELEGATES=...`. See both go red over the current regex before the fix. The class is `parser-drops-rows-it-cannot-place`.

### M2 (MEDIUM, finding 3): no arm covers a gate file that is missing or does not decode

**Where:** `tools/govkit/govkit.py@b2d8e4bc:14773`, the `except` branch of `read_delegates`. The arms that should reach it are the AC3 loop at `tools/govkit/selftest.py@b21ef5c9:1576`.

**What is wrong:** When the file that `delegates` names is missing or is not UTF-8, `read_delegates` returns a fault. The spec's table of faults lists this case first. The AC3 loop always writes a readable `gate.sh` and varies only its text, and the arm over this repository's own descriptor reads the real, readable gate. No arm reaches the branch.

**Consequence:** The shipped code is correct today. The skeptic changed the branch to return an empty `why` and staged both cases. `epoch` and `mint` then printed `clean` and exited 0, and the committed arm forms the skeptic ran did not tell the two versions apart. The likeliest real break is a gate renamed while `kit.toml` keeps its old name. A regression there would break the limit that an unreadable list is never clean, and no check would fail.

**Fix (judged SOUND by the skeptic):** In `check_mint_verb`, after the text forms, add two cases with the same assertion on both verbs:

1. `gate.sh` unlinked.
2. `gate.sh` written as bytes with an invalid UTF-8 sequence, such as `b'DELEGATES="\xff"\n'`.

See both go red against a copy whose `except` branch returns an empty `why`.

**Left-shift gate suggestion:** The two cases are the gate, held by the `govkit selftest` leg. The class is `observed-by-claim-no-arm-discharges`. The question for a reviewer is: does each row of a spec's fault table have an arm that stages it?

### M3 (MEDIUM, finding 4): the arm for a path above the repository passes without exercising the rule

**Where:** `tools/govkit/selftest.py@b21ef5c9:1499`, the fixture's `DELEGATES` line, and the comment above it.

**What is wrong:** `read_delegates` passes over a word for either of two reasons: its path lies above the repository, or it names no file. The fixture's third word, `${_kit}../../../out.py`, stands for the first reason, and the comment says so. No `out.py` is ever created beside the fixture repository, so the no-such-file test drops the word on its own. The test for a path that opens with `..` is never what decides.

**Consequence:** The shipped rule is correct. With it removed, the fixture gives the same results as before. Once `out.py` exists there, the version without the rule makes `epoch` and `mint` exit 2, with git's `'../out.py' is outside repository`. Losing the rule would therefore stop both verbs with an error and would not read as clean. The spec's security line rests on this rule, and no check can fail for it.

**Fix (judged SOUND by the skeptic):** Create the file before the arms run, for example with `(tmp / "out.py").write_text(...)`. The fixture root is `tmp/mint-fx`, so the word resolves to that file. See the AC2 arms go red with the `".."` test removed from `read_delegates`. The skeptic found no other use of an `out.py` in that folder.

**Left-shift gate suggestion:** The corrected fixture is the gate, held by the `govkit selftest` leg. The class is `fixture-passes-by-finding-nothing`. The question for a reviewer is: when a fixture stages a skipped input, would the input be used if that one skip rule were gone?

### M4 (MEDIUM, finding 5): an edit to the gate's `DELEGATES` line alone does not select the suite that checks it

**Where:** `tools/govkit/selftest.py@b21ef5c9:1589`, `check_own_delegates`. The guard it is missing from is the `govkit selftest` row at `tools/govkit/registry.toml@a30e41a0:923`, rendered to `tools/gate-legs.json@b3a57800:3236`.

**What is wrong:** `check_own_delegates` reads `tools/memory-tree/check-verdict-epoch.sh` and asserts that `tools/check-spec-tokens.py` is among its delegates. A leg's guard lists the paths whose change selects it. The `govkit selftest` guard lists `check-verdict-epoch.test.sh`, but neither the gate itself nor `check-spec-tokens.py`.

**Consequence:** A diff that only drops the spec-token checker from the `DELEGATES` line does not select the leg, and the skip reads as a pass. That is the regression the arm exists to catch, and the skeptic found no other check that catches it: the shorter line still parses, and the gate's own import walk covers only files inside the kit.

There is a second effect. The suite's last arm, `check_selftest_guard_inputs`, compares the files the suite reads with this guard. By the skeptic's reading, that arm names the gate file as a miss whenever the leg runs. Four other files were already missing at the base: `lexicon/kit.toml`, `runtime/dispatch.js`, `runtime/harnesses/claude-code.toml` and `unattended/resume-tick.sh`.

**Fix (the finder's fix was judged INSTANCE-ONLY; this is the skeptic's class-level fix):**

1. In the `govkit selftest` `[[exempt_leg]]` guard of `tools/govkit/registry.toml`, add these six paths:
   - `{prefix}/memory-tree/check-verdict-epoch.sh`
   - `{prefix}/check-spec-tokens.py`
   - `{prefix}/lexicon/kit.toml`
   - `{prefix}/runtime/dispatch.js`
   - `{prefix}/runtime/harnesses/claude-code.toml`
   - `{prefix}/unattended/resume-tick.sh`
2. Re-render `tools/gate-legs.json`.
3. Confirm that `derive_guard_misses` over the selftest's literal joins is empty, and that a diff touching only the gate file selects the leg.

The finder's proposal adds only the first two paths. It cures the cited instance alone and leaves the guard arm red on the other four files.

**Left-shift gate suggestion:** The gate exists: `check_selftest_guard_inputs`, in the `govkit selftest` leg. It cannot help while the leg is skipped, so call that one function when an arm that reads a new file is added.

### L1 (LOW, finding 6): no arm covers an indented second assignment

**Where:** `tools/govkit/govkit.py@b2d8e4bc:14774`, the comment above the regex M1 cites.

**What is wrong:** The comment says an indented assignment counts as a second `DELEGATES` line, and the regex does count it. The AC3 forms stage a second line and a `+=` line at column 0 only.

**Consequence:** Shipped behaviour is correct. Without the leading `[ \t]*` in the regex, the reader returns the first line's shorter list with no fault, and no arm goes red. Harm needs a later edit to both the regex and the gate.

This is a separate item from M1. M1 is a form the reader gets wrong, and this is a form it gets right with no check.

**Fix (judged SOUND by the skeptic):** Add one form to the AC3 tuple:

```python
("an indented second line", f'DELEGATES={good}\n  DELEGATES="${{_kit}}x.py"\n')
```

See it go red with the leading `[ \t]*` removed. M1's fix replaces that regex. If M1 lands first, see this form go red with the search anchored at column 0 instead.

**Left-shift gate suggestion:** The new form is the gate, held by the `govkit selftest` leg. The class is `observed-by-claim-no-arm-discharges`.

### L2 (LOW, finding 2): several texts still say the epoch rule measures shipped bytes alone

**Where:** `memory/guides/SESSION-KICKOFF.md@cc128335:78`. The same wording stands in three more places:

- the `purpose` of the `kit epoch (shipped bytes move, the version moves)` leg, at `tools/govkit/registry.toml@a30e41a0:914`, rendered to `tools/gate-legs.json@b3a57800:3218`
- `tools/runtime/points.toml@abce70cf:43`
- the `run_minter` comment at `tools/push-main.sh@69a6185a:1924`

**What is wrong:** The kickoff guide describes `govkit.py epoch` as grading "a kit whose shipped bytes moved since <base>". The verb now also measures the declared delegates, and its own docstring says "shipped or delegate bytes". The spec's list "The texts" does not name these places. The build's deviation-1 record names only two texts, both under `tools/run-gates/`.

**Consequence:** Text only, with no effect on behaviour. A session that edits only `tools/check-spec-tokens.py`, which no kit ships, would read that `epoch` does not apply to it. The verb in fact reports memory-tree as owing a version.

**Fix (the finder's fix was REJECTED; this is the skeptic's corrected fix):**

1. Change the comment at `memory/guides/SESSION-KICKOFF.md@cc128335:78` to "a kit whose shipped or delegate bytes moved since <base>".
2. Change `purpose` in the `kit epoch (shipped bytes move, the version moves)` `[[exempt_leg]]` row of `tools/govkit/registry.toml` the same way. Then render `tools/gate-legs.json` with `python tools/run-gates/leg_factory.py --write`, never by hand.
3. Reword the `point.flow.version` purpose at `tools/runtime/points.toml@abce70cf:43` likewise.
4. Record the `run_minter` comment at `tools/push-main.sh@69a6185a:1924`, which this unit may not edit, in deviation-1 beside the two run-gates texts. Record there any of the others left unchanged.

**Left-shift gate suggestion:** No leg compares these texts with the code, so the checklist class `amendment-leaves-its-other-half-standing` is the home. The question for a reviewer is: when a unit changes what a rule measures, did its author search the tree for the old wording? Here the search is `git grep -n 'shipped bytes'`.

review-shape kind=diff-review round=1 intensity=light at=synth raw=6 confirmed=6 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=4 low=2 agents=7 out-tokens=38390 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/govkit/govkit.py@b2d8e4bc:14775 | medium | medium | confirmed | At head 04aeaa1041, tools/govkit/govkit.py@b2d8e4bc:14775 filters with re.match(r"[ \t]*DELEGATES\+?=", ln), which anchors at the line start. I ran that predicate over a good line plus each cited form. The `[ -f x ] && DELEGATES=...`, `if true; then DELEGATES+=...` and `export DELEGATES=...` forms each count 1 line, so the len(lines) != 1 refusal is skipped and the first line's shorter list returns with an empty why. The indented form counts 2 and is refused. bash would run all of these before the gate's `for _d in $DELEGATES`. This contradicts the docstring ('a list it cannot read is never a shorter one'), the new gate comment ('Any other form is a FAILED line from both') and the spec, which puts a second assignment outside the parse and says an uncovered form is FAILED, 'never a shorter list'. The diff introduced the function. The AC3 arms cover only line-initial second assignments. The real gate file has one plain assignment, so the defect is latent until the list is next edited, and the gate itself still reds, which contains the effect. Fix: the proposed search counts 2 for all four forms and exactly 1 on the real gate file, so nothing regresses there. A non-assignment mention such as an echo of `DELEGATES=` would also be refused, which fails loudly and is the safe direction. | sound | - | class:parser-drops-rows-it-cannot-place |
| 2 | seams | memory/guides/SESSION-KICKOFF.md@cc128335:78 | low | low | confirmed | memory/guides/SESSION-KICKOFF.md@cc128335:78 at head still reads 'a kit whose shipped bytes moved since <base>', while derive_epoch_state now also measures the declared delegates and cmd_epoch's docstring says 'shipped or delegate bytes'. The line was true at the base and this diff made it incomplete. The spec's 'The texts' list does not name it, and deviation-1 names only the run-gates README and run-gates.sh. The `kit epoch` leg's purpose in gate-legs.json has the same gap. This is text only, with no effect on behaviour. Fix: the kickoff comment edit is right, but the leg's purpose is located in tools/gate-legs.json, which leg_factory.py renders from the [[exempt_leg]] row in tools/govkit/registry.toml. The run-gates README says never to hand-edit that manifest, and `leg_factory.py --check` names a leg the file holds differently, so an edit there reds or is overwritten. The proposal also misses the same wording in tools/runtime/points.toml@abce70cf:43 and in the run_minter comment at tools/push-main.sh@69a6185a:1924, a file this unit may not edit. | unsound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 3 | verification | tools/govkit/govkit.py@b2d8e4bc:14773 | medium | medium | confirmed | The six AC3 forms in check_mint_verb all call write_text on gate.sh with decodable text, and check_own_delegates reads the real, readable gate, so no arm reaches the except branch of read_delegates. I ran a scratch fixture with the same dk kit against a mutant whose except branch returns `[], ""`. With gate.sh unlinked, and with gate.sh holding a \xff byte, the mutant printed `epoch: dk · clean · 1.0` and `mint: dk · clean`, both exit 0. The committed code printed FAILED naming tools/dk/gate.sh and exited 1 in all four runs. The mutant behaves the same as the original on the committed forms I ran, so the hard limit that an unreadable list is never clean has no check for this case. The shipped code is correct today, so the effect is contained to a missing arm. Fix: both proposed cases reach the branch through the CLI, give the exact FAILED text the existing assertion looks for, and go red on the mutant for both verbs. Unlinking the shipped gate.sh raises no earlier error. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 4 | verification | tools/govkit/selftest.py@b21ef5c9:1499 | medium | medium | confirmed | The fixture's third word folds to ../out.py, which is tmp/out.py, and check_mint_verb never creates that file, so is_file() alone drops the word. In a scratch copy of the dk fixture, a mutant without the `!= ".."` test gave the same results as the original on the committed form: epoch FAILED for the move, and mint 1.0 -> 1.1. Once out.py existed beside the fixture repo, the mutant's epoch and mint both exited 2 with git's `'../out.py' is outside repository`, while the original was unchanged. So the comment saying the path above the repository is passed over describes a rule no arm can red. The guard itself is correct, and losing it fails loudly rather than reading clean, so the effect is contained. Fix: creating tmp/out.py makes the AC2 epoch and mint results differ from the original under the mutant (exit 2 without the expected lines) and leaves the original's output unchanged. A search of the suite found no other user of an out.py in tmp; the only tmp globs my search found match ESCAPED*. | sound | observed-by-claim-no-arm-discharges | class:fixture-passes-by-finding-nothing |
| 5 | verification | tools/govkit/selftest.py@b21ef5c9:1589 | medium | medium | confirmed | The new arm check_own_delegates (tools/govkit/selftest.py@b21ef5c9:1589) reads tools/memory-tree/check-verdict-epoch.sh directly and again through read_delegates. The `govkit selftest` guard in tools/gate-legs.json, and its source row in tools/govkit/registry.toml, list only check-verdict-epoch.test.sh. Neither the gate nor check-spec-tokens.py is there. check_guard_trips matches an exact path or a directory, so a diff editing only the gate's DELEGATES line does not select the leg. No other check I read catches a dropped spec-token word: the gate's import closure grades only siblings inside the kit directory, and read_delegates accepts any well-formed shorter line. I ran the selftest's own scan_literal_inputs over both sources against this guard. The gate file is outside the guard at head and is not among the base's misses, so this diff introduced it. From source, the suite's last arm, check_selftest_guard_inputs, would therefore also name this path as an input outside the guard whenever the leg runs. The effect is contained to a skipped regression arm. On the fix: it cures the cited reads, but the same scan names four more literal joins outside this guard, all already uncovered at the base: lexicon/kit.toml, runtime/dispatch.js, runtime/harnesses/claude-code.toml and unattended/resume-tick.sh. The fix leaves those standing, and the guard arm would stay red on them. | instance | changed-mode-selection-ignores-doc-reads | gate:govkit selftest |
| 6 | verification | tools/govkit/govkit.py@b2d8e4bc:14774 | low | low | confirmed | The comment and regex in read_delegates (tools/govkit/govkit.py@b2d8e4bc:14773-14774) claim an indented assignment counts. The six AC3 forms in check_mint_verb stage a duplicate and a `+=` at column 0 only, and check_own_delegates reads the real gate line, which is at column 0. I ran the extracted function on a good first line followed by `  DELEGATES="${_kit}x.py"`. The original returned `k/g.sh holds 2 DELEGATES= lines, not one`. The copy with `[ \t]*` removed returned ['side.py'] with an empty why, a shorter list read as whole. No existing arm separates the two. Shipped behaviour is correct today, so this is a missing arm only. On the fix: the proposed f-string renders the right two lines. The original gives FAILED naming the kit and file from both verbs. With the prefix removed, the reader accepts the first line over an empty range, so both verbs read clean and the arm goes red. It is the only leading-whitespace branch in the reader. | sound | - | class:observed-by-claim-no-arm-discharges |
