**Serves:** diff-review KICK-dReboundCard-1 KICK-dReboundCard-2 KICK-dReboundCard-3 KICK-dReboundCard-4
**Caused-by:** KICK-dReboundCard-1

# Closing diff review, round 1: KICK-dReboundCard-1..4, the orientation card's rebound tree

Tier-2 · 2026-12-14 · on `branch/awesome-goodall-eb8cca` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The diff spans 49 files (DERIVED: git diff --stat over the range), +4364/−48, most of it build records under `memory/`. The four units change the session-kickoff kit's checker `skills/session-kickoff/manifest-check.sh`, which adopters receive through a junction. Unit 1 renders the startup card's `tree —` cell from the hook payload's `cwd`. Unit 2 adds `--card --rebind --session <sid>`. Unit 3 names `git add -- <path>` in R5's refusal of an untracked brief. Unit 4 gives the item boundary its own bound, `CARD_BOUNDARY_BOUND`. Line refs are pinned to the blobs at the reviewed sha `e2b506d8`: `manifest-check.sh@9817f6ad` and `manifest-check.test.sh@cce20a09`.

**Reviewed range:** `8eb206180fa13319100631ec55f8ba7327cb7551...e2b506d82eca28a009e667fbed59478195aacc9d`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or a high. Seven items are MEDIUM and one is LOW. Two MEDIUM items (M1, M2) are defects in unit 3's new R5 remedy. It is offered for a brief path it never checks, and for a brief that R5's folder arm refuses next. M3 is a tree read that honours an exported `GIT_DIR` while the read that located the tree ignores it. M4 is the suite's assertion floor, left unraised. M5 to M7 are acceptance criteria whose only evidence is a by-hand observation in a ledger. L1 is the checker's usage header, which omits the new verb. In every item the card is still refused or left correct, so no wrong card is admitted.

## Review shape

Intensity **full** · raw **10** · confirmed **8** · refuted **2** · merged **0** · unverified **0** (0 uncertain) · precision **0.80**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |

No two confirmed findings describe one defect, so the 8 confirmed findings form **8 items**. Ids 1 and 9 sit on the same two lines of R5 and share one fix, but they are separate defects. Id 1 is a path that is opened unchecked, and id 9 is a remedy given before the folder check. Ids 6, 7 and 8 share a class but not a defect.

