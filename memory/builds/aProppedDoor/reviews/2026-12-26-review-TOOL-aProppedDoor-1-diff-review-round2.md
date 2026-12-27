**Serves:** diff-review TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8
**Caused-by:** TOOL-aProppedDoor-1

# aProppedDoor — Tier-2 closing diff review, round 2

*2026-12-26. Subject: the repair of round 1's 15 items, and nothing else. The question was whether each repair closes
its item, and what the repair itself breaks. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis
gov-synthesizer.*

**Range reviewed: `343ece0ca76a342844e3238e0974b72121f65314...9d8232950b7f4ef63d9d7a4db079730f2722d09e`**

**Round: 2.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER. The 18 confirmed findings describe 15 defects: one HIGH, twelve MEDIUM and two LOW.

The HIGH item is what is left of round 1's item 3. The new check on what an opening commits compares names and not
bytes, so a tool settings file, or a file of another build, that a second process stages meanwhile is still committed
(item 1). It needs a second writer in the same tree.

Five MEDIUM items are behaviour the repairs themselves changed:

- a failed render is no longer put back (item 2);
- a rewritten attendance ref releases a hold (item 3);
- an honest opening is refused after a stray file is taken back (item 4);
- a wait ends on the outage it promises to outlast (item 5);
- a file staged and then edited keeps the user on the new branch (item 6).

The other seven MEDIUM items are missing, stale or empty proof (items 7 to 13).

Most items were established by reading the code. Item 3's git behaviour was reproduced in a scratch repository, and
item 6 was judged from git's documented merge table and never executed. The arm each fix asks for is therefore the
first observation of most of these.

## Review shape

Intensity full, raw 20, confirmed 18, refuted 1, merged 1, unverified 0 (0 uncertain), precision 0.95.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 1 | 1 | 1 | 0 | 0 | 0.67 |
| verification | yes | 8 | 8 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |

The adjudicated tally, both ways:

| counted by | BLOCKER | HIGH | MEDIUM | LOW | total |
|---|---|---|---|---|---|
| item | 0 | 1 | 12 | 2 | 15 |
| raw confirmed finding | 0 | 2 | 14 | 2 | 18 |

Every finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 died. Skeptic batches: 5/5 returned, 0 died.
- Verdicts: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 1
  duplicate refutation counted as a merged confirmation (finding 8, into finding 5), 0 spurious verdicts discarded, 0
  duplicates.
- Fixes on confirmed findings: 12 judged sound, 3 judged unsound, 3 judged instance-only (each cures the cited instance
  and leaves its class standing), 0 with none proposed, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 2 re-graded by the skeptic.
- Unverified findings: 0 answered uncertain by a skeptic, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: no spec was supplied; `context` was the caller's statement.
- Checklist: 75 items, acquired by the harness from
  `--for-diff 343ece0ca76a342844e3238e0974b72121f65314..9d8232950b7f4ef63d9d7a4db079730f2722d09e`, each assigned to
  exactly one of 5 lenses: security 15, correctness 15, seams 15, verification 15, intent 15.
- By design: 1 invariant from the checklist's by-design block.
- Refuted findings shown: 1. Same-address pairs shown: 0.
- Dispositions: `unclassed` is refuse, with 75 class slugs handed from the checklist and 260 leg names read from
  `tools/gate-legs.json`.

## Findings

### 1. HIGH — an opening still commits some files another process staged, because the new check reads names and not bytes

**Findings:** 1 (HIGH), 17 (HIGH)

**Where:** `tools/unattended/unattended.sh@415422f7:12331` · `tools/unattended/unattended.sh@415422f7:12330` ·
`tools/unattended/unattended.sh@415422f7:8005`

**What is wrong.** Round 1's item 3 asked that an opening commit nothing it did not judge. The repair makes
`write_opening_stage` ask `check_opening_writes`, in its new `paths` form, about each path the commit moves. That form
returns 0 before any bytes are compared. It admits by name alone:

- any path in this build's own folder;
- any file that already exists in another build's folder;
- `.claude/settings.json` and `.claude/hook-packs.json`;
- any declared generated output, in `in-place` mode.

A path the render reported (`IV_WROTE`) is not asked about at all, and its staged blob is never compared with the
reported one. A file that is already staged has no unstaged change, so `render_index_views` does not name it either.
The byte check, `check_branch_carried`, runs before the commit only when `later` is set, which needs a generated
output that was dirty before the render.

**Consequence.** While the render runs, which takes minutes, a second session runs `git add .claude/settings.json` or
`git add memory/builds/<other>/README.md`. The change goes into `records(<slug>): the build opens`. Under
`ANCHOR_SCOPE=published` it is pushed before check 114 compares any bytes. `run_attended_hold` uses the same function,
and its commit `the run record` is pushed with no byte check at all. The settings file holds hooks and permissions.
The function's comment, `VERBS.template.md` (`a path such a process staged stops the commit`) and `help/open-build.md`
all promise the opposite. The one arm for a staged foreign file uses `tools/x.sh`, which the name rule refuses anyway.
The path is narrow, because it needs a second writer staging one of these paths in that window.

**Fix (the skeptics' corrected fix; both finders' proposals were REJECTED).** Compare the final `git write-tree` with a
tree the verb itself vouches for: `OB_JUDGED` for the opening, and the last commit's tree for the two held-record
commits. Admit a moved path only in one of these cases, whatever its name, and stop on every other path or blob:

- its staged entry equals the entry in that tree;
- the verb wrote it, so it is in `OB_PUT` or `IV_WROTE`, and the staged blob is the one git stores for those bytes;
- the driver's own preflight or hold staged it: the run record, and on a reopening the archive that preflight's
  rotation moved the finished record to. `verb_preflight` hands that archive's name and blob to the caller.

Take the stored blob right after the verb's own `git add` or `git mv`, or hash the kept bytes with
`git hash-object --path=<path>`, so that git's clean filter applies. Never compare with the `--no-filters` blob.

