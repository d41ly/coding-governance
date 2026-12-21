**Serves:** diff-review TOOL-dLightToll-1 TOOL-dLightToll-2 TOOL-dLightToll-3 TOOL-dLightToll-4 TOOL-dLightToll-5 TOOL-dLightToll-6
**Caused-by:** TOOL-dLightToll-1

# Closing diff review, round 1: dLightToll, the cumulative diff landing on main

Tier-2 · 2026-12-20 · on `branch/brave-khorana-967230` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The subject is the six units TOOL-dLightToll-1 to TOOL-dLightToll-6, the build's whole cumulative diff landing on main. Each line ref below is pinned to the blob the finding cites at the reviewed sha `3dc00c91`.

**Reviewed range:** `5de5f342fef17ab851b9e309c4eb4b304af725ad...3dc00c915824c34df727de77bd96c1c374c5be6f`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or a high. All four items are MEDIUM. M1 and M3 are branches of new code that no suite arm reaches, though a spec or ledger says they are covered. M2 is a set of git config files that the kept-grammar cache key leaves out. M4 is a missed dispatch target that a CLOSED build leaves with no tracked ask. No item shows wrong behaviour in the shipped code today.

## Review shape

Intensity **full** · raw **4** · confirmed **4** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

No two confirmed findings describe one defect, so the 4 confirmed findings form **4 items**.

