**Serves:** diff-review TOOL-aSparedStart-1 TOOL-aSparedStart-2 TOOL-aSparedStart-3
**Caused-by:** TOOL-aSparedStart-1

# aSparedStart: Tier-2 closing diff review, round 1

Tier-2 · 2026-12-27 · adversarial fan: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds the build's three units and their records commits. TOOL-aSparedStart-1 lets a hook pack name an environment variable it needs, and the dispatcher does not start the pack without it. TOOL-aSparedStart-2 narrows what makes `annotations-read.js` read the policy again, and stops a killed read from being repeated by the next call. TOOL-aSparedStart-3 makes `procmon-hook.js` end inside its pack's budget. Every line ref in the items is pinned to its blob at the reviewed sha `4dfefff2`.

**Reviewed range:** `bced244de1c34ece619f06510ec8897d8049677d...4dfefff24f462e01f3fde0de06c2175c1a73d37e`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. Six confirmed findings make six items: one HIGH, four MEDIUM and one LOW.

The review found no way in which the shipped breaker misses the refusal of an ended act. H1 is about its check: the suite that certifies that refusal tests a pack row without the new `needs-env` field, so a wrong variable name there would admit an ended act's calls with every suite green.

Four items are in unit 2's kept policy answer and one is in its help text. M1 and M2 are live defects that cost time or withhold notes for up to five minutes. M3 and L1 are missing arms over code that is correct today. M4 is a help sentence that is false in one state. No finding was confirmed against unit 3.

This synthesis ran no gate. Statements about behaviour come from the skeptics' probes or from reading the source, as each item says. The caller stated that the whole held suites were not run.

## Review shape

Intensity full, raw 7, confirmed 6, refuted 1, merged 0, unverified 0 (0 uncertain), precision 0.86.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |

Adjudicated tally by item: 6 items, 0 BLOCKER, 1 HIGH, 4 MEDIUM, 1 LOW.
Adjudicated tally by raw confirmed finding: 6 findings, 0 blocker, 1 high (id 3), 4 medium (ids 1, 2, 4, 6), 1 low (id 5).
Every finding keeps its binding grade.
The refuted finding 7 is about `help/process-cleanup.md` and describes no defect that a confirmed finding describes, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 6 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: no spec was supplied; `context` was the caller's statement.
- Checklist: 56 items acquired by the harness from `--for-diff bced244de1c34ece619f06510ec8897d8049677d..4dfefff24f462e01f3fde0de06c2175c1a73d37e`, each assigned to exactly one of 5 lenses: security 12, correctness 11, seams 11, verification 11, intent 11.
- By design: none supplied; no caller byDesign and a block of 0.
- Refuted findings shown: 1. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 56 class slugs were handed, and 260 leg names were read from `tools/gate-legs.json`.

No lens or skeptic batch died, and no finding is outstanding.

## Items

### H1 (HIGH, finding 3): the breaker's end-to-end check tests a pack row without the `needs-env` it ships with

**Where:**

- `tools/runtime/breaker.py@27596a36:163`: the fixture's breaker row, built by `build_row` at lines 158-161.
- `tools/runtime/breaker-gate.fragment.json@40a4d009:6`: the field the row leaves out.
- `tools/runtime/dispatch.js@28872da5:319-320`: the line that skips a pack whose variable is unset or empty.

**What is wrong:** the breaker pack refuses every further call of an act that has ended. `breaker.py fixture` is the check of that refusal: its `trip` case asserts that the act's next Bash call is refused `BLOCKED by breaker`. The fixture copies the name, matcher, marker and refusal from the shipped fragment into its own pack row and drops `needs-env`. The dispatcher's new skip line therefore never applies to the breaker there. The other checks of the field use a planted pack in `tools/runtime/dispatch.test.sh` and a synthetic fragment in `tools/settings-merge.py`.

**Consequence:** the variable name in the fragment now decides whether a pack of class refuse, which fails closed, runs at all. A wrong or renamed value passes the render, which is documented. With `GOV_ATC` in place of `GOV_ACT`, the finder's probe over the shipped row gave exit code 0 and an empty stderr, so the call was admitted silently. Every suite stays green in that state. The shipped value and the rendered `.claude/hook-packs.json` are correct today, so this is a missing guard and no live miss.