The two rejected proposals would refuse honest openings. An attended reopening retires the finished record with
`git mv`, so its commit holds an archive path the verb did not list. A README with CRLF line ends under
`core.autocrlf` never matches its unfiltered blob.

**Left-shift gate.** Arms in the `--open-build` block of `tools/unattended/unattended.test.sh`. Each stand-in generator
edits and stages one path during the render: an existing file of a second build's folder, `.claude/settings.json`, and
a foreign file in this build's own folder. Each opening must stop, name the path and leave HEAD where it was. See each
red before the fix. Add two arms that must pass: an attended reopening that rotates a record, and a CRLF README under
`core.autocrlf`.

**Disposition:** both findings `class:invariant-held-on-one-admission-path`

### 2. MEDIUM — a render that fails part way is not put back, and its files are blamed on another process

**Findings:** 3 (MEDIUM), 6 (MEDIUM), 18 (MEDIUM)

**Where:** `tools/memory-tree/gen_build_index.py@8ae4e7d1:4523` · `tools/unattended/unattended.sh@415422f7:12423` ·
`tools/unattended/unattended.sh@415422f7:15555`

**What is wrong.** `gen_build_index.py --write --blobs` prints its `build-index: rendered <blob> <path>` lines once,
after every write. `cmd_write` writes the as-built and library views first and only then calls `plan()`. `plan()`
raises `Problem` for a relation cycle, a red relation target, broken region markers or a misplaced coverage region. A
write that Windows denies, or the kill at `GATE_BOUND`, also ends the program before the lines are printed. The driver
learns what the render wrote from those lines alone. With none, `IV_WROTE` and `OB_PUT` hold nothing for the files
already written, and `remove_opening_writes` gives back only what `OB_PUT` lists.

**Consequence.** The stopped opening leaves its own rendered views modified in the user's tree. Its last line says the
tree is as found `but for what another process changed meanwhile`, and names the verb's own files there. Where a
branch was cut and such a view differs between the two commits, the switch back can also refuse, and the user stays on
the new branch. The state is reachable here: `.governance/policy.toml` arms the library views, so a new build whose
record moves one, with a README that `plan()` refuses, is enough. The code before this repair restored these files, so
this is a regression, and `help/open-build.md` still promises the restore. Only regenerable files are left behind.

**Fix (judged SOUND by the skeptics for all three findings).** Under `blobs`, print and flush each `rendered` line
just before its file is written or removed, in the views loop, the artifacts loop and the orphan removal. Read the
object format once, before the first write. Before the write is the better order, because it covers a kill between the
two. A line for a write that never happened does no harm: the driver walks only the paths that moved and compares
their blobs, and it already parses the output whatever the exit code.

**Left-shift gate.** Two arms. In `tools/unattended/unattended.test.sh`, a stand-in generator reports and writes
`memory/LIVE.md` and then exits 1: the file must come back, and the last line must name no other process. In the
generator's own selftest (leg `build-index selftest`), `plan()` raises after a view was written, and the view's line
must have been printed.

**Disposition:** all three findings `new:writes-reported-only-on-the-success-exit`

### 3. MEDIUM — a rewritten attendance ref releases a hold with no new act by the owner

**Findings:** 2 (MEDIUM)

**Where:** `tools/runtime/lifecycle.py@95d0d1bb:594`

**What is wrong.** `read_owner_records` takes `git rev-list <ref> --not <mark>` as the records written after the hold.
It checks that the marked commit exists in this clone, and never that the attendance ref still descends from it. After
the remote ref is rebased, re-rooted or restored from another copy, every old record has a new commit id outside the
mark's history. The fetch is forced, so the cache takes the rewritten ref, while the old tip stays in the object store
and satisfies the existence check.

**Consequence.** `attendance --since <tip>` exits 0 on a record that predates the hold, and the run is released. The
docstring promises that a record the marked commit already held is no answer. The stamp comparison this replaced did
not fail this way, because a rewritten commit keeps its stamp. Somebody has to force-push a governance ref the tooling
only appends to, so the effect is contained. The skeptic reproduced the git behaviour in a scratch repository.

**Fix (judged SOUND by the skeptic).** Before the `rev-list`, require `git merge-base --is-ancestor <since> <ref>`.
Where it fails, raise `Refused`, saying that the attendance ref no longer descends from the mark, that the owner
attends again, and that the hold is taken anew. Falling back to `held-at` is the alternative. Read git's exit status:
`waits.run_git` returns only stdout and gives `''` on a failure.

**Left-shift gate.** A case in `tools/runtime/lifecycle_fixture.py` (leg `runtime lifecycle fixtures`): write a record,
take `--tip`, rebuild the ref on a new root with the same body, force-push it, and assert that
`attendance --since <tip>` does not exit 0. See it red first.

**Disposition:** `new:rewritten-history-reads-as-new`

### 4. MEDIUM — an opening is refused for taking back a stray file, because two checks compare with different bases

