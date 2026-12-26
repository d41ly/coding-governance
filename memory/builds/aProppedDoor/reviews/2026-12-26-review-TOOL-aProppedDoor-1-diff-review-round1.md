**Serves:** diff-review TOOL-aProppedDoor-1 TOOL-aProppedDoor-2 TOOL-aProppedDoor-3 TOOL-aProppedDoor-4 TOOL-aProppedDoor-5 TOOL-aProppedDoor-6 TOOL-aProppedDoor-7 TOOL-aProppedDoor-8
**Caused-by:** TOOL-aProppedDoor-1

# aProppedDoor — Tier-2 closing diff review, round 1

*2026-12-26. Subject: the build aProppedDoor, eight units under one rule: every build opens as a run, and asking to
attend one adds pause points to it. No per-pass review was made, so the seams between units were judged too. Roles:
finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

**Range reviewed: `b6ce1ea539aae838f5cdd45623970f3d264f2820...343ece0ca76a342844e3238e0974b72121f65314`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER. The 18 confirmed findings describe 15 defects: four HIGH, ten MEDIUM and one LOW. Three of
the HIGH items are in `--open-build`. A stopped opening can delete a file that was ignored when it started (item 1),
it can overwrite an edit saved while it ran (item 2), and an opening can commit, and even push, a file nobody judged
(item 3). Each of those three needs a narrow state: a changed `.gitignore`, or a second writer in the same tree. The
fourth HIGH item is a seam between units 4 and 7. Where no supervisor starts, `run.py` names the session as the
driver, and the `/build` Skill tells that session to drive nothing (item 4). Items 1, 2 and 7 were established by
reading the code. The write guard refused the scratch reproductions that were tried, so nobody has seen them happen,
and the arm each fix asks for is the first observation.

## Review shape

Intensity full, raw 19, confirmed 18, refuted 1, merged 0, unverified 0 (0 uncertain), precision 0.95.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 5 | 4 | 1 | 0 | 0 | 0 | 0.80 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

The adjudicated tally, both ways:

| counted by | BLOCKER | HIGH | MEDIUM | LOW | total |
|---|---|---|---|---|---|
| item | 0 | 4 | 10 | 1 | 15 |
| raw confirmed finding | 0 | 7 | 10 | 1 | 18 |

Every finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 died. Skeptic batches: 5/5 returned, 0 died.
- Verdicts: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0
  duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 8 judged sound, 3 judged unsound, 7 judged instance-only (each cures the cited instance
  and leaves its class standing), 0 with none proposed, 0 not judged.
- Severity on confirmed findings: 0 ungraded by the skeptic, 3 re-graded by the skeptic.
- Unverified findings: 0 answered uncertain by a skeptic, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: no spec was supplied; `context` was the caller's statement.
- Checklist: 122 items, acquired by the harness from
  `--for-diff b6ce1ea539aae838f5cdd45623970f3d264f2820..343ece0ca76a342844e3238e0974b72121f65314`, each assigned to
  exactly one of 5 lenses: security 25, correctness 25, seams 24, verification 24, intent 24.
- By design: 2 invariants from the checklist's by-design block.
- Refuted findings shown: 1. Same-address pairs shown: 0.
- Dispositions: `unclassed` is refuse, with 122 class slugs handed from the checklist and 260 leg names read from
  `tools/gate-legs.json`.

## Findings

### 1. HIGH — a refused opening deletes a file that was ignored when it started

**Findings:** 1 (HIGH)

**Where:** `tools/unattended/unattended.sh@237243eb:12431` · `tools/unattended/unattended.sh@237243eb:12329` ·
`tools/unattended/unattended.sh@237243eb:12331`

**What is wrong.** `write_opening_commit` records the tree as found (`OB_TREE`) with `git add -A`, under the
`.gitignore` of the branch the user stands on. An ignored file such as `.env` is therefore not in it. In `in-place`
mode, on the default branch, the verb then cuts `branch/<slug>` at the advertised tip and names the tree again
(`OB_JUDGED`), now under that tip's `.gitignore`. Where the tip dropped or narrowed the pattern, `OB_JUDGED` holds the
file. Check 114 refuses it with `no renderer of an opening writes it`, so the stop is certain. `remove_opening_writes`
then makes the index name the file (`read-tree --reset $OB_JUDGED`) and runs `git read-tree --reset -u $OB_TREE`. That
step removes from the worktree every path the index holds and `OB_TREE` lacks.

**Consequence.** Local secrets, a local config or untracked build data are deleted. The verb still prints
`the tree, the index and the branch are as it found them`. The only copy left is an unreferenced blob in the object
store, and nothing names it. The path is narrow: a stale local default branch, and an advertised tip whose `.gitignore`
no longer covers the file.

**Fix (the skeptic's class-level fix; the finder's was judged INSTANCE-ONLY).** Before `read-tree --reset -u`, list
every path the CURRENT index holds and `OB_TREE` lacks. Subtract the paths in the tree of `OB_FROM` and the paths this
verb itself wrote: the registry, and the views the generator reports writing. Run `git rm --cached` on the rest, so
their worktree files stay, and name them in the closing line. When writing it, note that `git rm --cached` refuses a
path whose staged blob differs from both HEAD and the worktree (the class
`git-rm-cached-refuses-a-diverged-index-blob`). A refusal there must stop the restore, because a swallowed one lets
the `-u` step delete the file.

The finder's proposal compares only `OB_TREE` with `OB_JUDGED`, so it cures the cited instance alone. It misses an
untracked file that appears during the render, which `render_index_views` stages and the same step then deletes.

**Left-shift gate.** Two arms in the `--open-build` block of `tools/unattended/unattended.test.sh`. In the first,
local main ignores `.env`, origin/main's `.gitignore` does not, `.env` exists, and the opening is refused at check
114. In the second, a generator stub drops an untracked file and the opening then stops. In both, the file must still
hold its bytes. See each red before the fix.

**Disposition:** `class:destructive-step-before-its-precondition`

### 2. HIGH — putting a stopped opening back overwrites edits made while it ran, and can delete a second session's branch

**Findings:** 2 (HIGH), 6 (HIGH)

**Where:** `tools/unattended/unattended.sh@237243eb:12431` · `tools/unattended/unattended.sh@237243eb:12433` ·
`tools/unattended/unattended.sh@237243eb:12324`