Adjudicated, by item: **0 BLOCKER · 0 HIGH · 4 MEDIUM · 0 LOW** (4 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 0 HIGH · 4 MEDIUM · 0 LOW** (4 findings).

Every id keeps its bracketed binding grade, and none is re-graded.

No refuted finding and no same-address pair was shown, so no twin flag is raised.

Intent: neither `specs` nor `context` was supplied to this run. The lenses had only the range's commit messages as their statement of intent.

The correctness lens returned no finding. Its zero is backed by a complete run, since every lens and skeptic batch returned.

## Run integrity

- Lenses **5/5** returned, **0 DIED**.
- Skeptic batches **4/4** returned, **0 DIED**.
- **0** contradictory verdicts were demoted to unverified.
- **0** orphaned duplicate refutations were demoted to unverified.
- **0** duplicate refutations were counted as merged confirmations.
- **0** spurious verdicts were discarded, and **0** duplicates were found.
- Fixes on confirmed findings: **2** judged sound, **0** judged UNSOUND, **2** judged INSTANCE-ONLY, **0** none proposed, **0** NOT JUDGED. An INSTANCE-ONLY fix cures the cited instance and leaves its class standing. An unjudged fix would be the finder's proposal and nothing more.
- Severity on confirmed findings: **0** UNGRADED by the skeptic, **0** RE-GRADED by the skeptic.
- Unverified findings: **0** answered UNCERTAIN, **0** with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Checklist: 80 items, acquired by the harness from `--for-diff 5de5f342fef17ab851b9e309c4eb4b304af725ad..HEAD`. Each was assigned to exactly one of 5 lenses: security 16, correctness 16, seams 16, verification 16, intent 16.
- By design: 1 invariant from the checklist's by-design block.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed refuse. 80 class slugs handed, and 242 leg names read from `tools/gate-legs.json`.

Every count above is zero where it should be, so this run is complete.

## Items

### M1 — MEDIUM — the symbolic-ref refusal in the kept-grammar key has no arm (id 1)

**Where:** `tools/hooks/annotations-read.js@20ed518e:188`.

**What is wrong:** The throw at line 188 refuses a `refs/heads/<branch>` (or a non-HEAD symref under `refs/remotes`) whose bytes are `ref: ...`. It is the only thing that stops such a symref from feeding the kept-grammar cache key. No arm in `tools/hooks/annotations-read.test.sh` reaches it. A grep of that suite for `symbolic`, `symbolic-ref` or `ref:` prints nothing. Its only AC5 arms for TOOL-dLightToll-6 are the `trunk` fixture (lines 179-183), which takes the policy-refusal path, and the absent-policy-kit case. The suite header's NOT CHECKED list (line 126) does not name the symref case. Yet spec AC5 names "the symbolic ref is hashed as if it named a commit" as a red condition. The acceptance ledger `memory/builds/dLightToll/build/2026-12-20-build-TOOL-dLightToll-6-1-acceptance-ledger.md:27` also records AC5 as green for "the one whose refs/heads/main is a symbolic ref".

**Consequence:** When `refs/heads/main` holds `ref: refs/heads/trunk`, deriveGrammarKey (line 207) hashes only the symref's own bytes. The landed revision follows trunk, but the key does not move when trunk moves. Without the throw, `readGrammar` would serve a stale `annotations.grammar` after the landed policy changes. If the throw is deleted or weakened, every arm stays green. The behaviour is correct today, so the effect is contained.

**Grade:** medium, the binding grade.

**Fix (judged INSTANCE-ONLY by the skeptic; this is the skeptic's class-level fix):** Arm every refusal branch that deriveGrammarKey and readGrammar add, not only the symref throw. That means the symref throw, a readConfigFiles failure, a non-ENOENT read error rethrown by checkAbsent, and the key moving between the two derivations. For each branch, a suite arm checks that no grammar file is kept and that the hook output matches the policy read. Each arm is seen red when its branch is removed. Any branch left without an arm is named in the suite header's NOT CHECKED list, and the arm lines in spec §7 are updated to match.

The finder's proposal cures the cited instance alone. It adds one arm that moves the commit to `trunk`, runs `git -C "$S" symbolic-ref refs/heads/main refs/heads/trunk`, runs `read_noted`, and checks that `read_kept_path "$S"` is empty. It then expects a second call after `set_grammar` moves trunk to show the new value. The arm must be seen red with the `ref:` throw removed. Failing that, the finder would name the case under NOT CHECKED and correct the ledger's AC5 line.

**Left-shift gate:** Extend `harness arms (fail branches armed or pinned)` to cover `throw` statements in `tools/hooks/*.js`. A throw that no arm sees red, and that its suite header does not name under NOT CHECKED, should red. An acceptance-ledger AC line naming a case should also need an arm or a NOT CHECKED entry for that case.

**Disposition:** `class:refusal-branch-with-no-arm`.

### M2 — MEDIUM — the kept-grammar key leaves out config files git can read (id 2)

**Where:** `tools/hooks/annotations-read.js@20ed518e:170` (readConfigFiles, lines 166-172), and deriveGrammarKey at line 207.

**What is wrong:** readConfigFiles collects config files from `git config --list --show-origin --name-only`. That command names a file only when the file supplied at least one variable. deriveGrammarKey adds back only the fixed home and XDG paths plus `GIT_CONFIG_GLOBAL` and `GIT_CONFIG_SYSTEM`. Three kinds of file are therefore in no key:
- a file named by `include.path` or `includeIf.*.path` that is empty or missing at the read;
- git's default system config when it was absent, such as `/etc/gitconfig` or Git for Windows' `etc/gitconfig`, with `GIT_CONFIG_SYSTEM` unset;
- any such file that later gains content.

The skeptic reproduced this. With `include.path` pointing at an empty file, the command listed only `.git/config`, the system gitconfig and `~/.gitconfig`. The included file appeared only after a `[remote "up"]` section was written into it.

**Consequence:** Take a `.git/config` holding `[include] path = ../local.cfg`, where local.cfg is empty when the hook first keeps `annotations.grammar`. Writing a remote or `branch.<cur>.remote` into local.cfg changes which remote `policy.py`'s resolve_remote (line 403) picks, and so changes the landed revision. No hashed byte moves, so the hook keeps serving the old value. It pushes annotations under a grammar the landed policy no longer sets, or stays silent when it should push. This breaks the promise in `help/annotations.md` that the hook re-reads after any of git's config files move. The suite header (`tools/hooks/annotations-read.test.sh@7f042273:127`) lists this case as NOT CHECKED, so no arm can red on it. The path is narrow and the effect is limited to annotations.

**Grade:** medium, the binding grade.

**Fix (judged INSTANCE-ONLY by the skeptic; this is the skeptic's class-level fix):** Ask git for the config file paths rather than parsing them. For each keyed file, and each absent file in the fixed list, run `git config --file <f> --get-all --path include.path` and `--get-regexp '^includeif\..*\.path$'`. Resolve each target relative to its including file and add it through addFile, which already hashes `absent`. Repeat until no new target appears. Get the system and global paths from `git var GIT_CONFIG_SYSTEM` and `git var GIT_CONFIG_GLOBAL` (git 2.42+). On older git, fall back to the path that the error text of `git config --system --list` names. Respect `GIT_CONFIG_NOSYSTEM`. Add one arm for an empty include target and one for an absent system file.

The finder's proposal cures the cited instance alone. It scans each keyed file's text for `include.path` and `includeIf.*.path` values, resolves them as git does, and adds each target through addFile. It also adds git's default system path when `GIT_CONFIG_SYSTEM` is unset, plus an arm that fills an empty include target and expects a fresh policy read.

**Left-shift gate:** Add a bug-class checklist entry, since no leg fits: a cache key built from a listing of the inputs that supplied a value misses the inputs that are present but empty. The entry would require each kept value's key to be checked against a fixture whose input is empty at keep time and filled afterwards. The `annotations-read self-test` leg is where the arm lands.

**Disposition:** `new:cache-key-omits-an-input-that-supplied-nothing`.

### M3 — MEDIUM — the re-fold branch of read_carried_tallies has no arm (id 3)

**Where:** `tools/memory-tree/design_lib.py@4a1ec731:931` (the branch at lines 931-938), and the tally probe in `tools/check-spec-tokens.test.sh@3ba014cc:2770-2782`.

**What is wrong:** No landed arm reaches the `count > TALLY_STEP` branch of `read_carried_tallies`. That branch sets `served = tip`, reads the stored item again, folds `served...head`, and writes a new item and both tips. `TALLY_STEP` appears only in design_lib.py (lines 780, 901, 931), so no test lowers it. The tally probe builds a 3-revision fixture, so its warm, reset and amended steps all return at line 931. Its unreachable-tip step takes the cold path. Spec AC3 asks for `TALLY_STEP` set to 0 to write a second item and both tips. AC4 asks for a branch cut and a merge of two changed branches. The builder saw AC3 only in a one-off probe recorded in the dLightToll-1 acceptance ledger. The suite has none of these cases, although the test plan (spec line 331) says the new arm covers AC3 and AC4.

**Consequence:** Faults in the re-read and re-fold step would pass the whole suite. Examples are re-folding onto the `tallies` the first loop already changed in place, a wrong span, or a missing `write_tip`. The branch runs on any worktree whose tip is more than 256 spec revisions behind HEAD, which is common in this repo. A wrong count there changes the carries join's `stopped` findings in the bar, and no gate would red. The code as it reads now looks correct, so this is a coverage gap with a contained effect.

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** Add one step to the tally probe in `tools/check-spec-tokens.test.sh`. It sets `dl.TALLY_STEP = 0` and commits one more change to the spec. It asserts that one call answers `read_whole()`, writes a second item under HEAD's sha, and moves both `store.read_tip()` and `shared.read_tip()` to HEAD. Also add AC4's merge of two branches that each changed the spec, and its branch cut at the first commit. See the new step red on a staged break: drop the `read_stored_tallies(store, [served, ...])` re-read, so the tallies already folded in place are folded again. Raise FLOOR_ASSERTIONS by the number of arms added.

**Left-shift gate:** Extend `harness arms (fail branches armed or pinned)` to read acceptance-ledger lines. An AC line whose only evidence is a one-off probe, with no arm named in the suite, should red until an arm or a NOT CHECKED entry discharges it. A threshold constant such as `TALLY_STEP` that no test overrides should be flagged as leaving its far branch unarmed.

**Disposition:** `class:observed-by-claim-no-arm-discharges`.

### M4 — MEDIUM — the build closes past a missed dispatch target with no ask filed (id 4)

**Where:** `memory/builds/dLightToll/build/2026-12-20-build-TOOL-dLightToll-1-timings.md@660f65dd:13` (and line 22), against `memory/builds/dLightToll/README.md` lines 21-22 and 62.

**What is wrong:** The brief's Done-when (brief lines 21 and 39) and README line 22 both say a dispatch finishes in under 15 s on node d. The timings record measures a dispatch miss at 15.4 s with the stores warm and 39.2 s with them cold. Line 22 of the record itself says "15.4 s, just over the target". The brief excuses only one cold case (line 59), the leg-row miss on an index write, which is not a dispatch miss. README line 62 still reads `Build status: CLOSED`, and all six units are CLOSED. `git grep dLightToll -- memory/backlog` at `3dc00c9158` prints nothing, so no ask tracks the shortfall. Spec 5's Edges section handed this exact bound to the main loop's timing of a whole dispatch, so that timing was meant to decide it. (PINNED, node d, 2026-12-20)

**Consequence:** A reader of the build index will take the dispatch bound as delivered. The 2.6x overrun on a cold miss has no tracked owner. Neither has the roughly 20 s first hit after a cold miss, which comes from the whole-store replay that record line 23 describes. This is contrary to the charter's left-shift rule. No code behaves wrongly, and the record states the miss honestly, so the effect is contained to records. (PINNED, node d, 2026-12-20)

**Grade:** medium, the binding grade.

**Fix (judged SOUND by the skeptic):** File an OPEN ask under this build or in the tooling backlog. It cites the record's figures: warm miss 15.4 s, cold miss 39.2 s, and first hit after a cold miss 19.6 s, of which 10.3 s is the replay of the whole-store `cat-file --batch` read. Its accept line reads "a dispatch miss on node d finishes in under 15 s with the stores cold, or the target is restated". The alternative is for the owner to restate README.md's "Expected improvements" line 22 and the brief's acceptance, making the warm-hit figure the stated bound. Do not leave the unmet bound recorded only as a sentence in a research record. (PINNED, node d, 2026-12-20)

**Left-shift gate:** Extend `build README slot contract` so a build whose status renders CLOSED reds while an "Expected improvements" bound is measured as unmet in a build record and no OPEN ask or restatement cites it. Where the measurement is not machine-readable, add a checklist entry for the closing review instead: a closing build's timings are compared against its stated targets.

**Disposition:** `new:closed-build-leaves-a-missed-target-untracked`.

review-shape kind=diff-review round=1 intensity=full at=synth raw=4 confirmed=4 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=4 low=0 agents=10 out-tokens=112571 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/hooks/annotations-read.js@20ed518e:188 | medium | medium | confirmed | The diff adds the throw at tools/hooks/annotations-read.js@20ed518e:188 (`... === 'ref:') throw new Error(`${file} is a symbolic ref`)`). It matters: deriveGrammarKey hashes only refs/heads/<GOV_DEFAULT_BRANCH\|main> (line 207) plus packed-refs, refs/remotes and the other folders, never refs/heads/trunk. Without the throw, a main->trunk symref would key on the symref's own bytes and could serve a stale kept grammar. I grepped tools/hooks/annotations-read.test.sh for symbolic\|symbolic-ref\|ref: and got nothing. Its AC5 arms are the `trunk` fixture made by `branch -m trunk`, which goes down the refused-read path, and the staged absent-policy case. The TOOL-dLightToll-6 header lists what it does not check (includes, policy kit bytes, a moved HEAD, timing) and leaves the symref case out. Spec AC5 names 'the symbolic ref is hashed as if it named a commit' as a red condition. Yet the spec's §7 arm for AC5 covers only 'a fixture with no landed branch', so this red condition has no regression arm in the bar, and deleting the throw leaves the suite green. The ledger's AC5 line reads as a one-off probe observation. I cannot show it is false, so the defect is the unarmed guard, not a false ledger. Behaviour is correct today, so the effect is contained: medium. | instance | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 2 | seams | tools/hooks/annotations-read.js@20ed518e:170 | medium | medium | confirmed | The kept-grammar cache (readConfigFiles and deriveGrammarKey) is new in this diff; at the base, annotations-read.js has neither function. I reproduced the gap in the scratchpad. I pointed a repo's include.path at an empty file and ran `git config --list --show-origin --name-only -z`: it listed only .git/config, C:/Program Files/Git/etc/gitconfig and ~/.gitconfig. Once I wrote a `[remote "up"]` section into the included file, it appeared in the output. readGrammar re-checks the cached value against the `kept.files` list saved when it was cached, and deriveGrammarKey adds back only the home and XDG paths plus GIT_CONFIG_GLOBAL and GIT_CONFIG_SYSTEM. So once the included file gains content, nothing that feeds the cache key changes. policy.py resolve_remote (line 403) reads remotes and branch.<cur>.remote from git config, so that content can change which revision the policy reads `annotations.grammar` from, and the hook keeps serving the cached value. The suite's header (tools/hooks/annotations-read.test.sh@7f042273:127) lists this case as NOT CHECKED. The path is narrow: an include target that is empty or missing when the value is cached and fills later, or a default system config that was absent. The effect is contained to annotations being pushed, or not pushed, under an out-of-date grammar. That makes it medium. | instance | - | new:cache-key-omits-an-input-that-supplied-nothing |
| 3 | verification | tools/memory-tree/design_lib.py@4a1ec731:931 | medium | medium | confirmed | In tools/memory-tree/design_lib.py, read_carried_tallies returns at `if count <= TALLY_STEP` (line 931). The path after it, where `served = tip`, the stored tally is read again and `served...head` is folded, runs only when a stored tip resolves and is more than TALLY_STEP (256) revisions behind HEAD. Grepping tools/ shows TALLY_STEP only in design_lib.py (lines 780, 901 and 931), so no test lowers it. The tally probe in tools/check-spec-tokens.test.sh (lines 2730-2830) builds a 3-revision fixture. Its warm, reset and amended steps therefore return at line 931. The unreachable-tip step goes another way: its tip `1`*40 makes add_revision_tallies raise or return None, so the loop continues with served=None and takes the cold path. No step reaches the `served` re-read and re-fold. The spec asks for this branch: AC3 calls for TALLY_STEP set to 0, and AC4 for a branch cut and a merge of two changed branches. Its test plan (line 331) says the new arm covers AC3 and AC4, but the arm has neither case. This diff adds both the function and the probe, so the gap is in scope. The code as it reads now looks correct, since it re-reads the stored item before folding again. The consequence is a gap in coverage, not a wrong result: a future fault in this branch would pass the bar. That is a real defect with a contained effect. | sound | - | class:observed-by-claim-no-arm-discharges |
| 4 | intent | memory/builds/dLightToll/build/2026-12-20-build-TOOL-dLightToll-1-timings.md:13 | medium | medium | confirmed | Checked at 3dc00c9158. The brief's Done-when (prompts/...-brief.md:21 and :39) and README.md:22 both require a dispatch to finish in under 15 s on node d. The timings record (lines 13 and 22) measures a dispatch miss at 15.4 s warm and 39.2 s cold, and says itself '15.4 s, just over the target'. The brief excuses only one cold case (line 59), the leg-row miss on an index write, so it does not cover a cold dispatch miss. README's generated status reads 'Build status: CLOSED' and all six units are CLOSED. `git grep dLightToll -- memory/backlog` at 3dc00c9158 prints nothing, and memory/backlog/TOOL.md only loses 2 lines in this diff. No record outside the timings file names the shortfall. The diff introduced all of this, because the build folder does not exist at the base. The effect is contained to records: no code behaves wrongly, and the record states the miss honestly. Still, a build index that says CLOSED next to an unmet acceptance bound with no tracked owner will mislead a later reader. | sound | - | new:closed-build-leaves-a-missed-target-untracked |