**Findings:** 4 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@415422f7:12331` · `tools/unattended/unattended.sh@415422f7:21347`

**What is wrong.** `check_branch_carried` (check 114) judges the opening against the merge base with the advertised
tip. The new check in `write_opening_stage` (check 122) asks the same function against HEAD. A branch that has
committed a stray file, which the user then deletes without committing, is unchanged against the merge base and
changed against HEAD.

**Consequence.** Check 114 refuses and names `tools/stray.sh`. The user deletes it and runs the same `--open-build`
again. Check 114 now passes, the full render runs, and check 122 stops with `no renderer of an opening writes it` and
`this verb did not put it there`. It blames another process and names no repair. Every rerun gives the same answer
until the removal is committed by hand. Before this repair the opening committed it. This is reached wherever
`RUN_RECORD_CUTOFF` is blank, which is the shipped default. The tree is put back, so nothing is lost.

**Fix (the skeptic's class-level fix; the finder's was judged INSTANCE-ONLY).** In `write_opening_stage`, skip every
path whose staged entry equals its entry in `OB_JUDGED`, the tree check 114 judged. Item 1's fix does this too. In
`check_work_recorded` (check 123), leave out each path whose entry in the judged tree equals its entry at the merge
base of the compared commit and the landed tip `WR_TIP`. Checks 114, 122 and 123 then all admit taking a stray change
back. The finder's proposal changes `write_opening_stage` alone, so it cures check 122 and leaves the commit-msg hook
refusing the same commit at check 123 wherever a cutoff is in force.

**Left-shift gate.** An arm in the `--open-build` block of `tools/unattended/unattended.test.sh`: a branch with a
committed stray file, removed uncommitted, then `--open-build` expecting `preflight OK`. Run it with the commit-msg
hook installed and `RUN_RECORD_CUTOFF` set, so check 123 is reached.

**Disposition:** `class:two-guards-one-question-two-answers`

### 5. MEDIUM — the wait for the owner ends at once where the clone lacks the marked commit and the remote is down

**Findings:** 5 (MEDIUM)

**Where:** `tools/runtime/lifecycle.py@95d0d1bb:621`

**What is wrong.** `run_wait` promises that no read that fails ends the wait. `read_owner_records` now raises
`lifecycle.Refused` where the clone does not hold the marked commit. The `try` around that call catches only `OSError`
and `SubprocessError`. The `Refused` it handles in the fetch above is `waits.Refused`, a different class.

**Consequence.** In a fresh clone, or on another node, `attendance --build <slug> --since <commit> --wait` during a
short outage prints `the wait goes on without the remote` and then exits 2. The session that left the command running
is woken with no owner record, and its wait is gone. The path is real: `--resume` on another node prints this command
with the recorded mark even when its own read failed. It fails closed, and the command can be run again.

**Fix (judged SOUND by the skeptic).** Catch `Refused` in that second `try` too, set `hit = None`, say the reason once
and keep looking. The call without `--wait` keeps its refusal, and `flow.wait-ceiling` still bounds the loop. Finding
8 reported the same defect from another lens, and the harness counted it as merged into this one.

**Left-shift gate.** A case in `tools/runtime/lifecycle_fixture.py` (leg `runtime lifecycle fixtures`): `--wait` on a
commit mark, in a clone without that commit and with the remote unreachable, then the remote restored with a newer
record, expecting exit 0.

**Disposition:** `class:one-failed-poll-ends-a-bounded-wait`

### 6. MEDIUM — a stopped opening cannot switch back over a file that was staged and then edited further

**Findings:** 19 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@415422f7:12522`

**What is wrong.** Take `moved.txt`, holding `one` at local main, `two` both in the index and at the advertised tip,
and `three` in the worktree. The switch to `branch/<slug>` succeeds, because the index already equals the target. On a
stop, the plain `git switch` back finds an index equal to HEAD, a different target and a dirty worktree, and refuses to
overwrite the edit. The repair for staged changes the new branch holds too runs only after that switch has succeeded.

**Consequence.** An ordinary check 114 refusal leaves the user on `branch/<slug>` with
`could not put back: HEAD, the index and the branch`. The original staged set exists only in the scratch index. No
second process is involved, though `help/open-build.md` says this outcome needs one. No bytes are lost and the state is
recoverable. The restore this replaced handled the case. The skeptic judged this from git's documented two-tree merge
table, because the write guard refused the probe.

**Fix (judged SOUND by the skeptic).** Before the switch back, for each path in `moved` whose worktree bytes differ
from its index entry, keep the bytes with `read_path_blob` and set the worktree file to the index version. The switch
then passes. Afterwards write the kept bytes back, in place of the `checkout-index -f`. If the switch still refuses,
write them back at once.

**Left-shift gate.** An arm beside the existing `two` arm in `tools/unattended/unattended.test.sh`: stage `two`, write
`three`, add a stray file, then expect the branch, the index and `three` all back. The existing arm covers only a
worktree equal to the index.

**Disposition:** `new:forward-step-admits-what-its-undo-refuses`

### 7. MEDIUM — the check that holds both Skills to `run.py` does not run when a Skill changes

**Findings:** 9 (MEDIUM)

**Where:** `tools/runtime/run.py@fb814eae:555` · `tools/gate-legs.json@bbafd88f:6464`

**What is wrong.** The new check `skill-answers` compares the installed `/build` and `/unattended` Skills with what
`run_build` prints. The one leg that runs it, `runtime selftest`, is guarded by eight kits' folders. Neither
`{prefix}/unattended/`, where the `/unattended` template lives, nor `.claude/skills/` is among them. The repair added
the dependency and left the guard as it was.

**Consequence.** A later commit that drops `driver not known` from the `/unattended` Skill and its render skips this
leg on the scoped bar. That is the defect of round 1's item 4, which this check exists to catch. The push still runs
every leg in the remote bar, and the pre-push hook forces a full run at a bounded lag, so the signal is late and not
lost.

**Fix (judged SOUND by the skeptic).** Add `{prefix}/unattended/SKILL.template.md` and `.claude/skills/` to the guard
of `runtime selftest`, or move the comparison to a leg both Skills already guard. Edit the leg's source row in
`tools/govkit/registry.toml` as well as `tools/gate-legs.json`.

**Left-shift gate.** The guard is the gate. Prove it by editing one answer out of the `/unattended` Skill alone and
seeing the scoped bar select the leg and go red. File the instance under the class below.

**Disposition:** `class:held-suite-guard-misses-a-sibling-kit`

### 8. MEDIUM — the Skill check passes when it compared nothing, or only one of the two Skills

**Findings:** 10 (MEDIUM)

**Where:** `tools/runtime/run.py@fb814eae:571`

**What is wrong.** `check_skill_answers` leaves out a Skill whose `SKILL.md` is absent. The verdict is
`bool(home) and not any(missing.values())`, which is true for an empty result and for a result with one Skill in it.

