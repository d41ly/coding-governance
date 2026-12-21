**Serves:** diff-review DEPL-dBlankedReceipt-1 DEPL-dBlankedReceipt-2
**Caused-by:** DEPL-dBlankedReceipt-1

# Closing diff review, round 1: DEPL-dBlankedReceipt-1 and -2, the memory-tree seed rows and the descriptor-key catalog

Tier-2 · 2026-12-14 · on `branch/focused-blackwell-020491` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). Unit 1 (`67592e4be`) changes memory-tree's two seed `[[files]]` rules from the unread `path =` key to `include = [...]`, so they install as `seed`. Unit 2 (`09ecc844e`) adds `DESCRIPTOR_KEYS` and `check_descriptor_keys` to govkit, and wires them into selfcheck arm 3e and the selftest arm `check_descriptor_key_arms`. Every line ref below is pinned to the blob at the reviewed sha `85bb5374`: `govkit.py@47261ce7` and `selftest.py@f4c660b0`.

**Reviewed range:** `2a194c4b1c4945747b380695dcc10ef2b8cd9921...85bb5374cd1702830b50fe35c7d398ffcde9ae9d`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. There is one HIGH item. H1: the gate_leg key sets in `DESCRIPTOR_KEYS` are typed by hand. They are narrower than what leg_factory reads, so arm 3e will refuse supported keys and tell the author to delete them. There is one MEDIUM item. M1: arm 3e's absent-kit skip lets a missing or misspelled reader pass with only a note. The three LOW items are an unarmed `continue`, a comment that overstates the reader check, and a spec verification step with no record. The unit-1 receipt fix itself drew no finding.

## Review shape

Intensity **full** · raw **7** · confirmed **7** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Ids 1, 4 and 6 describe one defect, so they form one item, M1. The other four confirmed findings are one item each. The 7 confirmed findings form **5 items**.

