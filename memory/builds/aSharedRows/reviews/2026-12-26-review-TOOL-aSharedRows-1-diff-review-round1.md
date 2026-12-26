**Serves:** diff-review TOOL-aSharedRows-1
**Caused-by:** TOOL-aSharedRows-1

# aSharedRows — Tier-2 closing diff review, round 1

*2026-12-26. Subject: the cumulative diff landing on main, three commits of one unit, TOOL-aSharedRows-1, which stores
each set of tag-index rows once and lets a build that adds an extractor version collect the dead ones. Roles: finders
gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `141c5bbce80accfa1be8789efe17e749dbbaa7cd...0fb9c53739ccf79efb56e8d6e4ad7902d04bbaa1`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or HIGH.
The seven confirmed findings describe four defects: three MEDIUM and one LOW.
One of them is a behaviour defect: a sibling worktree's mis-shaped registry can end another worktree's command in a
traceback (item 1).
Two are missing regression checks over code that is correct as shipped (items 2 and 3).
The last is a help-page passage that lost its antecedent (item 4).
No confirmed finding shows a wrong row being served.

## Review shape

Intensity full, raw 7, confirmed 7, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

The adjudicated tally, both ways:

| counted by | BLOCKER | HIGH | MEDIUM | LOW | total |
|---|---|---|---|---|---|
| item | 0 | 0 | 3 | 1 | 4 |
| raw confirmed finding | 0 | 0 | 3 | 4 | 7 |

Every finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 died. Skeptic batches: 4/4 returned, 0 died.
- Verdicts: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted, 0 duplicate
  refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 7 judged sound, 0 unsound, 0 instance-only, 0 with none proposed, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 0 re-graded by the skeptic.
- Unverified findings: 0 answered uncertain, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: NEITHER `specs` nor `context` was supplied to this run.
- Checklist: 35 items, acquired by the harness from `--for-diff 141c5bbce80accfa1be8789efe17e749dbbaa7cd..HEAD`, each
  assigned to exactly one of 5 lenses: security 7, correctness 7, seams 7, verification 7, intent 7.
- By design: none supplied, no caller `byDesign` and a block of 0.
- Refuted findings shown: 0. Same-address pairs shown: 0. So there is no twin to flag.
- Dispositions: `unclassed` is refuse, with 35 class slugs handed from the checklist and 260 leg names read from
  `tools/gate-legs.json`.

## Findings

### 1. MEDIUM — a sibling worktree's mis-shaped registry ends an ordinary build in a traceback

**Findings:** 6 (MEDIUM), 1 (LOW)

**Where:** `tools/playbook/tag_index.py@0fb9c537:1139` · `tools/playbook/tag_index.py@0fb9c537:1309` ·
`tools/playbook/tag_index.py@0fb9c537:204`

**What is wrong.** A build that adds an extractor version now reads every live worktree's `namespaces.toml` to learn
which stored versions are dead. The stated rule is that a worktree that cannot be read costs one stderr line and never
the build. `read_namespaces` calls `row.get` on each entry without checking that the entry is a table. A registry that
is valid TOML of the wrong shape therefore raises an exception that nothing on the path catches:

- `[namespace]` typed for `[[namespace]]`, or `namespace = ["x"]`, raises `AttributeError`.
- `namespace = 5` raises `TypeError`.

`read_live_versions` converts only `TagError`, `OSError` and `UnicodeDecodeError`. `build_index` catches only
`TagError`. The callers in `gov_tag.py` and `record_find.py` catch neither type.

**Consequence.** One worktree with a half-edited registry makes a `gov_tag.py` or `record_find.py` command in another
worktree exit 1 with a traceback instead of its answer. No `collected nothing` line names the culprit, and a caller can
read exit 1 as a red check. The effect is contained, because the index write has already committed and a re-run answers.
The dead versions then stay until another version is added or `--gc` runs, and `--gc` hits the same traceback. The
parser is older than this diff, but before it only an explicit `--gc` read sibling registries.

**Fix (judged SOUND by a skeptic, for both findings).** In `read_namespaces`, raise `TagError` when `namespace` is not a
list or when a row is not a table. That covers `--gc` and every other caller. When writing it, test the parsed value
before the `or []` fallback on line 199, so that a falsy value that is not a list is refused too.

**Left-shift gate.** Add a step to the `dead-on-build` plant, which the `tags bundle selftest` leg runs. Its third
worktree's registry reads `[namespace]` with `ns = "x"`, then `namespace = ["x"]`. Expect one `collected nothing` line
naming that worktree, and a build that still answers. Today step 4 covers only a missing registry. See the step red
before the fix.