**Consequence.** A wrong `install-target` answer, a stray `GOV_SKILL_HOME` or a renamed Skill folder turns the check
into a pass over nothing. The words `so nothing was compared` never reach the reader of the bar, because the runner
prints only the module's last line. Both Skills are installed here today, so the effect is contained.

**Fix (judged SOUND by the skeptic).** Where the owning kits are installed (`tools/roles` and `tools/unattended`
resolve), require `set(missing) == set(RUN_SKILLS)` and fail naming the Skill that was not found. Allow the empty case
only where the owning kit is not installed.

**Left-shift gate.** A case in the same fixture (leg `runtime selftest`) in which one of the two Skills is absent and
is reported.

**Disposition:** `class:vacuous-any-over-an-empty-input`

### 9. MEDIUM — nothing tests the real `--write --blobs` output that the driver parses

**Findings:** 11 (MEDIUM)

**Where:** `tools/memory-tree/gen_build_index.py@8ae4e7d1:4523`

**What is wrong.** The one new generator arm calls `derive_blob_name` on one file. The unattended suite replaces the
generator with a stand-in that prints its own `build-index: rendered <blob> <path>` line. No arm covers which paths the
real program reports, the `-` line for a removed orphan, or the wording the driver parses.

**Consequence.** If a write goes unreported, or the line's wording changes, the driver takes the generator's own view
for another process's change and commits the opening without it. Every arm stays green, because the stand-in and the
driver still agree.

**Fix (the skeptic's class-level fix; the finder's was judged INSTANCE-ONLY).** Run the real `--write --blobs` in the
selftest's scratch tree with one stale path from each write loop: an artifact of `plan()`, and an as-built or library
view armed in the fixture. Add one orphan shard. Assert that:

- the reported paths equal the paths git shows as changed;
- each blob equals `git hash-object --no-filters`;
- the orphan prints `-`;
- each line has the exact form the driver parses.

The finder's proposal uses one stale view, so it exercises one of the two loops, and the other could stop reporting
unseen.

**Left-shift gate.** That arm, in leg `build-index selftest`. See it red once with each of the two
`written[rel] = ...` lines removed.

**Disposition:** `class:consumer-armed-against-a-stub-of-its-producer`

### 10. MEDIUM — the first attended hold of a repository records `none`, and no test reads that value

**Findings:** 12 (MEDIUM)

**Where:** `tools/runtime/lifecycle.py@95d0d1bb:597`

**What is wrong.** Where no attendance ref exists yet, `--tip` prints `none` and the hold records it. The fixture calls
`--tip` only after records exist, and never passes `--since none`. The suite's hold arm writes a record before the
hold. The `--open-build --attended` arms run with no attendance ref, but assert neither the recorded `attendance-tip`
nor the printed `--since` value.

**Consequence.** `none` is a new adopter's usual state. If the term `since == NO_TIP` stopped matching, every stamp
would compare as older than the word `none`. The owner's first record would then never release the hold, with every arm
green. The finding also said that an empty `--tip` line would go unseen. The skeptic found that half overstated,
because the `--attended` arm would go red.

**Fix (judged SOUND by the skeptic).** In `run_case_attend_release`, before the first `attend`, assert that `--tip`
prints `none` with exit 0 and that `--since none` exits 1. After the first record, assert that `--since none` exits 0.
In the suite's `--attended` arm, assert `attendance-tip: none` in the record and `--since none --wait` in the output.

**Left-shift gate.** Those assertions, in leg `runtime lifecycle fixtures` and in
`tools/unattended/unattended.test.sh`.

**Disposition:** `class:filter-term-no-fixture-reaches`

### 11. MEDIUM — three new branches of the attend hold have no arm

**Findings:** 13 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@415422f7:1459` · `tools/unattended/unattended.sh@415422f7:1435` ·
`tools/unattended/unattended.sh@415422f7:11664`

**What is wrong.** Three branches are new and unproved. `read_hold_mark` falls back to `held-at` for a hold with no
`attendance-tip` fact. `check_hold_condition` refuses a hold when the runtime kit resolves and the remote does not
answer `--tip`. Check 55 appends the reader's line, `HC_SAID`, to its message. `attendance-tip` occurs nowhere in
`unattended.test.sh`, and the only refused attend hold there stubs the runtime kit away.

**Consequence.** Every run held before this change takes the first branch. If it broke, `--since ''` would be refused
and the owner's record could never resume that run. If the second broke, a hold would be taken with no mark. No arm
would go red for either. The code as written reads correct, and only its proof is missing.

**Fix (judged SOUND by the skeptic).** Add two arms in region five of the suite. In the first, delete `attendance-tip`
from a held record, then show that a record stamped before `held-at` leaves it `still held` and that one stamped after
releases it. In the second, set origin to a path that does not exist, run `--hold … --until attend`, and assert check
55, the `life — refused` line and an unchanged record.

**Left-shift gate.** Those two arms, each seen red with its branch removed.

**Disposition:** `class:refusal-branch-with-no-arm`

### 12. MEDIUM — where git cannot make its own merge, a merge passes unjudged, and no arm shows it

**Findings:** 14 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@415422f7:21397`

**What is wrong.** `check_staged_work` now compares a merge with the one `git merge-tree --write-tree` makes. Where
that command fails, as on a git older than 2.38, the branch sets `why`, prints a NOTE and returns 0. No path of that
merge is judged, and nothing later judges it. No arm reaches the branch, and its text occurs nowhere in the suite.

**Consequence.** On such a git, every merge of the default branch passes, a file slipped into it included. The code
before this repair still compared such a merge with both parents. No text names a lowest git version. The pass is said
aloud and matches the function's stated rule, so the effect is contained.