**Fix (judged SOUND by a skeptic):**

1. In `build_world`, carry the field into the breaker row: after the `build_row` call, `if frag.get('needs-env'): row['needs-env'] = frag['needs-env']`. Building the row with settings-merge's `build_pack_row` is the other form.
2. Read the fragment from the scratch copy of the kit and not from `HERE`, so that a plant in the copy takes effect.
3. Add a plant to `PLANTS` that rewrites the scratch fragment's `needs-env` to `GOV_ATC`, and see AC4 of the `trip` case go red under it.
4. Add that plant's pair to the plant loop of `test_breaker` in `tools/runtime/selftest.py`, or the self-test never runs it.

Step 1 alone makes the unplanted `trip` case red on a wrong shipped name, because `run_dispatch` sets only `GOV_ACT`.

**Left-shift:** the `runtime selftest` leg becomes the gate for this pack once the plant is in its loop. The class is `consumer-armed-against-a-stub-of-its-producer`: a fixture's hand-typed row can move apart from the row that ships. A fixture that needs a shipped pack row should build it with the renderer.

### M1 (MEDIUM, finding 1): a policy read that succeeds can still leave the started item, so five minutes of silence follow a good answer

**Where:** `tools/hooks/annotations-read.js@4ad97162:307-317`, with `writeGrammarItem` above it.

**What is wrong:** before a read, the hook writes a started item that tells later calls to wait for up to `GRAMMAR_HOLD_MS`, 300000 ms. Only a written kept answer replaces that item. Two exits return a sound value and leave the item in place:

1. `readConfigFiles` or the key derivation at line 311 throws, for example when `git config` exceeds its 4000 ms bound. The key becomes empty and line 313 returns the value.
2. The rename inside `writeGrammarItem` fails and the error is swallowed. On Windows it fails while another process has the file open. A probe on this machine printed `EPERM`.

The started item still matches on the next call, so that call ends in silence.

**Consequence:** under `pushed-at-read`, one failed configuration listing or one rename collision between parallel tool calls stops every note push in that worktree for the rest of the five minutes, although the policy answered. The skeptic reproduced the first path: the policy was read once, and the next two calls were held. The base's hook read again on the second call and kept the answer. `help/annotations.md` limits the wait to a read that is cut off or refused. The unit's spec concedes the rename path and not the configuration path.

**Fix (judged SOUND by a skeptic):** once `readPolicyValue` has returned a sound value, do not leave the started item standing. Have `writeGrammarItem` return whether it wrote. Where the kept item was not written, because the key is empty, the key moved or the rename failed, remove the item with `fs.rmSync(file, { force: true })`. The removal succeeded in the skeptic's probe on the open file where the rename had failed. A refused read keeps its item, as designed.

The arm: put a `git` stub on `PATH` whose `config --list` exits 1, use a policy stub that returns `pushed-at-read`, and assert that two successive calls both push. It must be red over this head. Give each call its own session id, because a path is pushed once per session. The spec's cost section then needs its sentence on an unwritten kept item changed.

If the behaviour is kept instead, state it in `help/annotations.md`.

**Left-shift:** the arm above, in the `annotations-read self-test` leg. The class is new, `started-mark-outlives-a-finished-run`: a mark written before a step is cleared on the step's best exit alone, so a run that finished is later read as one that was cut off. The reviewer's question is which exits of the step leave its mark in place. It needs an entry in `memory/gotchas/`.

### M2 (MEDIUM, finding 2): a call under another environment overwrites the kept answer before its own read has produced one

**Where:** `tools/hooks/annotations-read.js@4ad97162:308`, the write; lines 295-296, the file's name; lines 259-261, the key.

**What is wrong:** each worktree has one kept file, named by its path alone. The key inside the file covers every `GOV_*` and `GIT_*` variable of the calling process. A call with other values therefore misses on a sound kept answer and replaces it with its own started item, before its own policy read has any result. If that read is killed, the good answer is gone. The next call of the first session then misses on the second session's item and replaces it in turn.