**What is wrong.** `OB_TREE` is taken at the start of the call. Check 114's render, the registry write, the view
render (80 to 90 s, DERIVED from the spec) and the commit hooks all run before a stop can happen.
`remove_opening_writes` then runs `git read-tree --reset -u "$OB_TREE"`, which rewrites any tracked file whose bytes
are not the index's and does not abort on lost changes. Nothing checks first whether the tree moved. The function's
comment and the spec's `Putting it back` section cover only untracked files that arrive meanwhile. Line 12433 then
force-deletes `branch/<slug>` without checking that it still points at `OB_FROM`.

**Consequence.** An editor save, or another session's edit, made in those minutes is reverted to the earlier bytes,
and no tree, index or stash holds a copy. The verb prints that the tree is as it found it. With two sessions on one
tree, the first one's restore also moves HEAD back and deletes the branch, including an opening commit the second
session made on it. An ordinary commit-hook refusal is enough to reach the restore; the loss also needs the concurrent
write.

**Fix (the skeptics' class-level fixes; both finders' proposals were judged INSTANCE-ONLY).** The three parts fit
together:

- **Detect the foreign edit (finding 2).** Before the `-u` step, take two lists after the refresh: worktree against
  index, and index against `OB_JUDGED`. Subtract only the paths this verb wrote: the registry, the README that got the
  spec-audit line, and the views the generator reports writing. Leave every remaining path's worktree bytes untouched,
  by restoring only the verb's own paths and the branch-switch paths, and name the ones left.
- **Exempt no path by its name (finding 6).** The verb records the blob it last wrote for each path. Any path whose
  worktree bytes differ from both the index and that recorded blob stops the restore at the `could not put back` exit,
  the README, the registry and the generated views included. Run this check before HEAD or the index moves.
- **Keep a moved branch (finding 6).** Delete it with `git update-ref -d refs/heads/branch/<slug> $OB_FROM`, and do not
  move HEAD back when that branch's tip is no longer `OB_FROM`.

Read together, a path the verb wrote is subtracted in the first part only while its bytes are still the blob the verb
recorded. The second list of the first part is needed even with the second part in place. An edit made during the
render is staged by `render_index_views` itself, so comparing the worktree with the index shows no difference for it.

The finders' proposals cure the cited instance alone. Finding 2's compares only the worktree with the last index, which
misses that staged edit. Finding 6's exempts every path the verb wrote, which leaves the likeliest victims, the build
README and the registry, open to being overwritten.

**Left-shift gate.** Three arms in the `--open-build` block of `tools/unattended/unattended.test.sh`: a commit-msg hook
that edits a tracked file and exits 1; an edit made while the generator renders, followed by a stop; and a branch tip
moved before the stop. The edit and the moved branch must survive. See each red before the fix.

**Disposition:** finding 2 `class:destructive-step-before-its-precondition` · finding 6
`class:destructive-step-before-its-precondition`

### 3. HIGH — an opening can commit and push a file nobody judged

**Findings:** 3 (HIGH)

**Where:** `tools/unattended/unattended.sh@237243eb:12379` · `tools/unattended/unattended.sh@237243eb:12244`

**What is wrong.** `render_index_views` stages every path that became dirty or untracked during the render, not only
what the generator wrote. `write_opening_commit` asks `check_branch_carried` again only when `later` is set, and that
is set only when a declared generator output had already changed before the render. In an ordinary first opening
`later` is empty, so whatever another process saved during the render is staged and committed with no check 114.
`run_attended_hold` renders and commits the same way with no judgement at all.

**Consequence.** Another session's product file, or an untracked secret, lands in `records(<slug>): the build opens`.
Under `ANCHOR_SCOPE=published` the commit is pushed before preflight's check 114 looks at it, so the refusal comes after
publication. On a reopening, preflight does not ask check 114 at all. Check 123 in the commit-msg hook narrows this, but
only for builds opened on or after `RUN_RECORD_CUTOFF`. That key ships blank, gov's own value is 2026-12-28, and the
hook may not be wired. Check 123 also admits files in another build's folder. The path needs a concurrent write.

**Fix (the skeptic's corrected fix; the finder's was REJECTED).** Make the opening stage only what the render wrote.
Before `git add`, pass the newly dirty and untracked paths through `check_opening_writes` in its `paths` form, together
with the list of files the generator reports writing. Leave every other path unstaged and untouched, and name it in the
output. Apply this in both `write_opening_commit` and `run_attended_hold`. Then judge the final `git write-tree`
unconditionally in the `paths` form before `write_opening_stage`, and keep the full render for the `later` case.

**Left-shift gate.** An arm in the `--open-build` block with a generator stub that also drops `tools/x.sh`: the file
must be absent from the commit and still hold its bytes in the worktree. Run the same arm over `--attended`, so that
`run_attended_hold` is reached.

**Disposition:** `class:invariant-held-on-one-admission-path`

### 4. HIGH — `/build` tells the session to drive nothing where `run.py` has just named it the driver

**Findings:** 7 (HIGH), 10 (HIGH), 17 (HIGH)

**Where:** `tools/roles/SKILL.template.md@2156d829:30` · `tools/roles/SKILL.template.md@2156d829:34` ·
`tools/roles/SKILL.template.md@2156d829:39` · `tools/runtime/run.py@c5a2b578:240` ·
`tools/runtime/run.py@c5a2b578:242` · `tools/unattended/SKILL.template.md@004e1475:70`

**What is wrong.** Unit 7 gave `run.py <slug>` two new answers: `this session drives`, and `driver not known`. Its spec
left the Skill's text to unit 4, and unit 4 edited the same step without adding them. Step 5 still says that `run.py`
hands the build to `the node's supervisor, the only driver`, that this session `drives nothing`, and to run
`run.py <slug> --follow`. Stages 3 to 7 say flatly that the supervisor does the work. The only other answer the Skill
names is `hosted in session`. Outside `run.py` and the build's own records, only `help/runtime.md` explains the two new
answers.

**Consequence.** On a node where no supervisor starts, an agent that follows the Skill starts `--follow` and waits. That
loop ends only at `next — none · terminal`, which never comes, because nobody drives. The hosted section is no way out:
it applies only after `hosted in session`, and `--host-act` exits 2 over the `driver session` marker. So an attended
build stalls right after the owner releases it. The path is reachable today: unit 7's ledger records
`this session drives` as the real answer on node a. The printed line also carries the `next.py` command to go on from,
which softens the stall and keeps this below a BLOCKER.