**Fix (the skeptic's corrected fix; the finder's proposal was REJECTED).** Keep the pass and its NOTE. Add an arm over
the `src/slip.sh` merge of main, `run_failing_git " merge-tree --write-tree " --check-commit "$_wr_m"`. It asserts exit
0, no check 123, and the line `NOTE - git did not give its own merge of the two sides`. Do not fall back to comparing
with the parents alone. That refuses an honest merge in which git combined two edits of one file, which is the defect
round 1's item 7 repaired.

**Left-shift gate.** That arm, in `tools/unattended/unattended.test.sh`.

**Disposition:** `class:refusal-branch-with-no-arm`

### 13. MEDIUM — an existing arm still expects the old wording of check 55, so the suite is red at the reviewed commit

**Findings:** 15 (MEDIUM)

**Where:** `tools/unattended/unattended.test.sh@9adf0ca2:14048` · `tools/unattended/unattended.sh@415422f7:11664`

**What is wrong.** Check 55 now says `attend where the runtime kit is installed and the remote answers, because that kit
writes the owner's record there`. The arm still looks for `where the runtime kit is installed, because that kit writes
the owner's record`, which the driver no longer prints.

**Consequence.** The suite fails in region five on a stale expectation. The driver's behaviour is right. The message was
changed without a search for its readers.

**Fix (judged SOUND by the skeptic).** Correct the expected text to `installed and the remote answers, because that kit
writes the owner's record there`, and search the suite for every other message this repair reworded. The skeptic
reports that commit `35e5c269ae`, after the reviewed range, corrects this line. The search for the other messages is
still owed.

**Left-shift gate.** The bug-class checklist holds this class already. The tell for a fix pass: after rewording a
`fail` line, search the suites for the old text before the commit.

**Disposition:** `class:arm-literal-strands-on-message-edit`

### 14. LOW — two of the three causes `print_tip_note` can give are asserted by no arm

**Findings:** 16 (LOW)

**Where:** `tools/unattended/unattended.sh@415422f7:21238`

**What is wrong.** The NOTE for a clone that cannot tell what has landed has three causes. The suite reaches only the
last, `this clone does not know the remote's default branch`. Neither the known default branch with no ref here, nor
the resolver's own reason (`RR_WHY`), is asserted.

**Consequence.** A single-branch clone meets the first of the two. A wrong cause or a wrong repair command there would
go unseen. It changes the wording of a NOTE and no verdict.

**Fix (the skeptic's class-level fix; the finder's was judged INSTANCE-ONLY).** Add two arms beside the `read_wr_blind`
block. One runs the driver with `GOV_DEFAULT_BRANCH` naming a branch this clone holds no ref for, and asserts
`holds no ref for the default branch <name>: git fetch origin`. The other unsets `GOV_DEFAULT_BRANCH`, sets
`GOV_REMOTE` to no remote of the repository, and asserts the resolver's `which is no remote of this repository`. The
finder proposed the first arm alone, so the `RR_WHY` branch would stay unproved.

**Left-shift gate.** Those two arms, in `tools/unattended/unattended.test.sh`.

**Disposition:** `class:refusal-branch-with-no-arm`

### 15. LOW — the refusal for `--wait` still tells the caller to pass a UTC stamp

**Findings:** 20 (LOW)

**Where:** `tools/runtime/lifecycle.py@95d0d1bb:660`

**What is wrong.** The message reads `--wait goes with --since <utc>, and never with --cached`. The repair changed
`--since` to take a mark: the commit or `none` that `--tip` prints, or a UTC instant. The usage text and the next
refusal were updated and this line was not.

**Consequence.** A caller who meets this refusal is pointed to the clock form, which round 1's item 5 moved the holds
away from. It is message text, with no effect on behaviour.

**Fix (judged SOUND by the skeptic).** Change the text to `--wait goes with --since <mark>, and never with --cached`.
The skeptic found no other line of the file with the old form.

**Left-shift gate.** No leg fits one word of a message. File it in the bug-class checklist under the class below, with
the tell: when an argument's meaning changes, search the program for its old placeholder.

**Disposition:** `class:amendment-leaves-its-other-half-standing`

## Twins

None flagged. The one refuted finding shown, 7, says that `print_confirm_lines` still hands the wait a clock stamp for a
gate held for the owner's confirmation. No confirmed finding names that defect. Items 3, 5 and 10 concern the mark an
`attend` hold records, and item 15 is the wording of one refusal.