Adjudicated, by item: **0 BLOCKER · 0 HIGH · 7 MEDIUM · 1 LOW** (8 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 0 HIGH · 7 MEDIUM · 1 LOW** (8 findings).

Every id keeps its bracketed binding grade, and I re-grade none. Id 3 was graded low by its finder and medium by the skeptic, and medium is its binding grade.

No twin flag is raised. Refuted id 2 is about the rebind's two exit codes for a `READY — none yet` card, a split the spec designs. Refuted id 10 is about the wording of a door refusal. Neither describes the defect of a confirmed finding.

## Run integrity

- Lenses **5/5** returned, **0 DIED**.
- Skeptic batches **5/5** returned, **0 DIED**.
- **0** contradictory verdicts were demoted to unverified, and **0** orphaned duplicate refutations were demoted to unverified.
- **0** duplicate refutations were counted as merged confirmations.
- **0** spurious verdicts were discarded, and **0** duplicates were found.
- Fixes on confirmed findings: **7** judged sound, **0** judged UNSOUND, **1** judged INSTANCE-ONLY (id 6), **0** none proposed, **0** NOT JUDGED. An INSTANCE-ONLY fix cures the cited instance and leaves its class standing. An unjudged fix is the finder's proposal and nothing more.
- Severity on confirmed findings: **0** UNGRADED by the skeptic (bound at the finder's grade), **1** RE-GRADED by the skeptic (id 3).
- Unverified findings: **0** answered UNCERTAIN by a skeptic, **0** with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 4 spec documents were supplied as `specs`, beside the range's commit messages.
- Checklist: 43 items, acquired by the harness from `--for-diff 8eb206180fa13319100631ec55f8ba7327cb7551..e2b506d82eca28a009e667fbed59478195aacc9d`. Each was assigned to exactly one of 5 lenses: security 9, correctness 9, seams 9, verification 8, intent 8.
- By design: the caller's byDesign.
- Refuted findings shown: 2. Same-address pairs shown: 0.
- Dispositions: unclassed values are refused. 43 class slugs were handed, and 234 leg names were read from `tools/gate-legs.json`.

Every integrity count is zero where it must be, so the run is complete.

## MEDIUM

### M1 — R5's untracked-brief probe opens a path it never checks (id 1)

- **Where:** `skills/session-kickoff/manifest-check.sh@9817f6ad:2492`, with the getline at line 2493. The route grammar that admits the path is at line 2455.
- **What is wrong:** When a brief is not in the tracked set, the new probe opens `root "/" brief` and offers the remedy if `getline` returns 0 or more. The brief is the body's `- brief:` field. Its grammar, `^- brief: [^ \t]+$`, lets the field hold `../` segments, a leading `/`, or shell metacharacters. Nothing is checked before the open, and the remedy is printed unquoted.
- **Consequence:**
  - A brief such as `../../../README.md` names a file outside the tree. It gets the refusal `... it is in this tree untracked, and git add -- ../../../README.md admits it`. That claim is false, and git refuses the remedy with "outside repository". The skeptic re-ran the gawk probe and it printed 1.
  - The probe also tells the caller whether any relative path outside the repository exists.
  - A non-normalised in-tree path such as `<dir>/prompts/../../other/x.md` gets a remedy that stages the normalised file. R5 tests the literal string against the tracked set, so the same refusal comes back after the remedy is followed.
  - A FIFO at the path blocks `getline`, and with it `--card --append`, with no bound.
  - A path that holds shell metacharacters is handed to the agent as a command to paste.
  - The append still refuses, so nothing is wrongly admitted. The damage is a false remedy on a path the agent writes itself, so the effect is contained.
- **Fix (judged SOUND by the skeptic):** In the awk, check the brief before the getline. Offer the remedy only when the brief starts with `dir "prompts/"` or equals `dir "README.md"`, has no `..` segment and no leading `/`. In awk that is `brief !~ /(^|\/)\.\.(\/|$)/ && substr(brief,1,1) != "/"`. Otherwise print the plain `is not a tracked file` refusal. Better still, decide "exists untracked" in bash before the awk and pass the result in. Use `[ -f "$ROOT/$brief" ] && [ ! -p ... ]`, or `git -C "$ROOT" ls-files --others --exclude-standard -- "$brief"`. Quote the path in the printed remedy: `git add -- '<path>'`. The folder condition also cures M2.
- **Left-shift gate:** Add an arm behind the `manifest-check self-test` leg. A body with `- brief: ../<an existing file outside the worktree>` must get the refusal without the "in this tree untracked" remedy. Staged against the current line 2493, that arm is red. For the class, add a bug-class checklist entry: a path taken from a record body is checked for containment before any open.

### M2 — R5's remedy promises admission for a brief that the folder arm refuses next (id 9)

- **Where:** `skills/session-kickoff/manifest-check.sh@9817f6ad:2493`, inside the R5 block at lines 2489-2496.
- **What is wrong:** The untracked arm, `if (!(brief in T))`, runs before the folder arm, `else if (index(brief, dir "prompts/") != 1 && brief != dir "README.md")`. An untracked brief that exists in the tree outside `prompts/`, such as `notes/brief.md`, gets the remedy `git add -- notes/brief.md admits it`, and the folder is never checked. The base's line 2443 was a bare `is not a tracked file`, so this diff introduced the defect.
- **Consequence:** A user who runs that `git add` is refused again by R5: `... is neither under <memroot>/builds/<b>/prompts/ nor <memroot>/builds/<b>/README.md`. Spec 3 §1 promises that the refusal names "the command that admits it", and `help/orientation-card.md` repeats the promise. Neither holds for this input. The user stages a file in the wrong place for nothing. The card stays unwritten and correct, so the effect is contained. The new arm uses only a brief under `$QB/prompts/`, so no arm tests this path.
- **Fix (judged SOUND by the skeptic):** Add the `git add` remedy only when the brief would pass the folder check: `index(brief, dir "prompts/") == 1 || brief == dir "README.md"`. The alternative is to run the folder check before the tracked check. M1's fix includes this condition, so one change to the remedy's guard closes both items.
- **Left-shift gate:** Add an arm behind the `manifest-check self-test` leg. An untracked file that exists in worktree B outside `$QB/prompts/` must be refused by R5 with no `git add` in the line. For the class, add a checklist entry: a refusal's remedy must clear every later check that the same input meets.

### M3 — the tree cell locates its tree without `GIT_DIR` and reads its state with it (id 3)

- **Where:** `skills/session-kickoff/manifest-check.sh@9817f6ad:2002`, where `render_tree_cell` calls `derive_head_state "$CARD_TREE"`. `derive_head_state` is at lines 1243-1248. `CARD_TREE` is resolved at line 1068.
- **What is wrong:** Two copies of one rule disagree. Line 1068 resolves `CARD_TREE` with `unset GIT_DIR GIT_WORK_TREE; git -C "$CARD_CWD" rev-parse --show-toplevel`. `derive_head_state` reads branch, HEAD and dirt with `git -C "${1:-.}"` three times and unsets neither variable. Its tree argument is new in this diff.
- **Consequence:** When the SessionStart hook runs with `GIT_DIR` or `GIT_WORK_TREE` exported, the exported value overrides `-C`'s discovery. The `tree —` cell would then name the payload's worktree path beside the branch, BASE and dirty count of the repository `GIT_DIR` names. That card is wrong, and the scratch guard compares against it. The path is narrow, and the effect is limited to one cell. The card's older `CARD_TREE` reads (lines 1802 and 3085) behave the same way at the base.
- **Fix (judged SOUND by the skeptic):** When a tree argument is given, run the three git reads in `derive_head_state` in a subshell that unsets both variables, as lines 1068, 1094 and 1100 do. For example: `(unset GIT_DIR GIT_WORK_TREE; git -C "$1" ...)`.
- **Left-shift gate:** Add an arm behind the `manifest-check self-test` leg. Run the startup write with `GIT_DIR=<primary>/.git` exported and a payload `cwd` that names a worktree on another branch. Assert that the cell's branch is the worktree's. For the class, add a checklist entry: every `git -C "<tree>"` read of a tree the checker located with `GIT_DIR` unset also unsets it.

### M4 — the suite's assertion floor is not raised for the arms this build adds (id 4)

- **Where:** `skills/session-kickoff/manifest-check.test.sh@cce20a09:2653`, `FLOOR_ASSERTIONS=450`.
- **What is wrong:** The diff adds about 15 ok rows:
  - 1 for dReboundCard AC1 at about line 1250.
  - About 10 for the rebind block at lines 1871-1897.
  - 3 for RB3 at lines 1975-2026.
  - 1 for the new pointers-bound plant's row in the `--list` loop.

  The floor still reads 450, the base's value, and its newest ledger line is still KICK-aKeptRoute-3's. `git log -G'FLOOR_ASSERTIONS'` over the range returns no commit. The comment above the floor says it is "RAISED in the same commit as those arms", and every earlier arm-adding unit raised it: 443, 444, 449, 450.
- **Consequence:** The comment says "an unraised floor is the one thing that lets a later edit delete the arms and red nothing". Someone could delete the rebind, R5-remedy or `CARD_BOUNDARY_BOUND` arms, or strand them past an exit, and the suite would stay green. The gate does not protect the arms this build relies on as its evidence. The effect is limited to the gate's coverage.
- **Fix (judged SOUND by the skeptic):** Raise `FLOOR_ASSERTIONS` by the number of ok rows the four units add, counted off the blocks. Add one `+N: RAISED by KICK-dReboundCard-1..4` ledger line that names each block and the pointers-bound plant row, in the same way as the earlier entries.
- **Left-shift gate:** Extend the `manifest-check self-test` leg, or add a check beside `testsuite counts (every bar self-test prints one)`, that is red when a diff adds `pass=$((pass+1))` rows to the suite and leaves `FLOOR_ASSERTIONS` unchanged.

### M5 — four of `--card --rebind`'s refusals have no arm (id 6)

- **Where:** `skills/session-kickoff/manifest-check.test.sh@cce20a09:1892`. The refusals are in `write_card_rebind` at `skills/session-kickoff/manifest-check.sh@9817f6ad:2640` to line 2670, and the `rebind:b` arm is at line 242 (the case at line 145).
- **What is wrong:** The only rebind arms are at test lines 1871-1897. They cover AC1, AC2, a missing card (exit 2) and a none-yet card (exit 1 plus `cmp`). No arm runs the following:
  - The no-pair refusal from `CARD_REBIND_AWK` (`exit bad`).
  - The `holds $n READY lines` refusal. The match at test line 1752 belongs to the append verb.
  - The `has no commit` refusal (BASE unborn).
  - The `rebind:b` `--build` refusal.
  - The in-lock door's `shape ready` and `shape 1` paths.

  Spec AC4 (spec-2 lines 247-252) includes `--card --rebind --build x` exiting 2 with `--build is the build card's flag`. The AC4 `New arm:` line (spec line 276) and the suite leave that clause out. S-list lines 37-38 require the no-pair and unborn refusals to leave the card byte-identical. The KICK-dReboundCard-2 acceptance ledger says these refusals were seen only in the builder's scratch harness.
- **Consequence:** If any of these refusals breaks, the suite stays green. The no-pair refusal is the only thing that stops a rebind from rewriting a READY line it cannot parse. A broken refusal could also change the card on a path the help page says leaves it byte-identical. The effect is limited to test coverage.
- **Fix (judged INSTANCE-ONLY by the skeptic; this is the skeptic's class-level fix):** Add rows (a) to (d) below. Each checks its exit code, its message, and that `cmp` reads the card byte-identical. Also add an arm for the in-lock door refusals (`shape ready` and `shape 1`). That arm must change the stored card between the pre-check and the door. It can hold the card lock and reset the card while rebind waits, or use a test-only hook. Without it, those two paths stay untested. The finder's proposal cures the cited instance alone. It adds four rows after line 1897, each run in worktree B:
  - (a) `--card --rebind --build x --session $RB` exits 2 with `--build is the build card's flag`.
  - (b) A copy of a kickoff card whose READY line has no `base <hex>` field. Rebind exits 2 with `carries no '<branch> · base <sha>' pair`, and the card is unchanged.
  - (c) A card with two READY lines. Rebind exits 2 with `holds 2 READY lines`, and the card is unchanged.
  - (d) A fresh `git init` worktree with no commit. Rebind exits 2 with `has no commit`.

  For each row, record the staged break that turns it red, for example deleting `exit bad` from the awk END or deleting the `rebind:b` case.
- **Left-shift gate:** For the class, change the build method's acceptance ledger so a refusal or criterion counts as observed only through a named suite arm and its staged break. A ledger line saying it was "seen in the scratch harness" does not count. A spec's `New arm:` line must cover every clause of its AC, and the review checklist should compare the two.

### M6 — dReboundCard-1 AC4, the drift cell keeping the hook tree's HEAD, has no arm (id 7)

- **Where:** `skills/session-kickoff/manifest-check.sh@9817f6ad:1998`, the `local ... HEAD_BRANCH=$HEAD_BRANCH HEAD_SHA=$HEAD_SHA HEAD_DIRTY=$HEAD_DIRTY` in `render_tree_cell` (line 2001). `render_card` calls `render_tree_cell` at line 1284 and `derive_drift_line` at line 1286, in the same subshell.
- **What is wrong:** When `CARD_TREE` differs from `ROOT`, those locals are the only thing that keeps the hook tree's HEAD for the `drift —` comparison. The suite's only `drift —` arms are at `manifest-check.test.sh@cce20a09:1391` to line 1408. They run in the single-tree repo `drifthist` with no payload `cwd`. The payload-cwd card block at lines 1235-1265 checks only the tree cell. Spec AC4 (spec-1 line 201) names the red case, and its only evidence is KICK-dReboundCard-1 ledger line 17, which reports a mutant seen by hand.
- **Consequence:** A later edit that drops the locals leaks the payload tree's HEAD into the drift comparison. Every desktop-worktree card then shows wrong drift, and the suite stays green. The effect stays inside the drift cell of worktree cards.
- **Fix (judged SOUND by the skeptic):** Add an arm to the card-file block near test line 1245, built to the spec's AC4 fixture:
  1. Commit once more in CWT2 so it is ahead of the clone.
  2. Plant `$CCLONE/.git/drift-history.tsv` with its header and one row naming the clone's HEAD.
  3. Pipe `{"session_id":...,"cwd":"$CWT2"}` to `--card --write` from CCLONE.
  4. Assert that the `drift —` line contains ` · HEAD · ` and that the `tree —` line names CWT2's HEAD.
  5. Record the arm red with the three locals removed from `render_tree_cell`.
- **Left-shift gate:** This is the class in M5's gate: an AC whose red case is observed only by hand is not discharged. The `manifest-check self-test` leg carries the arm.

### M7 — dReboundCard-3 AC3, a missing brief keeping the bare refusal, has no arm (id 8)

- **Where:** `skills/session-kickoff/manifest-check.test.sh@cce20a09:1979`, the only new R5 brief row (RB3 AC1, lines 1975-1979). The remedy's guard is `(getline l < f) >= 0` at `skills/session-kickoff/manifest-check.sh@9817f6ad:2493`.
- **What is wrong:** Spec 3 S1 says S1 is "Observed by AC1 and AC3", but only AC1 has an arm. No row routes a brief path that does not exist or that names a directory, and no row asserts that `git add` is absent. The `is not a tracked file` check at test line 1970 is for an R4 spec. Spec-3 AC3 (line 163) is covered only by KICK-dReboundCard-3 ledger line 17, a by-hand observation. The ledger also notes that the guard works only because gawk returns -1 for a missing path and for a directory.
- **Consequence:** If the comparison changes to `> -1` or `!= -1`, or the suite runs on an awk whose getline on a directory returns 0, the refusal prints `git add -- <path>` for a path git cannot add. The suite stays green. The consequence is a misleading remedy line, which is contained.
- **Fix (judged SOUND by the skeptic):** After the RB3 AC1 row, add a row that routes TOOL-zCardFixture-10 with a brief path under `$QB/prompts/` that does not exist. Use `check_route_refusal`, expect `is not a tracked file;`, and assert that `$CARD_OUT` does not contain `git add`. Add a second row whose brief path names a directory, such as `$QB/prompts`. Record the rows red under the staged break of `>= 0` changed to `>= -1`.
- **Left-shift gate:** This is the class in M5's gate. A spec's "Observed by" list must name an arm for each AC it cites. If M1's fix moves the existence test into bash, these rows still pin the bare refusal.

## LOW

### L1 — the checker's usage header omits `--card --rebind` (id 5)

- **Where:** `skills/session-kickoff/manifest-check.sh@9817f6ad:36`, within the usage header at lines 19-41. The verb is accepted by the parser at line 220, named in the `--card` error at line 234, and refused with `--build` at line 242.
- **What is wrong:** The header lists `--write`, `--replay`, `--path`, `--append`, `--check`, `--publish`, `--follow`, `--lookup`, `--pointers`, `--boundary` and `--fixture-run`, but not `--rebind`. `help/orientation-card.md` and `RESUME.md` document the verb.
- **Consequence:** The file ships to adopters through the junction. A reader of the checker's synopsis will not learn that rebind exists, that it needs `--session`, or that it takes no `--build`. The two verb lists inside this one file now disagree. Behaviour is unchanged.
- **Fix (judged SOUND by the skeptic):** After the `--boundary` entry, add a header line such as `#   manifest-check.sh --card --rebind --session <sid>   # re-point the stored card's tree — line and READY branch/base to this tree`.
- **Left-shift gate:** Add a `manifest-check self-test` arm that compares the `--card` verbs in the parser's case against the usage header's `manifest-check.sh --card --<verb>` lines and is red on a verb missing from either list.

review-shape kind=diff-review round=1 intensity=full at=synth raw=10 confirmed=8 refuted=2 merged=0 unverified=0 blocker=0 high=0 medium=7 low=1 agents=11 out-tokens=75431 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | skills/session-kickoff/manifest-check.sh@9817f6ad:2492 | medium | medium | confirmed | The base's R5 line (8eb20618 manifest-check.sh@3863d647:2443) was a bare 'is not a tracked file'. This diff adds the probe at :2492-2493, which opens root "/" brief with no path check. The route grammar at :2455 is `^- brief: [^ \t]+$`, so `../` segments pass. I re-ran the finder's gawk probe on the worktree path plus ../../../README.md and it printed 1. A brief that leaves the tree therefore gets the claim 'in this tree untracked, and git add -- <path> admits it', which is false: git refuses a path outside the repository. A non-normalised in-tree path gets a remedy that never satisfies the literal `brief in T` test. The probe also takes any regular file, and a FIFO would block. The append still refuses, so nothing is wrongly admitted. The damage is a false remedy line on a path the agent writes itself, so the effect is contained. | sound | - | new:remedy-probe-opens-an-unchecked-path |
| 2 | correctness | skills/session-kickoff/manifest-check.sh@9817f6ad:2662 | low | - | refuted | Spec KICK-dReboundCard-2 lists the pre-checks first. Item 3, the none-yet case, exits 1, and the code does this at manifest-check.sh@9817f6ad:2646-2647. The same section then says: 'A door refusal prints the append's words for its CARD_DOOR_WHY ... and exits 2'. The door-mode section names `shape <n>` as the refusal for a card a writer reset after the pre-check. So the 'shape 1' arm at :2662 exiting 2 is the specified behaviour, not a contradiction of S2. Its message also names /session-kickoff. The two exit codes reflect a split the spec designed, not a drift between copies of one rule. | unsound | - | - |
| 3 | correctness | skills/session-kickoff/manifest-check.sh@9817f6ad:2002 | low | medium | confirmed | Confirmed in the code. manifest-check.sh@9817f6ad:1068 resolves CARD_TREE with `unset GIT_DIR GIT_WORK_TREE; git -C "$CARD_CWD" rev-parse --show-toplevel`. render_tree_cell (:2002) then calls `derive_head_state "$CARD_TREE"`, and derive_head_state (:1243-1247) runs `git -C "${1:-.}"` three times without unsetting either variable. Its tree argument is new in this diff: at the base it took no argument. An exported GIT_DIR overrides -C's discovery, so the cell would print the payload's worktree path alongside the branch, BASE and dirty count of the repository GIT_DIR names. This needs a SessionStart hook launched with GIT_DIR exported, which is a narrow path. The effect is limited to one cell, and the card's older CARD_TREE reads (:1802, :3085) behave the same way at the base. Graded medium. | sound | - | class:two-answers-to-one-question |
| 4 | seams | skills/session-kickoff/manifest-check.test.sh@cce20a09:2653 | medium | medium | confirmed | Confirmed in the code. manifest-check.test.sh@cce20a09:2653 still reads FLOOR_ASSERTIONS=450, the base's value, and its newest ledger line is still KICK-aKeptRoute-3's. `git log -G'FLOOR_ASSERTIONS'` over the range returns no commit, yet the diff adds 47 lines of arms to the test file, including dReboundCard-tagged `echo "ok ..."; pass=$((pass+1))` rows such as the dReboundCard-2 AC4 byte-identical check. The floor's own comment requires a raise in the same commit as new arms, and every earlier unit did so. With the floor unraised, the new arms could be deleted or stranded past an exit and the suite would stay green. The effect is limited to the gate's coverage of these arms, so this is medium. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
| 5 | seams | skills/session-kickoff/manifest-check.sh@9817f6ad:36 | low | low | confirmed | The usage header at skills/session-kickoff/manifest-check.sh lines 19-41 lists --write, --replay, --path, --append, --check, --publish, --follow, --lookup, --pointers, --boundary and --fixture-run, and has no --rebind line. This diff added --rebind to the parser at line 220, to the --card error at line 234 and to the rebind:b --build refusal at line 242, so the header and the parser in the same file now disagree. The defect is only documentation and changes no behaviour. | sound | - | class:amendment-leaves-its-other-half-standing |
| 6 | verification | skills/session-kickoff/manifest-check.test.sh@cce20a09:1892 | medium | medium | confirmed | The only rebind arms in skills/session-kickoff/manifest-check.test.sh are at lines 1871-1897: AC1, AC2, a missing card (exit 2) and a none-yet card (exit 1 plus cmp). No suite arm runs four refusals in write_card_rebind (manifest-check.sh 2640-2670): `holds $n READY lines`, `has no commit` (BASE unborn), the CARD_REBIND_AWK no-pair refusal (`exit bad`) and the rebind:b --build refusal at line 242. The 'holds 2 READY lines' match at test line 1752 belongs to the append verb, not rebind. Spec AC4 (spec-2 lines 247-252) requires `--card --rebind --build x` to exit 2 with `--build is the build card's flag`, but the AC4 New arm line (spec line 276) and the suite leave that clause out. S-list lines 37-38 also require the no-pair and unborn refusals to leave the card byte-identical. If any of these refusals breaks, the suite stays green. The effect is limited to test coverage, so medium. | instance | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 7 | verification | skills/session-kickoff/manifest-check.sh@9817f6ad:1998 | medium | medium | confirmed | render_tree_cell at manifest-check.sh@9817f6ad:1998 now declares `local ... HEAD_BRANCH=$HEAD_BRANCH HEAD_SHA=$HEAD_SHA HEAD_DIRTY=$HEAD_DIRTY` before it calls derive_head_state "$CARD_TREE". render_card calls it at line 1284 and then derive_drift_line at 1286, so those locals are what keep the hook tree's HEAD for the drift comparison. In manifest-check.test.sh the only `drift —` arms are at 1391-1408. They run in the single-tree repo `drifthist` with no payload cwd. The payload-cwd card block at 1235-1265 checks only the tree cell (dReboundCard AC1) and never reads the drift line. Spec AC4 (spec-1 line 201) states the red case as 'render_tree_cell leaves B's HEAD_SHA behind', and its only evidence is the ledger line 17 note about a mutant observed by hand. Dropping the locals would therefore leave the suite green. The effect stays inside the drift cell of worktree cards, so medium. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 8 | verification | skills/session-kickoff/manifest-check.test.sh@cce20a09:1979 | medium | medium | confirmed | At manifest-check.sh@9817f6ad:2493 the remedy is gated on `(getline l < f) >= 0`. The test file's only new R5 brief row is RB3 AC1 at 1975-1979, the untracked-but-present case. No row routes a brief path that does not exist, or one that names a directory, and none asserts that `git add` is absent. The nearby 'is not a tracked file' check at 1970 is for an R4 spec. Spec-3 AC3 (line 163) requires a missing brief to keep `is not a tracked file;` without `git add`, and only the KICK-dReboundCard-3 ledger line 17, a by-hand observation, covers it. A comparison change that printed the remedy for a missing path would stay green. The consequence is a misleading remedy line, contained, so medium. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 9 | intent | skills/session-kickoff/manifest-check.sh@9817f6ad:2493 | medium | medium | confirmed | At e2b506d82, lines 2489-2496 of manifest-check.sh run `if (!(brief in T))` before `else if (index(brief, dir "prompts/") != 1 && brief != dir "README.md")`. When an untracked brief exists in the tree, the code appends `: it is in this tree untracked, and git add -- <brief> admits it` and never checks the folder. Take a brief outside prompts/ that is not the README. Once it is added, it reaches the folder arm and is refused again by R5. So the `admits it` promise is false for that input. The diff introduced this: at the base, line 2443 was a bare `is not a tracked file`. Spec 3's new arm (line 183) uses only a brief under prompts/, so nothing tests this path. The effect is contained: the user gets misleading advice and stages a file for nothing, while the card stays unwritten and correct. | sound | - | new:remedy-offered-before-the-check-that-refuses-it |
| 10 | intent | skills/session-kickoff/manifest-check.sh@9817f6ad:2664 | low | - | refuted | Spec 2 lines 123-124 say a door refusal prints the append's words with `appended` read as `rebound`. The append's absent line (manifest-check.sh@9817f6ad:2622) ends `before appending to it, and nothing was appended`. Line 2664 swaps exactly that word, giving `... before appending to it, and nothing was rebound`, so it follows the spec as written. The word `appending` is not the word the spec names. The advice is also correct: a card written fresh with --card --write reads READY — none yet. Refusal 3 refuses to rebind such a card, so the card has to be written and then appended to (by a kickoff) before it can be rebound. The proposed `before rebinding it` would leave out that needed step. | unsound | - | - |