**Consequence:** two sessions with different values in one worktree reach this, for example an owner's session beside an act's session, which has its own `GOV_ACT`. While their calls alternate and the reads are killed, each call pays the full budget and the five-minute hold never applies to either. The skeptic reproduced it: the count of policy reads rose on every alternating call. Under the same steps the base's hook kept the first session's answer, and that session's calls stayed free, so this is a regression. `help/annotations.md` says that a cut-off read is not asked again on every call. The spec rejects a second file because a kept answer never has to outlive the start of the read that replaces it. That reason fails where the read belongs to another environment. The cost is time and notes only.

**Fix (judged SOUND by a skeptic):** one of two forms.

- Derive the file's `id` from the toplevel and the same filtered `vars` list that `deriveGrammarKey` hashes, so that each environment has its own item. It leaves one small file per act in `gov/`.
- Where one file per act is too many, keep the value file per worktree and put the started item in a separate file named by its key.

The arm: keep an answer under one environment, run the killing policy stage once with an extra `GOV_*` variable, then call again under the first environment. Assert that this last call adds no line to the count file, and that a second call under the extra variable adds none either.

M1 and M2 change the same two functions, so make them together. With the second form, M1's removal acts on the separate started file.

**Left-shift:** the arm above, in the `annotations-read self-test` leg. The class is `content-key-omits-a-supplied-input`: here the input is in the key and missing from the file name the key is stored under. Add the instance to that entry.

### M3 (MEDIUM, finding 4): no arm covers the `refs/replace` rule of the new key

**Where:**

- `tools/hooks/annotations-read.js@4ad97162:217`, the `refs/replace/` clause of `checkHeld`; line 204, the listing of the loose names.
- `tools/hooks/annotations-read.test.sh@9bb60c0d:212-269`, the arms of the refs the key holds.

**What is wrong:** the base hashed the whole `refs/replace` folder. The diff replaced that with a listing of the loose names and a clause that holds them. No line of the suite mentions `refs/replace` or runs `git replace`. Neither of the suite's two `NOT CHECKED HERE` lists, at lines 127 and 213, names the gap.

**Consequence:** drop either half of the rule and all 64 assertions stay green. A `git replace` of the landed commit would then be answered from the stale kept answer, which is the state the narrowed key has to avoid. `help/annotations.md` promises that these refs count. The code is correct today. The skeptic judged this by reading, because its scratch probe was refused by the write guard.

**Fix (judged SOUND by a skeptic):** add an arm to the `refs` fixture. With the answer kept, run `git replace <landed commit> <commit of the other value>` and assert that the next call answers with the other value. Do it once loose and once packed by `git pack-refs --all`. In the packed case, pack the replacement before the next call reads it, or that half tests nothing. Remove the `refs/replace/` clause and see the arm red. If the arm is left out on purpose, name the gap in the `NOT CHECKED HERE` line.

**Left-shift:** the arm above, in the `annotations-read self-test` leg. The class is `filter-term-no-fixture-reaches`: for each term of `checkHeld`, name the ref only that term holds and the arm that moves it.

### M4 (MEDIUM, finding 6): the help page promises a five-minute hold in a state that has none

**Where:**

- `help/annotations.md@e43a7782:204-206`, the sentence.
- `tools/hooks/annotations-read.js@4ad97162:307-309`, the swallowed throw; lines 223 and 231, the two throws of `readLandedRefs`.

**What is wrong:** the page says that a read that is cut off or refused "is asked again after five minutes, or sooner where one of those refs moves, and not on every call". Where no ref can name the landed revision, or a held branch ref is symbolic, `readLandedRefs` throws and no started item is written. There the policy is read on every call.

**Consequence:** a clone whose default branch is `trunk` or `master`, with no remote `HEAD` and `GOV_DEFAULT_BRANCH` unset, pays a whole refused read on each Read, Grep, Bash and PowerShell call. The page tells its reader that it happens once in five minutes. The skeptic reproduced it: in a `trunk` repository two calls made two policy reads and `.git/gov` was never created, while the same stub in a `main` repository made one read and held. The spec's S3 accepts the behaviour, so the text is the defect.

**Fix (judged SOUND by a skeptic):** add the exception to the "What it keeps" item. Where none of those refs exists, or the landed branch is a symbolic ref, nothing is kept and every call reads the policy. Name the remedy: `git remote set-head <remote> -a`, or `GOV_DEFAULT_BRANCH`. Write this after M1 and M2 are settled, because they decide what else the same item has to say.

