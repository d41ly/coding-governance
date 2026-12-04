**Serves:** diff-review TOOL-dUnclaimedCitation-1
**Caused-by:** TOOL-dUnclaimedCitation-1

# Tier-2 diff review, round 1 — check 13 reads a foreign-slug anchor in a prompts record as a citation

*2026-12-03. The cumulative diff landing on main, reviewed by five finder lenses (gov-reviewer), three skeptic batches (gov-skeptic) and one synthesis (gov-synthesizer). Round 1.*

Range: d44a3aa4684ee39b4550a9a9903baacebab42eec...ec543e4b98538699daedb0317640b0f529cf1ee3

## Verdict: CLEAN WITH FIXES

No blocker and no high. Four items hold the six confirmed findings: two medium and two low by item, three medium and three low by raw confirmed finding. Each item has a fix that a skeptic judged sound or, for one item, a class-level fix.

The lenses had no spec or context: neither `specs` nor `context` was supplied, so they read only the range's commit messages for intent.

## Review shape

Intensity full, raw 6, confirmed 6, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 4 items, of which 0 blocker, 0 high, 2 medium and 2 low.
Adjudicated tally by raw confirmed finding: 6 findings, of which 0 blocker, 0 high, 3 medium and 3 low.
Merges: findings 4 and 6 are one defect, and findings 3 and 5 are one defect. Each finding is counted once.
Every finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 3/3 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 5 judged sound, 0 judged UNSOUND, 1 judged INSTANCE-ONLY (curing the cited instance and leaving its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.
- Checklist: 37 items, acquired by the harness from `--for-diff d44a3aa46..HEAD`, each assigned to one lens: security 8, correctness 8, seams 7, verification 7, intent 7.
- By design: none supplied (no caller byDesign, and a block of 0).
- Refuted findings shown: 0. Same-address pairs shown: 0. No twin flags.
- Every count above that should be zero is zero, so the run is complete.
- The correctness lens returned zero findings over its 8 checklist items. That lens returned, so its zero is a real reading of the diff and not a gap.

## Items

### 1. MEDIUM — the `claims` column is admitted on any registry row, so a valid-looking edit switches check 13 off for that kind (finding 1)

- **Where:** tools/memory-tree/record_kinds.py@8dcb6bc1:467 (`check_row`), and tools/memory-tree/record_kinds.py@8dcb6bc1:411 (`read_own_slug_homes`).
- **What is wrong:** `check_row` checks only the value of `claims` (`row["claims"] != OWN_SLUG`). It never checks which row carries the value. Spec §3 (Non-goals) says no `claims` value goes on the `spec`, `research` or typed `build/` rows, and no code enforces that. `read_own_slug_homes` returns the home glob of every row with `claims = "own-slug"`, whatever its kind, and `corpus_ids.walk` takes its own-slug homes from that list.
- **Consequence:** Suppose `claims = "own-slug"` is added to the `spec` row (home `memory/builds/*/spec/*.md`) or to any row with a broad home. `record_kinds.py --check` stays green. Check 13 then stops crediting foreign-slug anchors in those records to `def_builds`. A build that mints an id under another build's slug in its spec no longer reads as a collision. There were 18 such anchors in spec/ at BASE, and the spec says they stay graded. The record-kinds leg passes the registry while check 13 checks less than it claims to.
- **Grade:** medium (binding). It needs a deliberate edit to a hand-maintained registry, and that edit is itself reviewable.
- **Fix (judged SOUND by the skeptic):** Deny by default. Admit `claims` only on the kinds where a foreign anchor is a citation. That can be a constant `CLAIMS_KINDS = ("log",)`, or a check that every home glob of the row sits under `memory/builds/*/prompts/`. `check_row` reds `claims` on any other row, with one line naming the row. Add a record-kinds plant, e.g. `claims-on-spec`, that sets `claims = "own-slug"` on the fixture's `spec` row, and see it red before the fix lands.
- **Left-shift gate:** the `record-kinds` leg gains the `claims-on-spec` plant. That plant is the gate for any later column whose value is graded but whose row is not.

### 2. MEDIUM — the AC6 no-registry and unreadable-registry arms have never been seen red, and the ledger files probe readings as self-test reds (findings 4, 6)

- **Where:** tools/memory-tree/corpus_ids.py@60e615d8:1520 (the arms at :1519-1526) and the early returns at tools/memory-tree/corpus_ids.py@60e615d8:438 and :440-441. Also memory/builds/dUnclaimedCitation/spec/2026-12-03-spec-TOOL-dUnclaimedCitation-1.md@73428a11:367 (the AC6 `New arm:` line) and memory/builds/dUnclaimedCitation/build/2026-12-03-build-TOOL-dUnclaimedCitation-1-1-acceptance-ledger.md@0377067b:52 (seen-red lines at :49-53, and the prose at :45-47).
- **What is wrong:**
  - The spec says the no-column, no-registry and unreadable arms are all "staged red by reading an absent `claims` as `own-slug`". That break only acts on a row the registry returned.
  - With no registry, `read_claim_homes` returns `([], None)`. With a registry that does not parse, it returns `([], note)`. Both returns come before `read_own_slug_homes` is called, so neither path reads a row.
  - The declared break therefore reaches only the no-column arm.
  - The ledger records a seen-red for the no-column arm under the declared break. It records the unreadable "says so once" note arm under a different break (the note dropped).
  - Three arms have no seen-red at all: the no-registry foreign arm, its "says nothing about the registry" (NONE) arm, and the unreadable foreign arm.
  - Every ledger line is filed under the `corpus-ids selftest` leg. The ledger's own prose says the suites did not run and that every red was read through scratch probe P1. P1 filters notes with its own predicate (`record-kinds.toml`), not the arms' `read_cite_notes` filter, so no `arm(...)` literal was ever observed red.
- **Consequence:** The real failure these arms guard against is a fallback that supplies default `own-slug` homes when the registry is absent or unreadable. Nothing has shown the arms catch it. The AC6 "gate never seen red" obligation reads as met for arms and for a break that cannot show it. The AC6 entry's OWED clause softens this but does not name these arms.
- **Grade:** medium for both findings (binding). The guarded paths are trivial early returns, and the effect stays within the build's records and its verification obligation.
- **Fix (judged SOUND by the skeptic, for both findings):**
  - Correct the spec's AC6 `New arm:` line so each arm has a break that can reach it:
    - no-column: absent `claims` read as `own-slug`.
    - no-registry: stage `read_claim_homes` returning `['memory/builds/*/prompts/*.md']` on the `rows is None` path. The foreign arm should then read PRESENT→ABSENT.
    - unreadable: stage the same return on the `except` path.
    - "says nothing": stage `if not rows: return [], 'corpus_ids: check 13 reads every anchor …'`. The arm should then read `1 · …` instead of NONE.
    - The notes arms can also be staged by dropping or doubling `claim_note`.
  - Have the main loop run `python3 tools/memory-tree/corpus_ids.py --selftest` under each staged break, in a scratch worktree, and record which named `arm(...)` line goes red.
  - Relabel the ledger: a P1 observation is a probe reading, not a `corpus-ids selftest` seen-red. The no-registry arms stay OWED until observed.
  - Otherwise, state in the spec that these arms are regression pins with no seen-red.
- **Left-shift gate:** a seen-red ledger line that names a leg should carry the arm label it observed. A records check should red a `seen-red — <leg>` line whose arm label does not appear among that leg's `arm(...)` literals, and a line whose evidence names a probe instead of the leg.

### 3. LOW — the unreadable-registry note is keyed as a check 13-16 offender, with the parser's position text in the key (finding 2)

- **Where:** tools/memory-tree/corpus_ids.py@60e615d8:438 (the note is built). It is appended to notes at :641 and printed as `HYGIENE <note>` by `--check`. It is keyed by `add_offender_keys 13-16` in check-memory-hygiene.sh (:3510, awk filter at :425).
- **What is wrong:** The new note `corpus_ids: check 13 reads every anchor as its build folder's claim — record-kinds.toml does not parse: <TOMLDecodeError text>` is meant to be non-gating. It does not open with `advisory `, and the awk filter skips only lines that do.
- **Consequence:** An unparseable registry makes every anchor claim again, so check 13 reds on the real tree (78 collisions at d44a3aa46, per AC4). In `--offenders` mode the bar's offender set then also holds this note as a key. The key includes the parser's line and column text, so it moves whenever the registry text moves. Red attribution between two trees then sees a "new" offender that is really a note. The effect is contained: the leg is already red, and the record-kinds leg reds the same registry.
- **Grade:** low (binding).
- **Fix (judged INSTANCE-ONLY by the skeptic; the class-level fix is the fix):**
  - Make every non-gating walk note opt out of offender keying, not just this one. That covers both this registry note and the existing unarmed-asks note at :640 (`corpus_ids: check 13 skipped N ask row(s)`), which predates this diff and is keyed the same way.
  - Either prefix both notes with `advisory `, or prefix every entry of `w["notes"]` where `--check` prints them, skipping notes that already carry it.
  - Update the self-test arm whose expected text is `1 · corpus_ids: check 13 reads every anchor`, and any note text quoted in HYGIENE.md.
  - Add an `--offenders` arm that checks no 13-16 key contains either note.
  - The finder's own proposal fixes only the cited note: prefix it `advisory ` or leave the TOML exception text out of it.
- **Left-shift gate:** the `--offenders` self-test arm above, run on the unreadable-registry fixture. Generalised, every `HYGIENE` line a walk prints is either an offender line or an `advisory ` line, and a memory-hygiene self-test arm reds any note that is neither.

### 4. LOW — the new `claims` column is missing from both of the kit's descriptions of the registry's columns (findings 3, 5)

- **Where:**
  - tools/memory-tree/README.md@1da5c218:304 (the admitted-columns sentence at :304-306).
  - tools/memory-tree/record_kinds.py@8dcb6bc1:22 (the module docstring at :20-23).
  - Both still list only `root`, `sections`, `cardinality` and `unarmed`, while tools/memory-tree/record_kinds.py@8dcb6bc1:187 sets `LATER_COLUMNS = ("root", "sections", "cardinality", "unarmed", "claims")`.
- **What is wrong:** The diff added `claims` to `LATER_COLUMNS` and to the registry header comment. It touched neither the kit README nor the module docstring.
- **Consequence:** An adopter, or the next change, that reads either description will not learn that `claims = "own-slug"` exists or what it does to check 13. Behaviour is unchanged.
- **Grade:** low for both findings (binding).
- **Fix (judged SOUND by the skeptic, for both findings):**
  - README: add `claims` to the admitted-columns sentence. It takes one value, `own-slug`, and memory-hygiene check 13 reads it. An absent `claims` means every anchor claims.
  - Docstring: change line 22 to "`root`, `sections`, `cardinality`, `unarmed` and `claims` are admitted for the units that add them". Add one clause naming `claims`'s one value `own-slug` (TOOL-dUnclaimedCitation-1).
  - Better still, generate both lists from `LATER_COLUMNS`.
- **Left-shift gate:** a parity check in the record-kinds self-test that every `LATER_COLUMNS` name appears in the README paragraph and in the module docstring.

review-shape kind=diff-review round=1 intensity=full at=synth raw=6 confirmed=6 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=3 low=3 agents=9 out-tokens=59660 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/memory-tree/record_kinds.py@0c56370f:467 | medium | medium | confirmed | Confirmed by reading the code. tools/memory-tree/record_kinds.py@8dcb6bc1:467 checks only `row["claims"] != OWN_SLUG`. Nothing in check_row looks at the row's name or home before it accepts `claims`. read_own_slug_homes (:411-416) returns the home globs of every row whose claims is own-slug, whatever kind that row is, and corpus_ids.walk takes `own_slug` from those globs. So adding `claims = "own-slug"` to the spec row passes `--check` green, and from then on foreign-slug anchors in spec/ records stop counting toward def_builds. The spec's own non-goal (§3: "No `claims` value goes on the `spec`, `research` or typed `build/` rows") is not enforced by any code, and the diff introduced both the column and its reader. Medium rather than blocker: it only happens if someone deliberately edits a hand-maintained registry, and that edit would itself show up in review. Still, once made, the record-kinds leg would pass the registry while check 13 silently grades less. | sound | policy-value-with-no-route | gate:record-kinds |
| 2 | seams | tools/memory-tree/corpus_ids.py@f197d2d4:438 | low | low | confirmed | Confirmed. read_claim_homes (tools/memory-tree/corpus_ids.py@60e615d8:438) returns the note `corpus_ids: check 13 reads every anchor as its build folder's claim — {e}`, where e is `record-kinds.toml does not parse: <TOMLDecodeError text>` (tools/memory-tree/record_kinds.py@8dcb6bc1:363). walk appends it to notes at :641, and `--check` (:2061-2066) prints every note as `HYGIENE <note>`. tools/memory-tree/check-memory-hygiene.sh@8d76a243:3510 passes the whole capture to add_offender_keys 13-16 whenever the leg is red, and that awk (:425) drops only lines that open `HYGIENE advisory `. So this note becomes an offender key that carries the parser's position text. Graded low: it only happens when the leg is already red, the record-kinds leg reds the same registry, and the only cost is a noisy, unstable key in red attribution. The class predates this diff: the unarmed-asks note at :640 (`corpus_ids: check 13 skipped N ask row(s)`) also has no `advisory ` prefix and is keyed the same way, but the instance cited here is new in this diff. | instance | - | new:non-gating-note-keyed-as-an-offender |
| 3 | seams | tools/memory-tree/record_kinds.py@0c56370f:187 | low | low | confirmed | At ec543e4b9, tools/memory-tree/README.md:304-306 lists the admitted later columns as `root`, `sections`, `cardinality` and `unarmed`. Grepping that file for `claims` turns up only the claim-ref lines (378, 458), never the column. Meanwhile tools/memory-tree/record_kinds.py@8dcb6bc1:187 sets LATER_COLUMNS = ("root", "sections", "cardinality", "unarmed", "claims"), and the diff's --stat shows the kit README was not touched, so this diff introduced the drift. It is a documentation gap only and changes no behaviour, so it is low. | sound | - | class:a-folded-field-leaves-its-row-shape-docs-behind |
| 4 | verification | tools/memory-tree/corpus_ids.py@f197d2d4:1520 | medium | medium | confirmed | In corpus_ids.py, read_claim_homes returns `[], <note>` on RecordKindsError and `[], None` when `not rows`. Neither path reads a row, so the declared AC6 break (spec line 367: 'reading an absent `claims` as `own-slug`') only reaches the no-column arm. The acceptance ledger matches this. Line 52 records a seen-red for the no-column arm only. Line 53 records the unreadable arm through a different break (the note dropped), which covers only the '...and says so once' note arm. The ledger has no seen-red for the no-registry foreign arm, the '...says nothing' NONE arm or the unreadable foreign arm. Ledger line 45 confirms every red was observed through probe P1, not through the selftest's arm() literals at tools/memory-tree/corpus_ids.py@60e615d8:1519-1526. These are real unobserved arms, but the guarded paths are trivial early returns, so the effect is contained: medium. | sound | - | class:observed-by-claim-no-arm-discharges |
| 5 | verification | tools/memory-tree/record_kinds.py@0c56370f:22 | low | low | confirmed | Lines 22-23 of tools/memory-tree/record_kinds.py at the head still say '`root`, `sections`, `cardinality` and `unarmed` are admitted for the units that add them'. Line 187 now reads LATER_COLUMNS = ("root", "sections", "cardinality", "unarmed", "claims"), and the comment at line 185 names TOOL-dUnclaimedCitation-1's `claims`. The diff added the column but left the docstring's list behind. Only the prose is stale: check_row behaves correctly, so the consequence is cosmetic and could mislead a reader. | sound | a-folded-field-leaves-its-row-shape-docs-behind | class:a-folded-field-leaves-its-row-shape-docs-behind |
| 6 | intent | memory/builds/dUnclaimedCitation/build/2026-12-03-build-TOOL-dUnclaimedCitation-1-1-acceptance-ledger.md:52 | medium | medium | confirmed | Spec line 367 says the AC6 no-column, no-registry and unreadable arms are all 'staged red by reading an absent `claims` as `own-slug`'. In the diff, read_claim_homes returns `([], note)` when RecordKindsError is raised, and `([], None)` when there are no rows (a missing registry), before read_own_slug_homes is called. So that break can only red the no-column arm, as the finding says. The ledger's seen-red lines cover the no-column arm under that break and the unreadable arm under a different break ('the note dropped'). There is no seen-red line for the no-registry arm or its 'says nothing' notes arm. Every line is labeled `corpus-ids selftest`, but the ledger's own prose says the suites did not run and that each red was read through probe P1. The AC6 entry still carries an OWED clause, which softens the 'reads as met' claim. Even so, the spec names a break that cannot red two of its arms, and the seen-red record is mislabeled. All of this is new in this diff. The effect is contained to the build's records and its verification obligation, so medium. | sound | criterion-asserts-what-its-own-command-cannot-show | class:criterion-asserts-what-its-own-command-cannot-show |