**Disposition:** `class:one-raising-case-ends-the-whole-run`

### 2. MEDIUM — no check fails if the version predicate leaves `BLOB_JOIN` or `TEXT_JOIN`

**Findings:** 4 (MEDIUM)

**Where:** `tools/playbook/gov_tag.py@0fb9c537:1819` · `tools/playbook/tag_index.py@0fb9c537:1408` ·
`tools/playbook/tag_index.py@0fb9c537:1411`

**What is wrong.** `BLOB_JOIN` and `TEXT_JOIN` serve a row's text and end line, and `l.version=w.version` is what keeps
each worktree on its own extractor's rows. No plant stores two versions that give a different text or end line at one
blob, extractor, kind and line. `EDITED_EXTRACTOR` and `THIRD_EXTRACTOR` only drop rows, a comment edit changes none, and
`RENAMED_EXTRACTOR` changes only the name. The `shared-rows` plant prints `each served its own`, but it checks tag
resolution and dumps from `read_index_rows`, which writes its own SQL and uses neither constant.

**Consequence.** The shipped joins are correct, so nothing is served wrongly today. A later edit that drops the
predicate would serve another worktree's older text through `gov_tag.py show`, the bundles and `record_find.py`, while
`shared-rows`, `two-versions` and `served-across` stay green. With a second version giving one line a new text, the
shipped joins answered `(3, 'new')`. `BLOB_JOIN` without the predicate answered `(1, 'old')`, and `TEXT_JOIN` without it
answered both rows.

**Fix (judged SOUND by a skeptic).** Add a step to `shared-rows` in which one worktree's extractor gives the same tag,
kind and line but a different text and end line. The worktree that builds second carries the changed text, because the
lower rowid wins once the predicate is gone. Assert that `read_served` in each worktree returns its own text. Read the
same row through `VIEW_JOIN + TEXT_JOIN` and compare the full row list, since that mutant doubles rows.

**Left-shift gate.** The new step is the gate, under the `tags bundle selftest` leg. Stage it red twice, once with
`l.version=w.version` removed from `BLOB_JOIN` and once with it removed from `TEXT_JOIN`.

**Disposition:** `class:filter-term-no-fixture-reaches`

### 3. MEDIUM — the conf-key half of a build's own collection has no check

**Findings:** 5 (MEDIUM)

**Where:** `tools/playbook/gov_tag.py@0fb9c537:1992` · `tools/playbook/tag_index.py@0fb9c537:1339` ·
`tools/playbook/tag_index.py@0fb9c537:1352`

**What is wrong.** When a build collects, `remove_dead_versions` does two things with conf keys. It adds the build's own
key to the live set (`keys | {ctx["conf"]}`), and it deletes the `path_named` rows of every key no live worktree derives
(the `confs - keys` loop). The `dead-on-build` plant observes neither. Step 7 edits only the extractor module after the
context is read, never `.memory-tree.conf`. No step stores a second conf key that a build then collects. The
`outside-kit` and `gc-predates` plants check conf keys through `--gc` alone.

**Consequence.** The shipped code is correct, so the gap is contained. If the own-key term were lost, a build whose conf
changed after its context was read would delete its own `path_named` rows and keep its `tree_built` row. That is an empty
view served as fresh, with every tag resolving to nothing until a rebuild, and every plant would stay green. A probe
confirmed both halves: without the term `path_named` was emptied while `tree_built` stayed, and without the loop the dead
conf's rows stayed.

**Fix (judged SOUND by a skeptic).** Extend two steps of `dead-on-build`:

- In step 7, after `ctx = derive_own(root)`, also write a changed `CHARTER` to `.memory-tree.conf`. Assert that
  `path_named` still holds rows under `ctx["conf"]` and that a tag still resolves under that context.
- In step 5, first store rows under a conf key no live worktree derives, at the live versions of the unchanged
  extractors, so that only the loop can clear them. Assert that the build's collection clears them.

**Left-shift gate.** The two extended steps are the gate, under the `tags bundle selftest` leg. Stage them red with
`| {ctx["conf"]}` removed and with the `confs - keys` loop removed.

**Disposition:** `class:filter-term-no-fixture-reaches`

### 4. LOW — the help page's new sentences split the outside-kit passage and leave its ending incomplete

**Findings:** 2 (LOW), 3 (LOW), 7 (LOW)