**Fix (the skeptics' class-level fix; findings 7 and 10 were judged INSTANCE-ONLY, finding 17's proposal SOUND).**

- Name every `run —` answer and its next act in both Skills that call `run.py`: step 5 of
  `tools/roles/SKILL.template.md`, and step 7 of `tools/unattended/SKILL.template.md`. Drop `the only driver`.
- On `this session drives`, do not follow. Go on from the printed `next.py` command by the verbs guide's
  `While it runs`, with `mode: 'unattended'` and the recording verbs, and mint no hosted act.
- On `driver not known`, run the verb again. Step 7's `once` must allow that.
- State once, before Stage 3, that stages 3 to 7 and the closing table's supervisor cells apply only where the run line
  reads `supervisor`.
- Render both Skills again.

The proposals of findings 7 and 10 cure the cited instance alone. Finding 7's leaves stages 3 to 7 and the closing table
saying the supervisor does the work. Finding 10's leaves step 7 of the unattended Skill naming no answer.

**Left-shift gate.** A check that compares each `run —` answer `run_build` can print with both rendered Skills, and
fails on one that is missing. See it red with one answer removed.

**Disposition:** finding 7 `class:amendment-leaves-its-other-half-standing` · finding 10
`class:amendment-leaves-its-other-half-standing` · finding 17 `class:amendment-leaves-its-other-half-standing`

### 5. MEDIUM — an owner's record stamped by a fast clock releases a later attend hold

**Findings:** 4 (MEDIUM)

**Where:** `tools/runtime/lifecycle.py@59c1b0c5:582`

**What is wrong.** `read_owner_records` accepts any record of the build whose `written-utc` is at or after `since`.
The owner's node stamps `written-utc` and the holding node stamps `held-at`. No clock offset is applied and there is
no upper bound. A record written BEFORE the hold, on a node running N seconds fast, therefore satisfies a hold taken
within those N seconds. A confirmation of another gate counts too, since any record of the build matches.

**Consequence.** `--resume` takes the run over with no answer from the owner to this hold, which is the one thing the
attend hold exists to prevent. The spec says an older record releases nothing. It considers only an owner's clock that
runs behind, which fails closed, and it missed the fast case. The effect is contained, because it needs clock skew and
an owner record of the same build shortly before the hold.

**Fix (judged SOUND by a skeptic).** Order by the ref and not by two clocks. Record the attendance ref's tip as a fact
at `--hold --until attend`, and count only records that are not ancestors of that tip. The tip must be fetched at the
hold, not read from the cache. The finder's lesser option, rejecting a record stamped later than now and applying the
measured clock offset, would not cure it alone. The spec's `Alternatives rejected` turned this ordering down as
covering `only a clock that runs behind`, so the fix amends that passage of TOOL-aProppedDoor-3's spec with it.

**Left-shift gate.** A `runtime lifecycle fixtures` case: a record written before the hold with `written-utc` =
`held-at` + `60 s` must leave `--since` at exit 1.

**Disposition:** `new:two-clocks-order-one-pair-of-events`

### 6. MEDIUM — another session's words can opt a build into the spec audit as the owner's ask

**Findings:** 18 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@237243eb:12399`

**What is wrong.** Unit 4's kickoff puts another session's opening whole under `## The prompt`, and says such an
opening decides nothing. `read_audit_ask_record` joins every quoted line of that section, never looks at who wrote it,
and matches the bare text `spec-audit:`. `write_audit_opt_in`, new in this diff, then writes the README key itself and
prints `asked for in <record>`. Check 89 admits it, because it uses the same reader. aCarriedStop's committed prompt
record already has the triggering shape: it opens `Background (from the session that started this one):`, and its next
line says that `spec-audit:` was DROPPED from another build.

**Consequence.** A build opened by prompt is opted into an audit nobody asked for, recorded as the owner's wish, when a
side session merely mentions the key. That audit chain can also hold dispatch at check 118. The effect is contained and
visible in the printed line.

**Fix (judged SOUND by a skeptic).** In `read_audit_ask_record`, which both callers use, return no ask when the first
quoted non-notice line under `## The prompt` begins `Background (from the session that started this one)`, or when the
record carries the line saying another session wrote it. Print the existing `spec-audit — not taken` line with that
reason.

**Left-shift gate.** An arm with aCarriedStop's prompt record as its fixture, seen red against the present reader.

**Disposition:** `new:unattributed-text-read-as-the-owners-words`

### 7. MEDIUM — check 123 refuses an honest merge in which git combined two edits of one file

**Findings:** 5 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@237243eb:21246`

**What is wrong.** On a merge, `check_staged_work` keeps a path when its staged blob differs from both parents, and
calls that set what the merge itself wrote. A file both sides changed in different places, and git merged cleanly,
also differs from both parents. Nothing compares the index with git's own automatic merge.

**Consequence.** Take a branch that carries an allowed commit with no live run, for example a `Red-fix:` commit that
edits a `tools/` file and adds a record to a landed build. The default branch then changes the same file, and the clean
merge is refused by check 123. The printed remedy cannot be followed, because `--open-build` stops while `MERGE_HEAD`
exists. Nothing is lost, several conditions must meet, and a rebase or a `Red-fix:` trailer on the merge gets past it.

**Fix (judged SOUND by a skeptic).** Compare the index with git's own automatic merge of the two parents
(`git merge-tree --write-tree HEAD MERGE_HEAD`), and keep only the paths whose staged blob differs from that result,
conflicted paths included.

**Left-shift gate.** An arm beside the existing one that slips an extra file into a merge: both sides edit different
hunks of one `tools/` file, and the clean merge must be committed. See it red before the fix.

**Disposition:** `class:a-combined-diff-read-as-what-a-merge-changed`

### 8. MEDIUM — with no default branch known, check 123 passes a landed build's work and says nothing

**Findings:** 8 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@237243eb:21094`

**What is wrong.** `resolve_landed_tip` learns the default branch only from `GOV_DEFAULT_BRANCH` or the local
`refs/remotes/<remote>/HEAD`. With neither, it returns no tip and prints nothing. `read_tree_run` then compares a
`LANDING` record, or a `HELD` one under a hand-off code, with a missing object, and always answers live. The merge
branch of `check_staged_work` also returns in silence.