review-shape kind=diff-review round=2 intensity=full at=synth raw=20 confirmed=18 refuted=1 merged=1 unverified=0 blocker=0 high=2 medium=14 low=2 agents=11 out-tokens=121847 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=3 prior=7 count=2 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/unattended/unattended.sh@415422f7:12331 | high | high | confirmed | Read at 9d8232950b. write_opening_stage (12324-12334) skips any path keyed in IV_WROTE without comparing its staged blob, and sends the rest to check_opening_writes in the `paths` form. There .claude/settings.json, .claude/hook-packs.json, a file already present in another build's folder and any declared generated output only reach need+=, and line 8005 returns 0 with no byte compared. render_index_views lists only unstaged and untracked paths, so a foreign path that is already staged is not even put in IV_LEFT. The byte-level check_branch_carried before the commit runs only when CB_LATER is set. So a path another process staged in the window is committed, although the guard this diff added says such a path stops the commit. On the main opening, preflight's check 114 does compare bytes, but only after the commit, and after the push under `published`. On the attended path the 'the run record' commit comes after preflight and is pushed with no byte check. This is a gap in the new guard, not the original item raised again. It needs a concurrent stage of one of these particular paths, so the path is narrow. The proposed fix is unsound because it would refuse an honest attended reopening. verb_preflight retires the finished record with `git mv -f RUN.md <archive>` (12909), so the 'the run record' commit also adds the archive. That path is in none of OB_JUDGED, OB_PUT or IV_WROTE, and it is not the run record, so 'refuse every other path, whatever its name' stops there. | unsound | - | class:invariant-held-on-one-admission-path |
| 2 | security | tools/runtime/lifecycle.py@95d0d1bb:594 | medium | medium | confirmed | read_owner_records (lifecycle.py 590-595) checks only that the marked commit exists locally, then takes `rev-list ref --not since` as the records written after the hold. No ancestry test exists there or in check_hold_condition_met. read_node_tag fetches with a forced refspec, so a rewritten remote ref replaces the cached one while the old tip stays in the object store. I reproduced the git behaviour in a scratch repository: with the ref rebuilt on a new root, `rev-parse --verify old^{commit}` passed, `rev-list ref --not old` listed the rewritten copy of the old record, and `merge-base --is-ancestor` exited 1. `--since` would then exit 0 on a record that predates the hold and release it. The base compared stamps, which a rewrite preserves, so this diff introduced the failure. It needs somebody to force-push a governance ref that the tooling only appends to, so the effect is contained. The ancestry check cures it: a ref that no longer descends from the mark is refused, and a deleted ref is refused too, which is still not met. The implementer must read git's exit status, because waits.run_git returns only stdout and gives '' on failure. | sound | - | new:rewritten-history-reads-as-new |
| 3 | correctness | tools/memory-tree/gen_build_index.py@8ae4e7d1:4523 | medium | medium | confirmed | cmd_write writes the as-built and library views in its first loop, then calls plan(), which raises Problem (for example at 3845 and 3940). The `rendered` lines are printed only after every artifact is written. On such a raise, or on a kill at the bound, files are changed and no line names them. In render_index_views, blob[] is then empty, so IV_WROTE stays empty and under `own` the path goes to IV_LEFT, unstaged. write_opening_commit fills OB_PUT only from IV_WROTE, so remove_opening_writes skips the path, and its last line lists it as 'what another process changed meanwhile', which is false. At the base the path was staged and `read-tree --reset -u OB_TREE` restored it, so this diff introduced the defect. .governance/policy.toml arms library-views, so the first loop is live in this repository. The effect is limited to regenerable views left modified. Printing and flushing each line at its write cures both exits: render_index_views parses the output whatever the exit code, read_bounded returns partial output, and a path announced but not yet written is ignored because it did not move. | sound | invariant-held-on-one-admission-path | new:writes-reported-only-on-the-success-exit |
| 4 | correctness | tools/unattended/unattended.sh@415422f7:12331 | medium | medium | confirmed | check_branch_carried asks check_opening_writes against the merge base with the advertised tip, so a stray path that HEAD holds and the working tree has removed is unmoved there (`m` is empty, continue) and is admitted. The new write_opening_stage asks the same function against HEAD. There the removal is a moved path that is neither a generated output, nor under builds/, nor a hook file, so it returns 'no renderer of an opening writes it' and check 122 stops, blaming a write this verb did not make. The same command gives the same answer until the removal is committed by hand. The base's write_opening_stage asked nothing, so the refusal is new. It is reachable wherever RUN_RECORD_CUTOFF is blank, which is the shipped default, or the build opened before the cutoff. The tree is put back, so the effect is contained. The proposed fix cures check 122 but leaves the same mismatch standing in check 123. With a cutoff in force, the commit-msg hook runs check_staged_work and then check_work_recorded, which asks check_opening_writes in the `paths` form against HEAD for a build with no live run. The opening commit has none, so it would be refused there for the same path. | instance | two-guards-one-question-two-answers | class:two-guards-one-question-two-answers |
| 5 | correctness | tools/runtime/lifecycle.py@95d0d1bb:621 | medium | medium | confirmed | Read at 9d8232950b, not run. read_owner_records raises lifecycle.Refused when rev-parse does not find the marked commit. lifecycle.Refused is its own Exception subclass (line 132). In run_wait the fetch `try` catches waits.Refused, which is a different class. The second `try`, around read_owner_records, catches only OSError and SubprocessError. A failed first fetch in a clone without the commit therefore prints `the wait goes on without the remote`, then leaves the loop, and main turns the Refused into exit 2. That contradicts the docstring `No read that fails ends the wait`. The raise is new in this diff; the base compared stamps and never raised. It is reachable: --resume on another node prints the --wait line with the recorded attendance-tip even when its own read failed. The effect is contained, because it needs a clone without the commit during an outage, it fails closed, and the line can be run again. The fix catches the one new exception at the only looping caller; the call without --wait keeps its refusal, and the loop stays bounded by flow.wait-ceiling. | sound | - | class:one-failed-poll-ends-a-bounded-wait |
| 6 | seams | tools/memory-tree/gen_build_index.py@8ae4e7d1:4523 | high | medium | confirmed | Read at 9d8232950b, not run. cmd_write writes the as-built and library views with write_text before it calls plan(). plan raises Problem, for example on a red relation target, on relation cycles and on a misplaced coverage region. The `if blobs:` block stands after every artifact write, so a Problem, an OSError or a GATE_BOUND kill in between leaves written files with no `rendered` line. render_index_views own then finds no blob for the path, so IV_WROTE stays empty and the path goes to IV_LEFT. write_opening_commit fills OB_PUT only from IV_WROTE, and remove_opening_writes gives back only OB_PUT. The verb's own write therefore stays in the tree and is reported as another process's change. A plain `git switch` back can also refuse where that view differs between the two commits. The base restored tracked files with `read-tree --reset -u`, so this diff introduced it, and help/open-build.md still says a failed render ends with the tree put back. I grade it below the finder because only regenerable views are left behind, no user work is lost, and it needs a render that fails after a view moved. The fix is right: run_bounded captures stdout to a file, so lines flushed at each write survive a failure or a kill, and a line printed before a write that never happened is harmless because the consumer walks only changed paths and compares blobs. | sound | - | new:writes-reported-only-on-the-success-exit |
| 7 | seams | tools/unattended/unattended.sh@415422f7:17506 | medium | - | refuted | Pre-existing. print_confirm_lines at the base 343ece0c (line 17374) already passes `$(read_utc_now)` as the mark, byte for byte as at 9d8232950b (line 17506). The diff of unattended.sh touches neither that function nor that call, and an instant is still compared with `written-utc >= since` as before. The diff neither introduced this comparison nor made it reachable. Round 1's item 5 was about a record releasing an `attend` hold, and both of the hold's callers now pass the ref's mark. The sentence removed from STOPS.template.md stood in the bullet on the `attend` hold, not on confirmations. The wait here also releases nothing: the close reads the confirmations again when it runs. | sound | a-spelling-change-strands-its-readers | - |
| 8 | seams | tools/runtime/lifecycle.py@95d0d1bb:610 | medium | - | refuted | duplicate of id=5: the same uncaught lifecycle.Refused from read_owner_records in run_wait's second `try`, with the same consequence and the same fix. The mechanism itself is real, as confirmed under id 5. | sound | - | - |
| 9 | verification | tools/runtime/run.py@fb814eae:555 | high | medium | confirmed | The `runtime selftest` guard in tools/gate-legs.json, and its source row in tools/govkit/registry.toml, lists runtime, policy, memory-tree, loop, playbook, roles, runlog and memory-recall. It has neither `{prefix}/unattended/` nor `.claude/skills/`. selftest.py run_fixture_modules is what runs `run.py --fixture`, and run_plant_skill_answers reads the installed build and unattended Skills. RUN_SKILLS and the plant are new in this diff, and the guard was not changed. The sibling runtime fixture legs do guard `{prefix}/unattended/`. No other tool names these answers as a check. An edit to the unattended template and its render alone therefore skips the plant on a scoped bar. Graded medium, not high: remote-ci.yml runs GATE_FULL=1 on push, and the pre-push hook forces a full run at a bounded lag, so the miss is a late signal and not a permanent one. The fix selects the leg for every file the comparison reads. The guard must be edited in the registry row as well as in the manifest. | sound | - | class:held-suite-guard-misses-a-sibling-kit |
| 10 | verification | tools/runtime/run.py@fb814eae:571 | medium | medium | confirmed | check_skill_answers adds a key only when SKILL.md is a file. The verdict is `bool(home) and not any(missing.values())`, which is True for {} and for a dict with one Skill. The unit's ledger states that a home holding neither prints `so nothing was compared` and passes. selftest.py run_fixture_modules prints only the module's last output line, so that wording never reaches the bar. With one Skill missing, the message names only the one found and flags no absence. The state needs a wrong or stray home or a renamed folder, and both Skills are installed here today, so the effect is contained. Requiring each Skill whose owning kit is installed, plus an absent-Skill case, closes both the empty and the partial population. | sound | - | class:vacuous-any-over-an-empty-input |
| 11 | verification | tools/memory-tree/gen_build_index.py@8ae4e7d1:4523 | medium | medium | confirmed | A grep for `--blobs` under tools finds the implementation, the README, a comment, the driver's call and the stub in unattended.test.sh. The only new generator arm calls derive_blob_name on one file. Every selftest call of the generator uses plain `--write`. The stub prints its own `build-index: rendered <blob> <path>` line, so the real `written` map, the orphan `-` line and the wording the driver parses are untested. In render_index_views under `own`, a changed path with no matching reported blob goes to IV_LEFT and is not staged, as claimed. The fix covers one stale view and one orphan, but `written[rel]` is filled in two separate loops: the as-built and library views, then plan()'s artifacts. One stale view exercises only one of them, so the other could stop reporting unseen, and the claim names that population. | instance | - | class:consumer-armed-against-a-stub-of-its-producer |
| 12 | verification | tools/runtime/lifecycle.py@95d0d1bb:597 | medium | medium | confirmed | lifecycle_fixture.py calls `--tip` only after records exist and never passes `--since none`. The suite's hold arm writes a record first and asserts a commit after `--since`. The `--open-build --attended` arms assert neither the `attendance-tip` fact nor the `--since` value. If `since == NO_TIP` stopped matching, `written-utc >= 'none'` would be false for every stamp, so the owner's first record would never release the hold, and no arm would go red. One half of the impact is overstated. An empty line from `--tip` makes check_hold_condition return 1, so the `--attended` arm expecting `0 HELD attend` with no attendance ref would go red. The `none` release path is still untested, and it is the first hold in a new repository. The proposed assertions cover printing, reading and recording the mark. | sound | - | class:filter-term-no-fixture-reaches |
| 13 | verification | tools/unattended/unattended.sh@415422f7:1459 | medium | medium | confirmed | Read at 9d8232950b. read_hold_mark (tools/unattended/unattended.sh@415422f7:1457-1460) falls back to held-at. check_hold_condition (1435-1436) refuses when --tip fails or prints nothing. Check 55 (11664) appends HC_SAID. All three are new in this diff. git grep finds `attendance-tip` nowhere in unattended.test.sh. The attend arms at 14110-14132 hold only with a live remote and the fact present, or with resolve_runtime_tool stubbed to fail, and the origin is made unreachable only for a --resume. lifecycle_fixture.py tests the tool's stamp marks, not the driver's fallback. tools/runtime/lifecycle.py@95d0d1bb:662 does refuse an empty --since, so a broken fallback would leave an older hold stuck, as claimed. The effect is contained: the code as written reads correct and only its proof is missing. | sound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 14 | verification | tools/unattended/unattended.sh@415422f7:21397 | medium | medium | confirmed | tools/unattended/unattended.sh@415422f7:21393-21397 is new in this diff: a merge-tree exit above 1 sets `why`, and the function then prints the NOTE and returns 0 before check_work_recorded. The base has no merge-tree call in the driver and judged such merges by comparing parents. The string `its own merge of the two sides` and any merge-tree stub are absent from unattended.test.sh, and --check-pushed is handed no merges, so nothing later judges it. I found no declared git version floor in tools/, README.md or WIRE-INTO-PROJECT.md. The pass is said and matches the function's stated rule, so the effect is contained. On the fix: its first option, treating every path in `mine` as in `ours`, refuses an honest auto-merged file again on that path, which is the round-1 defect this repair closed. Only the alternative it offers, keeping the said pass and adding an arm, is safe. | unsound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 15 | verification | tools/unattended/unattended.test.sh@9adf0ca2:14048 | medium | medium | confirmed | At 9d8232950b, tools/unattended/unattended.sh@415422f7:11664 prints `where the runtime kit is installed and the remote answers, because that kit writes the owner's record there`, while tools/unattended/unattended.test.sh@9adf0ca2:14048 still expects `where the runtime kit is installed, because that kit writes the owner's record`. A fixed-string search for the old text at that sha matches only the test line, so the `hit` must fail. The base driver printed the old text, so this diff caused it. The later commit 35e5c269ae corrects the needle, but that is outside the reviewed range. It is a contained red suite arm, not wrong driver behaviour. | sound | - | class:arm-literal-strands-on-message-edit |
| 16 | verification | tools/unattended/unattended.sh@415422f7:21238 | low | low | confirmed | print_tip_note (tools/unattended/unattended.sh@415422f7:21234-21242) is new and has three causes. The suite asserts only the third, through _wr_note, and read_wr_blind always unsets GOV_DEFAULT_BRANCH. `holds no ref for the default branch` appears in no test, and no arm reaches this function's RR_WHY branch. Both are reachable, but they change only the wording of a NOTE, not the verdict. The proposed arm covers the no-ref branch and leaves the RR_WHY branch the finding also names without one. | instance | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 17 | intent | tools/unattended/unattended.sh@415422f7:12331 | high | high | confirmed | Read write_opening_stage (12324-12340) and check_opening_writes (7954-8031) at 9d8232950b. Every moved path not in IV_WROTE goes to the `paths` form. That form skips this build's own folder, admits any existing file under another build's folder, .claude/settings.json, .claude/hook-packs.json and in-place generated outputs into `need`, then returns 0 at `[ "${4:-}" != paths ] \|\| return 0` without comparing bytes. A file another process `git add`s has no unstaged diff, so render_index_views puts it in neither h0, `dirty` nor IV_LEFT, and nothing names it. The byte check before the commit runs only under `[ -n "$later" ]`. Under published, write_branch_push runs before verb_preflight. run_attended_hold uses the same function. The only staged-foreign arm (test line 6619) stages tools/x.sh, which the name rule already refuses. This contradicts VERBS.template.md ('a path such a process staged stops the commit') and help/open-build.md. It needs a concurrent writer, so the path is narrow. Fix: the direction is right, but the literal rule refuses honest openings. (a) On an attended reopen, preflight rotates the finished record with `git mv` (12909), so the stage holds a new archive path that is neither the run record nor in OB_PUT. (b) OB_PUT for the README is a --no-filters blob, while the staged blob passes git's clean filter, so a CRLF README under core.autocrlf never matches. | unsound | - | class:invariant-held-on-one-admission-path |
| 18 | intent | tools/unattended/unattended.sh@415422f7:12423 | medium | medium | confirmed | In cmd_write the as-built and library views are written first, then plan() runs, and plan() can raise Problem (cycles, red targets and others). The `rendered` lines print only after every write and orphan removal. A raise, a failed write or run_bounded's timeout kill in that window leaves files written with no line printed. In render_index_views such a path is not in h0 and has no blob, so it goes to IV_LEFT and never to IV_WROTE. OB_PUT, filled only from IV_WROTE, omits it. remove_opening_writes then restores the index and not the file, and its last line attributes the file to 'what another process changed meanwhile'. The base version restored these with `read-tree --reset -u $OB_TREE`, so this is a regression, and it contradicts help/open-build.md, which lists a failed render as ending with the tree put back. No user bytes are lost, since the files are generated. Fix: run_bounded captures stdout to a file and the parse runs whatever the exit code. IV_WROTE is filled only for paths that actually moved, so a line printed and flushed before a write that never happened does no harm, and a half-written file is named as not put back. Before the write is the better of the two orders offered. | sound | - | new:writes-reported-only-on-the-success-exit |
| 19 | intent | tools/unattended/unattended.sh@415422f7:12522 | medium | medium | confirmed | Judged from the code and git's documented two-tree merge table; not executed, because the write guard refused my probe. Cutting the branch: H=one, I=two, M=two, not clean is case 19, 'keep index', so the switch succeeds with `three` in the worktree. Going back: H=two, I=two, M=one, not clean is case 21, 'fail', so the plain `git switch` at the put-back refuses. The code then records 'HEAD, the index and the branch' as not put back. The `moved` repair is reached only when `at` was emptied by a successful switch, so it never runs. No second process is needed: check 114 itself refuses a foreign path like this, which produces the stop. The user stays on branch/<slug>, and the original index survives only in OB_DIR/index. The base version moved HEAD as a ref and restored with read-tree, so this is a regression. Nothing is lost and the state is recoverable. Fix: with the worktree set to the index version the switch meets case 20 and passes, and writing the kept bytes back afterwards restores `three`. read_path_blob and write_path_back already handle an absent file. The byte comparison must happen before the switch, as proposed. | sound | - | new:forward-step-admits-what-its-undo-refuses |
| 20 | intent | tools/runtime/lifecycle.py@95d0d1bb:660 | low | low | confirmed | lifecycle.py line 660 at 9d8232950b still reads `--wait goes with --since <utc>, and never with --cached`. The same diff changed the usage line to `--since <mark>`, the docstring and the next refusal to accept a commit, `none` or a UTC stamp. The line itself is unchanged, but this diff made it stale. It is message text only, with no effect on behaviour. A grep of the file for `since` shows no other line left with the old `<utc>` form, so the one-word change covers it. | sound | - | class:amendment-leaves-its-other-half-standing |