**Where:** `help/tags.md@0fb9c537:94` · `help/tags.md@0fb9c537:96`

**What is wrong.** The new sentences on automatic collection, `You seldom need it for old extractor code` through
`answers as usual.`, were inserted into the passage about a kit that sits outside the repository. The next sentence,
`Every other command of such a kit answers from rows it builds for itself`, now follows `Where a worktree cannot be
read`, so `such a kit` has lost its antecedent. The passage's ending is also incomplete. It names only `--gc` as
deleting the outside kit's rows, but a build inside the repository that adds an extractor version and collects a dead one
now deletes them too, since no live worktree derives that kit's conf key.

**Consequence.** A reader can take the outside-kit rule as describing any kit whose neighbour worktree is unreadable. The
user of an outside kit is not told why its rows were built again. Only the documentation is wrong, because that kit
rebuilds its rows at its next command.

**Fix (judged SOUND by a skeptic, for all three findings).** Move the inserted sentences to after the outside-kit
passage, and extend that passage's last clause. The end would read: `no kit inside the repository is served them, and
its --gc deletes them, as does a build there that adds an extractor version and collects a dead one.` The moved
sentences follow it. Finding 7 proposed the move alone; findings 2 and 3 also ask for the extended clause.

**Left-shift gate.** No leg fits, because the lost antecedent is a matter of meaning that the `docs`, `help reference
pages` and `help page commands` legs do not grade. The class already stands in the bug-class checklist as
`amendment-leaves-its-other-half-standing`. Add this instance to it, with the question to ask: does the sentence after an
insertion still point at what it pointed at before?

**Disposition:** `class:amendment-leaves-its-other-half-standing`

## Unverified findings

None. Every lens and every skeptic batch returned, so this zero is not the result of a dead agent.

review-shape kind=diff-review round=1 intensity=full at=synth raw=7 confirmed=7 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=3 low=4 agents=10 out-tokens=67688 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/playbook/tag_index.py@c39efbfc71136787d9b4e5a54ffa831ae5356556:1309 | low | low | confirmed | Re-ran the probe on real files. read_namespaces raises AttributeError for `namespace = ["x"]` and for a single-bracket `[namespace]` table, and TypeError for `namespace = 5`; none is a TagError. read_live_versions line 1309 catches TagError, OSError and UnicodeDecodeError, build_index line 1139 catches only TagError, and gov_tag's main catches only PolicyRefused and TagError, so the traceback reaches the caller. The parser is unchanged from the base, but the base called remove_dead_versions only for --gc. This diff makes an ordinary build that adds a version reach it, and the docstring promises that what stops collection is 'one stderr line, never the build'. The path is narrow (a sibling registry that is valid TOML of the wrong shape, plus a new extractor version). The tree transaction has already committed, so the next run returns early at `built` and answers. The fix sits in the shared parser, so it covers --gc and every other caller; the conf and module-closure reads beside it raise only exceptions that are already caught. | sound | - | class:one-raising-case-ends-the-whole-run |
| 2 | correctness | help/tags.md:94 | low | low | confirmed | The diff of help/tags.md inserts the 'You seldom need it ... answers as usual.' sentences between the outside-kit sentence and 'Every other command of such a kit answers from rows it builds for itself'. 'Such a kit' now follows 'Where a worktree cannot be read', so its referent is lost. The last clause names only `--gc` as deleting the outside kit's rows. In remove_dead_versions the `for key in confs - keys` deletion also runs with ctx once any stored version is dead, and read_live_versions derives keys only from the in-repository kit_rel, so an ordinary build that collects drops the outside kit's rows too. The effect is on documentation only, since that kit rebuilds its rows. The fix restores the antecedent and states the added deletion with its right condition (a version added and a dead one collected). | sound | - | class:amendment-leaves-its-other-half-standing |
| 3 | seams | help/tags.md:96 | low | low | confirmed | The diff of help/tags.md inserts the 'You seldom need it for old extractor code ... answers as usual.' sentences between the outside-kit refusal and 'Every other command of such a kit answers from rows it builds for itself ... its `--gc` deletes them'. The nearest antecedent of 'such a kit' is now a worktree that cannot be read. The omission is also real. `build_index` calls `remove_dead_versions(con, root, ctx['kit'], ctx)`, and once a dead version exists its `for key in confs - keys` loop deletes the `path_named` rows of every conf key no live worktree derives. An outside kit's key is never among the live keys, so an ordinary build inside the repository can delete that kit's rows. The effect is on documentation only and no served answer is wrong. The fix restores the antecedent and states the second way the rows are deleted; README.md does not carry the misplaced sentence. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 4 | verification | tools/playbook/gov_tag.py@2701284bcfb2541cc4d4a56e7bc9f4bd30c9560c:1819 | medium | medium | confirmed | I read the plants. EDITED_EXTRACTOR and THIRD_EXTRACTOR only drop a row, a comment edit changes none, and RENAMED_EXTRACTOR changes only the name, so no two stored versions differ in text or end_line at one blob, kind and line. `shared-rows` checks resolution with `read_paths` and compares dumps from `read_index_rows`, which spells its own SQL and uses neither constant. Every `read_served` call sits in a plant that edits the blob, not the extractor. The one plant read through `TEXT_JOIN`, `memory-records`, holds a single version. I re-ran the probe in memory with the shipped constants. With equal text, `read_text_of` answers the same with and without the version predicate. With a differing second version, the shipped joins give (3,'new'), while the mutant `BLOB_JOIN` gives (1,'old') and the mutant `TEXT_JOIN` gives both rows. The base also lacked such a check, but this diff rewrote the joins into new constants and added the plant that prints 'each served its own', so the gap in the new check is in scope. The shipped joins are correct, so the effect is contained to missing regression cover. The proposed step reds on each mutant, as the probe shows, provided the `VIEW_JOIN + TEXT_JOIN` read compares the full row list. | sound | rule-stated-with-no-check-that-fails | class:filter-term-no-fixture-reaches |
| 5 | verification | tools/playbook/gov_tag.py@2701284bcfb2541cc4d4a56e7bc9f4bd30c9560c:1992 | medium | medium | confirmed | I ran the shipped remove_dead_versions and two mutants on an in-memory index with a changed live conf key. Shipped kept the build's own path_named rows and cleared the dead conf's. Without `\| {ctx["conf"]}`, path_named was emptied while its tree_built row stayed. Without the `confs - keys` loop, the dead conf's rows stayed. By reading gov_tag.py, dead-on-build never writes .memory-tree.conf: step 7 edits only the extractor module, and step 8 collects nothing. outside-kit and gc-predates check conf keys only through run_gc, and the charter-* plants add no extractor version. So neither half is observed for a build, although spec section 4 states both. The shipped code is correct, so this is a contained coverage gap. The fix works. In step 7, run_build resolves practice.land after the collection, so the first mutant would read 0 rows. In step 5, rows stored under a dead conf at the unchanged extractors' live versions can only be cleared by the loop. | sound | rule-stated-with-no-check-that-fails | class:filter-term-no-fixture-reaches |
| 6 | intent | tools/playbook/tag_index.py@c39efbfc71136787d9b4e5a54ffa831ae5356556:1139 | medium | medium | confirmed | I ran read_namespaces on `[namespace]` with `ns = "x"` and on `namespace = ["x"]`. Both raised AttributeError: 'str' object has no attribute 'get'. read_live_versions converts only TagError, OSError and UnicodeDecodeError, and build_index catches only TagError around remove_dead_versions. The callers in gov_tag.py and record_find.py catch no AttributeError either, so the build's command ends in a traceback. The parser defect is older, but at the base only --gc read neighbour registries. This diff makes it reachable from any build that adds a version while another version is stored, against its own rule that a neighbour costs one stderr line and never the build. The effect is contained: the index write has already committed, and a re-run answers. Raising TagError in read_namespaces when `namespace` is not a list of tables covers the table, list-of-strings and scalar shapes for every caller. The neighbour's other failures (module syntax, OSError, undecodable bytes) are already converted. | sound | - | class:one-raising-case-ends-the-whole-run |
| 7 | intent | help/tags.md:96 | low | low | confirmed | Read help/tags.md at 0fb9c53739 and its diff. At the base, 'Every other command of such a kit' directly followed the sentences on a kit that sits outside the repository. The diff inserts two sentences on automatic collection between them, so 'such a kit' now follows 'Where a worktree cannot be read it prints ... and answers as usual' and has lost its adjacent antecedent. The diff introduced this. It is documentation wording only, with no effect on behaviour. The fix restores the base adjacency; the moved text's 'it' in 'You seldom need it' would then follow 'its `--gc` deletes them', which names --gc and still reads, so no new defect is visible. This is the only insertion the diff makes in the page. | sound | - | class:amendment-leaves-its-other-half-standing |