**Consequence.** In a clone made with `git init` and `git remote add`, or one whose `origin/HEAD` is gone, follow-up
work on a landed build passes `--check-commit` with exit 0. That is the work check 123 exists to refuse. Every other
unanswered question in this code prints a NOTE. The effect is contained to the commit: `.githooks/pre-push` refuses
any push when the default branch is unknown, and names the repair.

**Fix (the skeptic's class-level fix; the finder's was judged INSTANCE-ONLY).** Key the NOTE on an empty `WR_TIP`, not
only an empty `WR_DEF`, and give the cause with its repair: no default branch known, no ref held for it, or no remote
chosen. Print it once wherever the answer depended on the tip: for a judged record at `LANDING` or a hand-off `HELD`,
and at the merge return in `check_staged_work` when `WR_DEF` is empty. In `--check-pushed`, return 2 for it.

The finder's proposal cures the cited instance alone: it leaves the merge return silent, and the case where the branch
is known but no ref for it resolves.

**Left-shift gate.** Two arms in a clone with no `refs/remotes/origin/HEAD`, one for a commit and one for a merge, each
expecting the NOTE.

**Disposition:** `class:degradation-known-but-unreported`

### 9. MEDIUM — the verbs guide still cuts the new worktree from the local default branch

**Findings:** 19 (MEDIUM)

**Where:** `tools/unattended/VERBS.template.md@df9a0666:1427`

**What is wrong.** Unit 1 measures an opening under `LANDER_MODE="in-place"`, which is gov's own setting, against the
advertised tip alone, and moved check 114's printed recipe to that tip. Step 2 of the guide's prompt path still tests
the branch against the default branch, and still cuts the worktree from the LOCAL one.

**Consequence.** When the local default branch holds another build's unpushed commit, a session that follows step 2 is
refused at check 114 for a commit step 2 itself brought in. That path passed before this diff. `--open-build` does not
cut the branch again, because HEAD is already on a new one. Nothing is lost, and the refusal prints a recipe that works.

**Fix (judged SOUND by a skeptic).** In step 2, fetch first and cut from `<remote>/<default>` under `in-place`, and from
the local default branch otherwise. Word the `carries a commit` test against the same tip. Then render
`memory/guides/UNATTENDED-VERBS.md` again.

**Left-shift gate.** An arm that runs the guide's step 2 command as written, in an `in-place` fixture whose local
default branch holds a foreign unpushed commit, and then expects `--open-build` to pass.

**Disposition:** `class:amendment-leaves-its-other-half-standing`

### 10. MEDIUM — no test reaches the code that refuses a hand-edited generated file at an opening

**Findings:** 12 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@237243eb:7989`

**What is wrong.** Rule 5 of `check_opening_writes` runs `regen.py --expected` and reads its `regen: expected` and
`regen: differs` lines. It is the only code that refuses a hand-edited generated file at an opening. The driver suite's
fixture holds no run-gates kit, so every arm returns early at the NOTE branch, and arms 1t-m to 1t-p grade `regen.py`
alone. AC2's driver half rests on one hand run, and no list of arms owed to the close names this one.

**Consequence.** The shipped code is correct today. If its match strings, arguments or status handling drift from
`regen.py`, honest openings are refused, or a weakened branch goes unseen, with every suite green. Most drift fails
closed, which is why the skeptic graded this below the finder.

**Fix (judged SOUND by a skeptic).** In region 3 of `tools/unattended/unattended.test.sh`, add an `in-place` arm whose
fixture seeds the run-gates kit and one toy `kit.toml` row that renders `memory/LIVE.md`. Assert three outcomes. An
honest render gives `preflight OK` with no NOTE. A one-character hand edit gives check 114 naming `memory/LIVE.md` and
`its bytes are not the ones the renderers of the default branch give`. A failing write gives
`the render gave no answer`.

**Left-shift gate.** The arm is the gate. See it red with line 7994 changed to an unconditional `continue`.

**Disposition:** `class:refusal-branch-with-no-arm`

### 11. MEDIUM — no arm holds a run that closed and has not landed as live

**Findings:** 13 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@237243eb:21121`

**What is wrong.** `read_tree_run` calls a `LANDING` record, or a `HELD` one under a hand-off code, finished only when
the landed tip holds it at the same base and phase. No arm covers the opposite case, a record that has not landed and
must read as live. The hand-off half, the `abandoned:` half and the remote-tracking branch of `resolve_landed_tip` have
no arm at all.

**Consequence.** The code reads correctly today. A regression that treats every such record as finished would refuse the
honest commits between a run's close and its landing, and every current arm would stay green.

**Fix (the skeptic's corrected fix; the finder's was REJECTED).** In each arm, commit the changed run record first with
`fixture`, then stage the new file under `build/` as a separate commit under test, so that the parent's record is in the
same state:

- (a) Commit tLive at `LANDING` while main still holds it at `BUILDING`, then add `build/n.md`: expect `0 none`.
- (b) Commit tLive at `HELD` with a `hold-code: owner-landing` line in its Run facts, then add the file: expect a pass.
  Then commit the same record on local main and repeat: expect a refusal reading `finished`.
- (c) Commit a record with a non-terminal phase and `abandoned:` set, then add the file: expect a refusal.
- (d) Give the fixture a remote whose tracking ref holds the `LANDING` record while local main does not: expect a
  refusal.

**Left-shift gate.** The four arms are the gate. See (a) and the first half of (b) red with the base and phase
comparison removed.

**Disposition:** `class:filter-term-no-fixture-reaches`

### 12. MEDIUM — no test covers the hook code that decides whether check 123 runs at a commit

**Findings:** 14 (MEDIUM)

**Where:** `.githooks/commit-msg@cf2c35f4:141`

**What is wrong.** About 50 new lines decide whether the driver starts for a commit with no bound run. They read the
conf, the staged paths, the ids in the message, the merge side and the README's `opened:` date. The driver arms call
`--check-commit` directly, and the arms that run the real hook set no `RUN_RECORD_CUTOFF`. Unit 5's ledger says its AC6
has no arm because no suite owns the hook, yet `unattended.test.sh` already runs it.