Adjudicated, by item: **0 BLOCKER · 1 HIGH · 1 MEDIUM · 3 LOW** (5 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 1 HIGH · 3 MEDIUM · 3 LOW** (7 findings).

Every finding keeps its binding grade. Id 4 was graded high by its finder and re-graded medium by the skeptic. Medium is its binding grade, and this report keeps it.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 5 judged sound, 2 judged UNSOUND (ids 1 and 3), 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 4, high to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with NO usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 2 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 96 items, acquired from `--for-diff 2a194c4b1c4945747b380695dcc10ef2b8cd9921..85bb5374cd1702830b50fe35c7d398ffcde9ae9d`, each assigned to exactly one of 5 lenses: security 20, correctness 19, seams 19, verification 19, intent 19.
- By design: the caller's byDesign, plus 1 invariant from the checklist's by-design block.
- Refuted findings shown: 0. Same-address pairs shown: 0. Twin flags: none.
- Dispositions: unclassed refuse. 96 class slugs handed. 234 leg names read from `tools/gate-legs.json`.

Every count above is zero where it should be, so this run is complete.

## HIGH

### H1. The gate_leg key sets are re-typed from current usage, so arm 3e refuses keys leg_factory reads (id 3)

- **Where:** `tools/govkit/govkit.py@47261ce7:3920` (`gate_leg.gov.reads` = `base clock history`), `:3921` (`gate_leg.reads` = `base history remote`), and `:3913` (`gate_leg`).
- **What is wrong:** leg_factory admits `READ_CLASSES = ("history", "base", "clock", "remote")` plus `paths` on both the row and `[gate_leg.gov]` (`tools/run-gates/leg_factory.py@718872c3:225`, graded at `:590`-`:609`). `reads.paths` is the supported TOOL-aLoweredFloor-7 feature. Neither `reads` table in `DESCRIPTOR_KEYS` holds the full set. The `gate_leg` table also leaves out `chunk`, `signature`, `impure`, `scope_of` and `level`. These are in `LEG_KEYS` (`tools/run-gates/run-gates.test.sh@f010fc0e:424`) and `KEY_ORDER` (`tools/run-gates/leg_factory.py@718872c3:221`), and `render_rows` copies them onto the manifest row. Nothing joins the two catalogs, so they had already drifted when this one was written.
- **Consequence:** The next leg author to write one of these keys gets a selfcheck red. Examples: `reads = { paths = [...] }` (the spec example at aLoweredFloor-7:115), `reads.clock` on a row, `reads.remote` under `[gate_leg.gov]`, or `chunk` on a row. The red says "undeclared key ... nothing reads its value ... remove it", and that is false. An author who follows it and removes a read class takes an input out of the runner's cache key, so the leg can be reused stale. Gov is green today only because no row uses these keys yet: no `kit.toml` contains `paths =`.
- **Fix (the skeptic judged the finder's fix UNSOUND, so this is the skeptic's corrected fix):** Build the `gate_leg` and `gate_leg.gov` key sets from leg_factory's `KEY_ORDER`/`LEG_KEYS`. Add `gov` (row only), `unguarded_why` (row only; `tools/run-gates/leg_factory.py@718872c3:652` reads it), and govkit's own `history_depth`, `red_after_land` and `precommit`. Build both `reads` tables from `READ_CLASSES + ("paths",)`. If govkit cannot import leg_factory, add a selftest join that asserts `DESCRIPTOR_KEYS['gate_leg*']` is a superset of those sets.
- **Left-shift gate:** Add that join as an arm of the `govkit selftest` leg. The arm goes red when any reader's own key catalog (`LEG_KEYS`, `READ_CLASSES`, `STEP_KEYS`, `OUTCOME_PROBE_KEYS`) holds a key that `DESCRIPTOR_KEYS` does not declare for its table. Add a staged break that plants `reads = { paths = [...] }` on a gov-copy row, and expect both leg_factory and arm 3e to accept it.

## MEDIUM

### M1. Arm 3e's absent-kit skip passes a missing or misspelled reader with only a note (ids 1, 4, 6)

- **Where:** `tools/govkit/govkit.py@47261ce7:1890`-`1891`: `kit = rel.split("/", 1)[0]`, then `if not (root / (f"{troot}/{kit}" if troot else kit)).exists(): ... continue`.
- **What is wrong:** The skip treats "the first path segment below the tool root is missing" as "this reader's kit is absent from this tree". Two kinds of reader satisfy that test without being in an absent kit:
  - A reader file directly under the tool root (ids 1 and 6). For `{prefix}/check-kit-placeholders.py`, cited at `:3895` and `:3911` for `adopt.why_no_adopter` and `files.placeholders`, `kit` is the file name. The absent-kit test is then the reader's own existence test. If that file is deleted or renamed, it goes into `ungraded`, and the "does not exist" finding is never reached.
  - A misspelled kit segment (id 4), such as `{prefix}/run-gate/leg_factory.py` or `{prefix}/loops/factories.py`. This takes the same branch even over gov's full tree, where every real kit is present.

  Selfcheck (`:2133`-`:2139`) fails only on `_dk_found` and only notes the ungraded list. Nothing asserts that list is empty over gov. The selftest LIVENESS call (`tools/govkit/selftest.py@f4c660b0:1963`-`1965`) passes no list. The AC5 break cites `{prefix}/govkit/no-such-reader.py`, which keeps the govkit directory, so it never reaches the skip. Deviation 5 accepted the skip for absent kit directories in scratch govs. Neither case here is an absent kit directory, so it does not cover them. Spec S4 says a missing cited reader is a finding.
- **Consequence:** Arm 3e reports a key as covered when its cited reader does not exist. The only trace is an ungraded path in the 3e note, which contradicts the spec's "over gov the list is empty". `WIRE-INTO-PROJECT.md` tells kit authors to declare each new key with its reader, and a wrong reader path is the likeliest mistake at that step. Id 6's probe set both top-level citations to `{prefix}/check-kit-placeholderz.py` in process. It printed `findings: []` and `ungraded: ['tools/check-kit-placeholderz.py']`. All three findings are graded medium because the skipped path is still printed and the trigger is narrow.
- **Fix:** The skeptics judged the fixes of ids 4 and 6 sound. They judged the fix of id 1 UNSOUND and gave a corrected fix. Together they give one cure for the item:
  - Skip a reader only when its kit is a known kit missing from this tree, for example when the registry selfcheck loads has no entry whose home is that kit directory (id 4, sound).
  - Grade every other reader, so a misspelled segment, or a missing file at the tool root, gives "does not exist". A reader is at the tool root when `'/' not in rel` (id 6, sound).
  - Never skip a reader as absent-kit when a descriptor walked in `descs` carries the key it is cited for. Report it as "does not exist". Keep the ungraded skip only for readers that no walked descriptor needs (id 1, the skeptic's corrected fix).
  - In `check_descriptor_key_arms`, pass a list to the `GOV_ROOT` call and assert that it comes back empty (id 4).
  - Add staged breaks. One sets `DESCRIPTOR_KEYS['adopt']['argv']` to `{prefix}/no-such-kit/x.py`. One deletes or renames `tools/check-kit-placeholders.py` in a gov copy. Each break expects a "does not exist" finding that names the reader, with the reader not counted as ungraded.
- **Left-shift gate:** Put the empty-ungraded assertion over gov in the `govkit selfcheck` leg as a red, not a note. Put both staged breaks in the `govkit selftest` leg, so any widening of the skip goes red.

## LOW

### L1. The "an undeclared key's value is not walked" `continue` has no arm that reaches it (id 2)

- **Where:** `tools/govkit/govkit.py@47261ce7:1871` (the `continue`), and `tools/govkit/selftest.py@f4c660b0:1988` and `:2030` (the planted breaks).
- **What is wrong:** Every undeclared key that `check_descriptor_key_arms` plants is a scalar: `["gaurd"] = 1`, and `gaurd = 1` in the gov-copy `[adopt]` arm. With a scalar value, nothing below the `continue` nests anything. Deleting the `continue` leaves every arm green.
- **Consequence:** The spec's "one typo reports once" property is observed nothing. It is the design bullet "An undeclared key is a finding and its value is not walked", repeated in the docstring at `:1843`-`1844`. Gov's own tree does not reach this path: 30 descriptors and 3518 occurrences were graded with no findings. Behaviour is correct today, so this is low.
- **Fix (judged SOUND by the skeptic):** Add one arm that plants an undeclared key whose value is a table of two or more keys, for example `d2["gaurd"] = {"argv": [], "why": "x"}`. Assert exactly one finding, naming `undeclared key 'gaurd'`. The build observes this arm red with the `continue` removed, giving three findings instead of one.
- **Left-shift gate:** The `harness arms (fail branches armed or pinned)` leg should list this `continue` as a fail branch, so a refusal branch with no arm is caught when it is written.

### L2. The DESCRIPTOR_KEYS comment claims each key is found in its reader, but keys built from tuples are found in their own declaration (id 5)

- **Where:** `tools/govkit/govkit.py@47261ce7:3875`-`3878`.
- **What is wrong:** The comment says keys are spelled bare so that the reader check finds each key quoted in its reader, never in the declaration. That is false for three tables built from a quoted tuple: `outcome.probe` (`tuple(OUTCOME_PROBE_KEYS)`, `:3936`), `fork` (`FORK_RULE_KEYS`, `:3910`) and `upgrade` (`upgrade_steps.STEP_KEYS`, `:3943`). In govkit.py, `'must_exist'` and `'must_not_exist'` appear in quotes only at `:3862`, the `OUTCOME_PROBE_KEYS` declaration. Every `STEP_KEYS` key appears in quotes only at `tools/govkit/upgrade_steps.py@5a4cdd83:177`, its declaration.
- **Consequence:** For these keys, the quoted-spelling test is satisfied by the declaration alone and cannot fail. The readers do read the keys today, by looping over the tuple, so no behaviour is wrong. But the comment tells the next author a guarantee holds that does not.
- **Fix (judged SOUND by the skeptic):** Correct the comment: keys built from tuples are satisfied by their own constant and graded only by the descriptor walk. Or exclude the line of a key's own declaring constant when grading quoted spellings, so the check needs a read outside the declaration. If the floor stays as it is, add these keys to the spec's "What the arm does not check".
- **Left-shift gate:** Have the `govkit selftest` leg stage a break that removes `must_exist` from `classify_outcome`'s read path and expect arm 3e red. Until the check excludes the declaring line, record the gap as a checklist entry.

### L3. The spec's UNVERIFIED "writers of descriptor keys" grep was never recorded before the spec closed (id 7)

- **Where:** `memory/builds/dBlankedReceipt/spec/2026-12-14-spec-DEPL-dBlankedReceipt-2.md@85bb5374:284`.
- **What is wrong:** Spec 2 §4 "Writers of descriptor keys" marks as UNVERIFIED that no tool other than `tools/loop/factories.py#write_hook` writes a descriptor key. It says the builder greps `tools/` for writers of `kit.toml` before closing. The spec now reads `Status: CLOSED rev-3`. No record under `memory/builds/dBlankedReceipt/` holds that grep or its result. That covers the 2-1 acceptance ledger and deviations 2 to 6. The only `kit.toml` greps on record are unit 1's AC1 and AC2.
- **Consequence:** A unit closed with a verification step it owed and no record of it. If some tool writes a key that `DESCRIPTOR_KEYS` does not declare, arm 3e refuses that tool's output, and nothing shows that this was checked. The arm's behaviour is unchanged, so this is low.
- **Fix (judged SOUND by the skeptic):** Run the grep the spec names over `tools/` for code that writes `kit.toml`. Candidates seen during review are `tools/loop/factories.py@e6ea8237:845` and `tools/memory-tree/gen_build_index.py@a5a8adc4:7167`. Record the command and its result in the unit's acceptance ledger, or reopen the spec's UNVERIFIED line as an open item.
- **Left-shift gate:** The `spec tokens (the pass's own spec)` or `memory hygiene (the pass checks)` leg could refuse a CLOSED spec whose UNVERIFIED lines have no discharging ledger entry. Where that does not fit, add a checklist entry.

review-shape kind=diff-review round=1 intensity=full at=synth raw=7 confirmed=7 refuted=0 merged=0 unverified=0 blocker=0 high=1 medium=3 low=3 agents=10 out-tokens=67474 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/govkit/govkit.py@47261ce7:1891 | medium | medium | confirmed | I read tools/govkit/govkit.py lines 1886-1893. The reader "{prefix}/check-kit-placeholders.py" (cited at lines 3895 and 3911) resolves to tools/check-kit-placeholders.py, so rel is 'check-kit-placeholders.py' and kit = rel.split('/',1)[0] is the file name itself. The absent-kit test `(root / f"{troot}/{kit}").exists()` is therefore the reader's own existence test. If that file is deleted or renamed, its path goes into `ungraded` and the loop continues. Selfcheck (line 2134 onward) fails only on _dk_found and prints the ungraded list as a note, so arm 3e stays green while it counts adopt.why_no_adopter and files.placeholders as covered. This is new code in this diff. Deviation 5 covers a reader whose kit directory is absent, and here no kit directory exists at all, so it does not cover this case. Graded medium: removing a top-level reader is a narrow path and other gates would probably notice it, so the effect is contained. | unsound | fallback-fabricates-the-passing-value | class:fallback-fabricates-the-passing-value |
| 2 | correctness | tools/govkit/govkit.py@47261ce7:1871 | low | low | confirmed | I read govkit.py lines 1866-1876 and selftest.py lines 1954-2040. Every planted undeclared key is a scalar: `read_first_table(d2, parts)["gaurd"] = 1` at selftest line 1988, and `gaurd = 1` at line 2030. With a scalar value, the code after the `continue` only computes `sub` and nests nothing, so deleting the `continue` leaves every arm green. The 'one typo reports once' property in the docstring (lines 1843-1844) is never observed. The current behaviour is correct, though; this is an unpinned branch with no wrong result today, so it is graded low. | sound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 3 | seams | tools/govkit/govkit.py@47261ce7:3920 | high | high | confirmed | Confirmed. tools/govkit/govkit.py@47261ce7:3920 sets gate_leg.gov.reads to 'base clock history' and :3921 sets gate_leg.reads to 'base history remote'. tools/run-gates/leg_factory.py@718872c3:225 has READ_CLASSES=(history, base, clock, remote), and :590-:609 grade BOTH 'its row' and '[gate_leg.gov]' against READ_CLASSES plus 'paths', with reads.paths handled as a supported member. gate_leg (:3913) leaves out chunk, signature, impure, scope_of and level. These are in LEG_KEYS (tools/run-gates/run-gates.test.sh@f010fc0e:424) and in KEY_ORDER (tools/run-gates/leg_factory.py@718872c3:221), and render_rows copies them onto the row. check_descriptor_keys (:1866) refuses any key not in the declared set, with the message 'nothing reads its value ... remove it', which is false for these keys. Gov is green only because no row uses them yet: grep finds no 'paths =' in any kit.toml. This is a false red, not a false pass. But its message misleads the next leg author into removing a read class the runner keys on, so it is high. | unsound | - | class:two-readers-of-one-config-one-re-derived |
| 4 | verification | tools/govkit/govkit.py@47261ce7:1891 | high | medium | confirmed | Confirmed. tools/govkit/govkit.py@47261ce7:1891 skips a reader whenever the first path segment of its kit is missing under the tree root. A misspelled segment such as '{prefix}/run-gate/...' takes the same branch, so it is never reported as 'does not exist'. Selfcheck (:2133-:2139) only notes the ungraded list, and nothing asserts it is empty. The selftest LIVENESS call (tools/govkit/selftest.py@f4c660b0:1963) passes no list, and the AC5 break uses '{prefix}/govkit/no-such-reader.py', which keeps the govkit directory and so never reaches the skip. Deviation 5 accepts the skip for absent kits and says gov's list is empty, but nothing enforces that, so a typo in a reader path passes. The skipped path is still printed in the note, so the effect is contained: medium. | sound | - | class:fallback-fabricates-the-passing-value |
| 5 | verification | tools/govkit/govkit.py@47261ce7:3875 | low | low | confirmed | The comment at tools/govkit/govkit.py@47261ce7:3875-3878 does say keys are spelled bare so the reader check finds each key quoted in its READER and never in this declaration. The rows for outcome.probe (tuple(OUTCOME_PROBE_KEYS), line 3936), fork (FORK_RULE_KEYS, line 3910) and upgrade (upgrade_steps.STEP_KEYS, line 3943) reuse the quoted tuples. I re-ran the grep: 'must_exist' and 'must_not_exist' appear in quotes in govkit.py only at line 3862, the OUTCOME_PROBE_KEYS declaration. Every STEP_KEYS key appears in quotes only at tools/govkit/upgrade_steps.py@5a4cdd83:177, its declaration. Those readers really do read the keys, by looping over the tuple (classify_outcome, and tools/govkit/upgrade_steps.py@5a4cdd83:949). Even so, the quoted-spelling test for these keys is satisfied by the declaration alone and can never fail. The comment overstates the guarantee. No behaviour is wrong today, so the effect is on comments and on the next author: low. | sound | - | new:reader-check-satisfied-by-its-own-declaration |
| 6 | intent | tools/govkit/govkit.py@47261ce7:1890 | medium | medium | confirmed | At tools/govkit/govkit.py@47261ce7:1888-1894, rel = path minus the tool root, and kit = rel.split('/',1)[0]. For '{prefix}/check-kit-placeholders.py' (lines 3895 and 3911, the readers of why_no_adopter and placeholders), rel is the filename, so kit is the file itself. If that file is missing, root/tools/check-kit-placeholders.py does not exist, so the path is added to ungraded and skipped with `continue`. The 'does not exist' finding is never reached. The caller (lines 2134-2139) only r.note()s the ungraded list, so selfcheck stays green. Deviation 5 covers absent kit DIRECTORIES in scratch govs. A top-level reader file is not a kit directory, so this case is outside it, and spec S4 says a missing cited reader is a finding. The path is narrow (that one file would have to be renamed or deleted) and the effect is contained to a stale citation reported as a note. Severity: medium. | sound | - | class:fallback-fabricates-the-passing-value |
| 7 | intent | memory/builds/dBlankedReceipt/spec/2026-12-14-spec-DEPL-dBlankedReceipt-2.md:284 | low | low | confirmed | Spec 2 line 284 says the builder will grep tools/ for writers of kit.toml before closing. The spec header now reads Status: CLOSED rev-3. I searched every record under memory/builds/dBlankedReceipt/build/ (the 2-1 acceptance ledger and deviations 2 to 6) and none mentions that grep or a writers-of-kit.toml check. The only kit.toml greps on record are unit 1's AC1 and AC2. So a step the spec owed has no record. The effect is contained: it is a gap in the records, and the arm's behaviour does not change. That makes it low. | sound | - | new:unverified-spec-step-closed-without-record |