**Left-shift:** no gate compares a design with the page it ships. The class is `restated-rule-drops-its-other-arms`: the spec's S3 states the exception and the page dropped it. The reviewer's question is which limit in the spec's design has no line on the page. Add the instance to that entry.

### L1 (LOW, finding 5): no arm covers the hold after a refused policy read

**Where:**

- `tools/hooks/annotations-read.js@4ad97162:313`, the exit of a refused read, which leaves the started item.
- `tools/hooks/annotations-read.test.sh@9bb60c0d:273-311`, the cut-off stage, and lines 179-183, the `trunk` fixture.

**What is wrong:** before this diff a refused read was asked again on every call, and now it is held for five minutes. The cut-off stage's policy stub always kills its own process, so it never returns a refusal. The one fixture with a refused read, `trunk`, has no landed branch, so no started item is written there.

**Consequence:** nothing certifies the sentence in `help/annotations.md` that a refused read is asked again after five minutes. An edit that clears the item on a refusal, or that keeps a refused answer as a value, would leave the suite green. The behaviour itself is correct: in the skeptic's scratch repository with a policy stub that throws, two calls made one read.

**Fix (judged SOUND by a skeptic):** in the cut-off stage, add a policy stub that appends its line to the count file and then throws or returns a refusal. Assert that two calls inside the hold make one read, and that a third call past the hold makes a second. Write it with the change of M1, which must clear the item after a sound value and keep it after a refusal.

**Left-shift:** the arm above, in the `annotations-read self-test` leg. The class is `refusal-branch-with-no-arm`: list each way the policy read can end and find the arm for each.