**Consequence.** A wrong slug, quote, `MEMORY_ROOT` or date parse means the driver never starts, so work without a run
is committed with no message. The push judges the same commits again, which contains the effect, but its remedy is to
cut a new branch and cherry-pick. The opposite error, starting the driver on every commit, is unseen too.

**Fix (judged SOUND by a skeptic).** Beside the check-123 arms, run `bash "$REAL_ROOT/.githooks/commit-msg"` in a
fixture with the cutoff set and a stub driver that writes a marker file. These start it: a spec in a build past the
cutoff; a unit id in the subject alone; and a `MEMORY_ROOT` other than `memory`, with a single-quoted and a CRLF conf
value. These do not: a commit touching only `help/`; an `opened:` before the cutoff; a blank key; and a merge of main
that gains another build.

**Left-shift gate.** The cases are the gate. See them red with `un_work=1` removed.

**Disposition:** `class:filter-term-no-fixture-reaches`

### 13. MEDIUM — nothing asserts the command the driver prints for the owner to confirm a held gate

**Findings:** 15 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@237243eb:17361`

**What is wrong.** `read_held_gates` now splits the held gates into those the owner confirms and the rest, by matching
the literal `breakpoints: confirm · ` that the loop kit prints. `print_confirm_lines` then prints the owner's
`attend --confirm` command for `--close` and `--phase`. The existing confirm-steps arm checks only the exit code, the
`asked live` line and the decision row. AC6 of unit 3 names this line and was observed only by hand.

**Consequence.** If that string or its parse breaks, attended gates fall into the other group. The refusal then tells
the session to hand off and wait for a disposition record, which no longer releases such a gate. The owner would
follow a way out that does not work, with every suite green.

**Fix (the skeptic's corrected fix; the finder's was REJECTED).** After the `--phase` arm, assert
`for the owner's confirmation`, assert `attend tRun --confirm item.design.exit --repo`, and assert that
`disposition record whose Item` is absent. For `--close tRun` under the same confirm-steps policy, assert
`for the owner's confirmation`, assert `attend tRun --confirm item.design.exit --confirm item.build.exit` without the
trailing `--repo`, and assert that `disposition record whose Item` is absent. In the existing `autonomy = "three-gates"`
close arm, assert that no `--confirm` is printed.

**Left-shift gate.** The assertions are the gate. See the confirm arms red with the `breakpoints: confirm` case arm
removed.

**Disposition:** `class:refusal-branch-with-no-arm`

### 14. MEDIUM — the stops that protect the user's tree in `--open-build` have no arm

**Findings:** 16 (MEDIUM)

**Where:** `tools/unattended/unattended.sh@237243eb:12316`

**What is wrong.** No arm reaches four stops of the verb: the unfinished-merge refusal, the refusal when HEAD holds a
`RUN.md` the tree has lost, a failed cut of `branch/<slug>`, and the `could not put back` report. No arm starts from a
detached HEAD, so the `update-ref --no-deref` restore never runs either.

**Consequence.** The guards read correctly today. The verb rewrites the user's tree and moves HEAD, so if one regressed,
an opening could commit a half-finished merge or the removal of a live run's record, or leave the user off their commit.
No suite would go red.

**Fix (the skeptic's class-level fix; the finder's was judged INSTANCE-ONLY).** Add five arms in region 3 that compare
`read_ob_state` before and after:

- a `git merge --no-commit` in progress;
- a committed `RUN.md` deleted from the tree;
- an existing `branch/tBr` while on main;
- a detached HEAD with a stray file, so that check 114 stops after the branch is cut;
- a failed restore: a pre-commit hook creates `.git/index.lock` and exits 1. Expect exit 1, the `could not put back`
  line naming the tree and the index, and the saved index still present at the path that line prints. Then remove the
  lock and the hook.

The first four expect exit 1, the named reason and an unchanged state. They are the finder's proposal, and alone they
cure the cited instance only, because none of them reaches the `could not put back` report.

**Left-shift gate.** The arms are the gate. See each of the first four red with its guard line removed, and the fifth
red with `rm -rf "$OB_DIR"` moved above the `left` test. Items 1 and 2 change this restore, so write these arms with
their fixes.

**Disposition:** `class:refusal-branch-with-no-arm`

### 15. LOW — two texts still say the hosted path uses the attended mode

**Findings:** 11 (LOW)

**Where:** `help/runtime.md@ee10dfd8:1036` · `tools/runtime/run.py@c5a2b578:57`

**What is wrong.** Both say the hosted path still runs the build harness's attended mode and loses its checks. The
`/build` Skill now says a build with a run, which every opened build is, passes `mode: 'unattended'` in each harness
call. Units 4 and 7 edited these files side by side, and only the Skill moved.

**Consequence.** A reader of the help page or the docstring expects a mode that now holds only for a build with no
run. No code reads either sentence.

**Fix (judged SOUND by a skeptic).** In both places, say that a hosted build with a run uses `mode: 'unattended'`, and
that only a build with no run uses the attended mode and loses its checks.

**Left-shift gate.** No existing leg fits a prose claim about a mode. File it in the bug-class checklist under the class
below, with the tell: when a mode's condition changes, search every text that names the mode.

**Disposition:** `class:restated-rule-drops-its-other-arms`

## Twins

None flagged. The one refuted finding, 9, names the same comparison in `tools/runtime/lifecycle.py` as item 5, with
the opposite failure. It says that an owner's clock running BEHIND keeps a hold that should end. The spec states that
case and accepts it, because it fails closed. Item 5 is the clock running AHEAD, which fails open and which the spec
never considered. They are two defects, so there is no pair to flag.

review-shape kind=diff-review round=1 intensity=full at=synth raw=19 confirmed=18 refuted=1 merged=0 unverified=0 blocker=0 high=7 medium=10 low=1 agents=11 out-tokens=153164 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=7 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/unattended/unattended.sh@237243eb:12431 | high | high | confirmed | Read from the code; not run, because scratch-guard refused my scratch-repository reproduction. OB_TREE (12324) comes from `git add -A` in read_worktree_tree, run under the old branch's .gitignore. With LANDER_MODE in-place on the default branch, OB_FROM is ASHA. After the switch at 12329, OB_JUDGED (12331) is built under the new tip's .gitignore and takes in the file that was ignored before. check_opening_writes answers `no renderer of an opening writes it` for such a new path, so the stop is certain, not a chance. remove_opening_writes then runs `read-tree --reset OB_JUDGED`, so the index names the file. It next runs `read-tree --reset -u OB_TREE`, which removes from the worktree every index path the target tree lacks. The spec's own probe says this step `removed a rendered file`. The final line still claims everything is as found. The path is narrow: a stale local default branch, plus an advertised tip that dropped or narrowed an ignore pattern. The fix states the right principle. Its concrete list compares only OB_TREE with OB_JUDGED, though. It misses an untracked file that appears during the render, which render_index_views stages and the same `-u` step then deletes. | instance | - | class:destructive-step-before-its-precondition |
| 2 | security | tools/unattended/unattended.sh@237243eb:12431 | high | high | confirmed | OB_TREE is taken at 12324. The check 114 render, the bind, the view render and the commit hooks all run before a stop can reach remove_opening_writes. At 12430-12431 the index is refreshed and `git read-tree --reset -u OB_TREE` runs, with no check for worktree changes made since the snapshot. With `--reset -u`, git rewrites an entry whose worktree file is not up to date, even when the index already matches the target, and it does not abort on lost changes. A tracked file saved in that window is therefore overwritten, and the verb prints that the tree is as it found it. The function's comment and the spec's `Putting it back` section cover only untracked files that arrive meanwhile. The path is narrow, since it needs a concurrent edit and a stop, but the edit is lost. The fix compares the worktree with the index the verb last wrote. A tracked edit made during the render is staged by render_index_views itself (its `post` list less `h0`), so that comparison shows no difference and the edit is still overwritten. | instance | - | class:destructive-step-before-its-precondition |
| 3 | security | tools/unattended/unattended.sh@237243eb:12379 | high | high | confirmed | render_index_views stages every path in `post` that is not in `h0`, so any file another process edits or creates during the render is staged. write_opening_commit asks check_branch_carried again only when `later` is set. CB_LATER is set only when a path already changed is a declared output of the generator. Under ANCHOR_SCOPE=published, write_branch_push runs before verb_preflight, so its check 114 comes after publication. On a reopening the run-state file exists, `_pf_first` is empty, and preflight does not ask check 114 at all. One mitigation narrows this: the commit-msg hook's check 123 refuses a path outside the build folders for a build opened on or after RUN_RECORD_CUTOFF. That key ships blank in the example conf, gov's own value is 2026-12-28, and the hook may not be wired. Check 123 also passes files in another build's folder. So the path stays open but needs a concurrent write. The fix is unsafe in two ways. Refusing after the foreign path is staged sends control to remove_opening_writes, whose `read-tree --reset -u OB_TREE` then deletes or overwrites that other session's file. Also, refusing every path outside the declared outputs would stop honest openings: gov's GENERATED_INDEXES declares only one as-built path, while the render also moves the build's own README region. run_attended_hold renders and commits the same way with no judgement, and the fix does not reach it. | unsound | - | class:invariant-held-on-one-admission-path |
| 4 | security | tools/runtime/lifecycle.py@59c1b0c5:582 | medium | medium | confirmed | read_owner_records (579-582) keeps any record of the build whose `written-utc` string is >= `since`. write_attendance stamps `written-utc` from time.time() on the owner's node, and run_hold stamps `held-at` from the holding node's clock. Neither applies an offset, and there is no upper bound. check_hold_condition_met releases an `attend` hold on that command's exit 0 alone. A record written before the hold on a node N seconds fast therefore releases a hold taken within those N seconds. The spec says an older record `releases nothing` and discusses only an owner's clock that runs behind. It rejected comparing the ref's tip on the ground that it would `cover only a clock that runs behind`, so the fast case was missed and is not by design. The effect is contained, because it needs clock skew and an owner record of the same build shortly before the hold. The primary fix, ordering by ancestry on the ref, removes the clock comparison for both users of the reader (`--resume` and the `--wait` line). The tip must be fetched at the hold, not read from the cache. The `at the least` fallback alone would not cure it. | sound | - | new:two-clocks-order-one-pair-of-events |
| 5 | correctness | tools/unattended/unattended.sh@237243eb:21246 | high | medium | confirmed | Confirmed from source; my scratch git probe was blocked by the write guard, so nothing was executed. In check_staged_work, raw is diff-tree MERGE_HEAD..index and mine is diff-tree HEAD..index, and a path enters WR_PATHS when it is in both. A file both sides changed in different hunks and git merged cleanly has a blob equal to neither parent's, so it is in both lists. No comparison with git's own automatic merge exists. For a carried build with a finished run and no live run in the commit, check_work_recorded hands a tools/ path to check_opening_writes, which returns 1 with 'no renderer of an opening writes it', so check 123 refuses. git merge runs commit-msg. The printed remedy is closed: write_opening_commit stops on MERGE_HEAD. Spec 5 section 4 means to refuse only 'a product file slipped into the merge', so this is not by design. Graded medium because it needs several conditions together, loses nothing, and a rebase or a Red-fix: trailer on the merge gets past it. Fix: merge-tree --write-tree reproduces the automatic merge, and conflicted paths still differ because its tree holds the marker blobs. It cures every clean auto-merge and still catches a slipped-in file. | sound | - | class:a-combined-diff-read-as-what-a-merge-changed |
| 6 | correctness | tools/unattended/unattended.sh@237243eb:12431 | high | high | confirmed | Confirmed from source; my scratch git probe was blocked by the write guard, so this rests on the code and git's documented semantics. OB_TREE is taken at the start of write_opening_commit. The switch, the bind-readme call, the render and the commit hooks run after it, and help/open-build.md says the call takes minutes. remove_opening_writes then runs `git read-tree --reset -u "$OB_TREE"`, which rewrites any tracked file whose bytes are not the index's. No comparison of the worktree with the index comes before it. An edit made in that window to a tracked file is lost and is in no saved tree or index, yet the verb prints that the tree is as it found it. The branch is deleted with `git branch -q -D` and no check that its tip is still OB_FROM. This is data loss, on a narrow path: a concurrent edit plus a stop before the commit. Fix: the compare-and-delete of the branch is right. The exemption for any path the verb wrote leaves the likeliest victims exposed: the build README, which gets the spec-audit line, and the registry. The verb stages those writes at once, so a later difference from the index there is somebody else's edit, and the exemption would still overwrite it. | instance | - | class:destructive-step-before-its-precondition |
| 7 | correctness | tools/roles/SKILL.template.md:34 | high | high | confirmed | Confirmed. run.py run_build now prints `this session drives` or `driver not known`, and in the first case starts no supervisor. Step 5 of tools/roles/SKILL.template.md still says run.py hands the build to 'the node's supervisor, the only driver', that this session 'drives nothing', and to use --follow until the terminal line. The only alternative it names is `hosted in session`. A grep finds the two new outcomes only in run.py and help/runtime.md. Spec 7 line 41 leaves the Skill's text to unit 4, whose diff of that file did not add them. run_follow loops until the tail starts with `next — none · terminal` and never checks that a supervisor exists, so with nobody driving it does not end. Spec 7 says this node itself reads that outcome. The run line does name next.py, which softens it, but the Skill's standing instruction contradicts it. Step 7 of the unattended Skill only says to run the verb. Fix: it repairs step 5 and the unattended Skill, but stages 3 to 7 of the same Skill also state flatly that the supervisor runs each stage and that this session shows --follow, and the closing table says the same. | instance | - | class:amendment-leaves-its-other-half-standing |
| 8 | correctness | tools/unattended/unattended.sh@237243eb:21094 | medium | medium | confirmed | Confirmed for the commit check, with a narrower impact than claimed. resolve_remote_sh sets RR_BRANCH only from GOV_DEFAULT_BRANCH or refs/remotes/<remote>/HEAD. With neither, resolve_landed_tip returns with WR_TIP empty and prints nothing. read_tree_run then compares a LANDING or hand-off HELD record with a missing object, so it always answers live, and check_work_recorded returns 0. The merge branch of check_staged_work returns 0 silently on the empty WR_DEF too. Every other unanswered question in this code prints a NOTE, and spec 5 does not list this one as unchecked. The push half does not escape in practice: .githooks/pre-push refuses any push when neither the remote's HEAD nor GOV_DEFAULT_BRANCH names the default branch, before --check-pushed runs, and names set-head as the repair. So the bad commits are caught later, and the effect is contained to a silent pass at the commit. Fix: printing only when a judged record's phase depends on the tip leaves the silent merge return, which the claim itself names, and the case where WR_DEF is set but neither ref resolves. | instance | - | class:degradation-known-but-unreported |
| 9 | correctness | tools/runtime/lifecycle.py@59c1b0c5:494 | medium | - | refuted | By design. The mechanism is real: read_owner_records compares written-utc >= since with no offset, at tools/runtime/lifecycle.py@59c1b0c5:579-582. But the unit's spec states this exact case and accepts it. Spec TOOL-aProppedDoor-3, 'Leaving the hold': 'The two stamps may come from two clocks. Where the owner's clock runs behind by more than he took to answer, the hold stays, and running the line again ends it.' Its 'Alternatives rejected' names the proposed fix, comparing the attendance ref's tip at the hold, and rejects it because it needs a new fact and a remote read inside --hold 'to cover only a clock that runs behind'. The failure is closed: nothing is released wrongly and no work is lost. The still-held branch of --resume prints the reader's line and then the owner's command again through print_attend_lines (unattended.sh, after 'still held'), so the documented way out is on screen. | unsound | - | - |
| 10 | seams | tools/roles/SKILL.template.md:30 | high | high | confirmed | run_build prints `this session drives` and `driver not known` (tools/runtime/run.py@c5a2b578:240 and 242). A git grep for both strings at the head finds only run.py, help/runtime.md and this build's records, and no Skill, VERBS or PROTOCOL text. Step 5 of tools/roles/SKILL.template.md says run.py hands the build to 'the only driver ... this session is its client and drives nothing', then orders --follow. Stages 3 to 7 say the supervisor runs each stage. The hosted section is 'Followed only when run.py printed `hosted in session`', and --host-act exits 2 over a `driver session` marker. run_follow loops until a terminal tail, so with no supervisor it never ends by itself. The unit 7 ledger (AC5) records `this session drives` as the real answer on node a, so the path is reachable. The printed line does carry `next: python .../next.py`, which softens the stall, but the Skill's text contradicts it. The defect is in scope, because this diff added the new answers and rewrote the step. The fix cures /build, but step 7 of the unattended Skill also says only to run `run <slug>` 'once' and names no answer, which conflicts with `driver not known`, whose line says to run it again. | instance | - | class:amendment-leaves-its-other-half-standing |
| 11 | seams | help/runtime.md:1036 | low | low | confirmed | help/runtime.md:1036 and the docstring at tools/runtime/run.py@c5a2b578:56-57 both say the hosted path still runs the harness's attended mode with its losses. The hosted section of tools/roles/SKILL.template.md now says a build with a run uses `mode: 'unattended'` in each harness call, and keeps `mode: 'attended'` only for a build with no run. At the base the Skill said `mode: 'attended'` because no run-state file existed, so both sentences were true then and this diff made them stale. No code reads either sentence, so only a reader is misled. A grep of tools, help and skills finds no third copy of the claim, so correcting the two places cures it. | sound | restated-rule-drops-its-other-arms | class:restated-rule-drops-its-other-arms |
| 12 | verification | tools/unattended/unattended.sh@237243eb:7989 | high | medium | confirmed | The gap is real. The strings of the rule 5 branch in check_opening_writes appear only in unattended.sh, regen.py, the run-gates README and run-gates.test.sh. unattended.test.sh says its fixture 'holds no run-gates kit, so an index passes by its path with a NOTE', and its one index assertion checks that the bytes were NOT compared. Arms 1t-m to 1t-p run regen.py alone. The spec's test plan and the ledger's list of arms owed to the close name no arm for the caller, so AC2's driver half rests on a one-off hand run. Being owed RED-first does not cover it, because the arm does not exist. I grade it below the finder for two reasons. The shipped code is correct today: the driver's match strings equal what regen.py prints, and AC2 was observed. Also, most drift fails closed: a missing or changed line gives 'the render printed no line for it' and a non-zero exit gives status 2. The likely regression is a refused honest opening, or an edit that weakens the branch unseen, not a silent admission from output drift. The proposed arm covers the admitted, differing and failed-render outcomes, and pass-tree.test.sh already copies regen.py into a fixture the same way, so it is feasible. | sound | - | class:refusal-branch-with-no-arm |
| 13 | verification | tools/unattended/unattended.sh@237243eb:21121 | high | medium | confirmed | I read read_tree_run and the check-123 block. The only LANDING record is tDone, which main holds with the same base and phase. The other records are BUILDING, RUNNING and ABORTED. No HELD or `abandoned:` record appears, and the fixture says it has no remote, so the refs/remotes branch of resolve_landed_tip never runs. Making every LANDING, or every hand-off HELD, read as finished would turn no arm red. The code itself reads correctly today, so this is a contained coverage gap on the close-to-landing path. The fix as written does not catch the regression. check_staged_work passes HEAD as the parent, and answer() turns `finished` into `live` when the parent's record is live. HEAD's tLive is BUILDING, so arm (a) written the way the block's other arms are, with the phase edit uncommitted, stays green with the comparison removed. The refusal expected in (c) never comes, for the same reason. | unsound | - | class:filter-term-no-fixture-reaches |
| 14 | verification | .githooks/commit-msg:141 | medium | medium | confirmed | The narrowing in .githooks/commit-msg (conf parse, staged slugs, message ids, merge side, `opened:` date) is new in this diff and alone sets un_work, without which the driver is not started for an unbound commit. My grep for RUN_RECORD_CUTOFF in the test files finds only pre-push.test.sh and the driver-direct block of unattended.test.sh, whose comment says the hook's narrowing is not checked. The arms that run the real hook set no cutoff. The spec and ledger admit AC6 has no arm because no suite owns commit-msg, yet unattended.test.sh already runs that hook, so an arm is possible. The effect is contained, because pre-push judges the same commits again. The proposed cases cover each input of the narrowing, and the marker-writing stub observes the one thing the block decides. | sound | - | class:filter-term-no-fixture-reaches |
| 15 | verification | tools/unattended/unattended.sh@237243eb:17361 | medium | medium | confirmed | A grep over tools finds the `for the owner's confirmation` text, the print_confirm_lines call and its output only in unattended.sh. The confirm-steps arm in unattended.test.sh asserts the exit code, the `asked live` line and the decision row. If the `breakpoints: confirm` case arm broke, the tags would fall into _og_rest and the printed way out would be a disposition record, which breakpoints.py no longer accepts for such a gate. The loop kit's own fixture pins the printed line, so only the driver's parse and its output are unguarded. The fix's --phase half works. Its `same three` for --close does not: under confirm-steps, --close holds the exits of design, build, test and deploy, and print_confirm_lines puts one --confirm per tag on a single line. `--confirm item.design.exit --repo` is therefore never printed there, and that arm would be red on correct code. | unsound | - | class:refusal-branch-with-no-arm |
| 16 | verification | tools/unattended/unattended.sh@237243eb:12316 | medium | medium | confirmed | The messages `finish or abort the merge`, `gone from this tree`, `did not cut branch` and `could not put back` occur, for this verb, only in unattended.sh. I read the whole --open-build block of region 3. Every arm starts on `unit` or `main`, init_ob_arm deletes branch/tBr first, and none starts in a merge, with a lost RUN.md or from a detached HEAD. So those guards and the `update-ref --no-deref` restore are unobserved. The guards read correctly today, so this is a coverage gap over a verb that rewrites the user's tree. The four proposed arms are workable, but the claim also names the `could not put back` report and no proposed arm reaches it. | instance | - | class:refusal-branch-with-no-arm |
| 17 | intent | tools/roles/SKILL.template.md:39 | high | high | confirmed | Read at 343ece0c. run.py run_build prints three `run —` forms under the supervisor host, and `this session drives` also writes a `driver session` marker. SKILL.template.md step 5 names only `supervisor`; the paragraph after it and the hosted section cover only `hosted in session`. A grep for `session drives` and `driver not known` finds nothing in tools/roles or .claude/skills. Only help/runtime.md explains them. Spec 7 line 41 leaves the Skill text to unit 4, and unit 4's diff does not carry it. Stages 3 to 7 say without condition that the supervisor does the work and this session shows `--follow`. run_follow loops until a terminal tail, so it never ends when nobody drives. run_host_act refuses with exit 2 on the marker, so the hosted section is no way out. The printed `next: python .../next.py` is a hint, which is why this is not a blocker, but the Skill's own text contradicts it. The fix names every printed form, limits the stage text and adds an arm that holds the class. | sound | - | class:amendment-leaves-its-other-half-standing |
| 18 | intent | tools/unattended/unattended.sh@237243eb:12399 | medium | medium | confirmed | SPEC_AUDIT_ASK_RE's first alternative is the bare `spec-audit:`. read_audit_ask_record joins every `> ` line under `## The prompt` and never looks at who wrote it. write_audit_opt_in, new in this diff, then writes the README key on a first opening in prompt mode, and check 89 admits it through the same reader. Kickoff Step 5, also from this build, has another session's opening put whole under `## The prompt` and says such an opening decides nothing, whatever it quotes of the owner. The committed aCarriedStop record opens with `Background (from the session that started this one):` and its next line mentions `spec-audit:` being dropped, which matches the expression. The regex is older than this diff, but the unasked write of the key is new. The effect is an unrequested audit, contained and visible in the printed line. Fixing the shared reader covers both callers. The `Background` prefix is the exact rule the kickoff states, so it is enough even though the 'another session wrote it' line has no fixed wording. | sound | - | new:unattributed-text-read-as-the-owners-words |
| 19 | intent | tools/unattended/VERBS.template.md:1427 | medium | medium | confirmed | VERBS.template.md step 2 (lines 1424 to 1427) still tests the branch against the default branch and cuts the worktree from the local `<default>`. .unattended.conf sets LANDER_MODE to in-place. There check_branch_carried now takes only ASHA as its tip and diffs merge-base to HEAD. At the base it excluded refs/heads/<default> as well, so the documented path passed before this diff and is refused now when the local default holds an unpushed foreign commit outside the admitted paths. run_open_build sets OB_FROM only when HEAD is detached or on the default branch, so a new branch made by step 2 is not cut again. Check 114's printed recipe was moved to the advertised tip and this copy was not. Nothing is lost and the refusal prints a working recipe. The fix keeps the local base for the other lander modes. A grep of the live docs finds this recipe only in the template and its rendered guide, and the fix covers both. | sound | - | class:amendment-leaves-its-other-half-standing |