review-shape kind=diff-review round=1 intensity=full at=synth raw=7 confirmed=6 refuted=1 merged=0 unverified=0 blocker=0 high=1 medium=4 low=1 agents=10 out-tokens=70110 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=1 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/hooks/annotations-read.js@4ad97162:311 | medium | medium | confirmed | Reproduced. I ran the head hook beside a stub policy that returns pushed-at-read, with the `git config` listing failing on the first call only. The policy answered (count 1), but the file still held the started item (files [], local true). The next two calls read no policy and were held. The base hook under the same steps read again on the second call and kept the answer. The code agrees: line 313 returns the value when key is '' without touching the item written at line 308. The rename path is real too: renameSync over a target held open for reading gave EPERM on this machine, and writeGrammarItem swallows the error. The spec's cost section concedes the rename path but not the config-listing path. help/annotations.md limits the wait to a read that is cut off or refused. The effect is contained: notes are lost for at most five minutes, and only under pushed-at-read. The fix is sound: removing the item after a sound value that was not kept covers every such exit and restores the base's behaviour. rmSync succeeded on the same open file where the rename failed. | sound | - | new:started-mark-outlives-a-finished-run |
| 2 | seams | tools/hooks/annotations-read.js@4ad97162:308 | medium | medium | confirmed | Reproduced. Environment A kept a sound answer and its next call was free. One killed read under GOV_ACT=b then replaced A's value with b's started item. Every alternating call after that read the policy and was killed again (count 2, 3, 4, 5), so the hold never applied. The base hook under the same sequence kept A's value: A's calls stayed free, and only b's calls read. The cause is that the file id at line 296 comes from the toplevel only, while the key hashes all GOV_* and GIT_* variables, and line 308 writes before the read has any result. The spec says a session with its own GOV_* value has its own key, but it does not state this loss, and its reason for rejecting a second file does not cover a read from another environment. The effect is contained: it needs two environments in one worktree and a killed read, and it costs time and notes only. The fix is sound: a file per environment, or a separate started file named by its key, stops one environment from overwriting another's item. The first form leaves one small file per act in gov/, and the finding already offers the second form for that. | sound | - | class:content-key-omits-a-supplied-input |
| 3 | verification | tools/runtime/breaker.py@27596a36:163 | high | high | confirmed | I read build_world in tools/runtime/breaker.py. Its build_row writes the breaker row from the fragment's name, matcher, marker and refusal only, so `needs-env` is dropped. The diff did not touch breaker.py, but it did add `needs-env: GOV_ACT` to breaker-gate.fragment.json. dispatch.js runPacks now skips any row whose named variable is unset or empty, before the matching pack starts and before the fail-closed branch. A grep for `needs-env` finds checks only in dispatch.test.sh (a planted row) and settings-merge.py (a synthetic fragment). selftest.py test_breaker relies on this fixture for AC4, 'the act's Bash call is refused BLOCKED by breaker'. That check therefore certifies a row that differs from the shipped one in the field that decides whether the refuse-class pack runs. A wrong name there would admit an ended act's calls with every suite green. The shipped value and the rendered .claude/hook-packs.json are correct today, so this is a missing guard and no live miss. The fix works: carrying the field makes the existing unplanted trip case go red on a wrong shipped name, because run_dispatch sets only GOV_ACT. The proposed plant also needs its pair in selftest.py's plant loop to run there, but the cure does not depend on the plant. | sound | - | class:consumer-armed-against-a-stub-of-its-producer |
| 4 | verification | tools/hooks/annotations-read.js@4ad97162:217 | medium | medium | confirmed | At the base, deriveGrammarKey hashed all of refs/replace through addFolder. The diff replaced that with readNames('refs/replace') and the `refs/replace/` clause in checkHeld, both of which are new code. No line of annotations-read.test.sh mentions refs/replace or runs `git replace`, and neither NOT CHECKED HERE list names the gap. A loose replace ref is held only if both halves are present, and a packed one only through the clause, so dropping the clause would leave the key unchanged after a replace. The policy reader runs `git cat-file blob <landed>:<path>` without disabling replacement, so its answer would change while the kept one stayed stale. help/annotations.md line 203 promises these refs count. The code is correct today, so the effect is a contained coverage gap. I judged this by reading; my scratch git probe was refused by the write guard. The fix is sound: a replace of the landed commit with the answer kept goes red when either half is removed. For the packed half to exercise anything, the replace must be packed before the next call reads it. | sound | - | class:filter-term-no-fixture-reaches |
| 5 | verification | tools/hooks/annotations-read.js@4ad97162:313 | low | low | confirmed | I read annotations-read.test.sh and found no arm where a policy read is refused while a key exists. The cut-off stage's stub always SIGKILLs its own process, and the only refused-read fixture, `trunk`, has no landed branch, so deriveGrammarKey throws and no started item is written. The refused hold is new in this diff, because the base wrote nothing before the read. The behaviour itself is correct. In a scratch `main` repo with a policy stub that throws, two calls made one policy read and left the item in place. Only the check is missing, so nothing would go red if an edit cleared the item on a refusal. The fix works: readPolicyValue catches a throwing stub and returns {refused}, so the run goes on past the read, and the two counts would catch both a cleared item and a kept refused answer. | sound | - | class:refusal-branch-with-no-arm |
| 6 | intent | help/annotations.md:205 | medium | medium | confirmed | I reproduced this. In a `git init -b trunk` repo with no remote and a policy stub that logs and throws, two hook calls made two policy reads and .git/gov was never created. The same stub in a `main` repo made one read and held. readLandedRefs throws where no branch ref is held or a held ref is symbolic, and the catch around the started-item write swallows it, so there is no hold. The spec's S3 accepts that behaviour, but this diff added the help sentence saying a cut-off or refused read is asked again after five minutes 'and not on every call', with no exception. That sentence is false in this state, and the effect is limited to a misleading page and repeated reads. The fix names both throwing cases and corrects the only help passage that makes the claim. | sound | - | class:restated-rule-drops-its-other-arms |
| 7 | intent | help/process-cleanup.md:144 | low | - | refuted | The table's key column is headed `Line opens with`. After the `process-monitor: ` prefix, the census failure (tools/process-monitor/procmon-hook.js@5177e432:366) opens with `could NOT run`. The owner-half failure (line 346) opens with `the owner half could NOT run`, so by the table's own rule the new row does not cover it. For the line it does key, the row is accurate: old processes were not looked for, and the stamp is written so the retry waits for the throttle window. The owner-half line also names its half in its own text, so the claimed misreading needs the header to be ignored. What remains is that the owner-half line has no row. That is pre-existing: the base hook prints the same line at 313, and the base help page has no `could NOT run` text at all. On the fix: its second option, stating in the row that the owner-half line is the watcher half with the census still taken, would be accurate and harmless. | sound | - | - |
