**Serves:** diff-review TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

# Diff review, round 1: TOOL-aUntrackedPacket-1, the untracked packet and the re-pin judged by its output

Tier-2 · 2026-12-23 · on `branch/fix-packet-bd1303` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). One attended build, closing the ask TOOL-aCountedHours-18. It makes two changes:

- **The packet:** the chain packet is rendered where it is read, and no commit holds it.
- **The re-pin:** moving an instrument's pin inside a live chain run is judged by running the graded commands on both versions and comparing their outputs. Before, the owner typed a yes.

Line refs are pinned to blobs at the reviewed sha `36c4a2ea`. In this report `packet.py`, `open.py`, `schedule.py`, `carries.py`, `deviations.py`, `asbuilt.py` and `bare-ids.py` are the dClosedLoop instruments under `memory/builds/dClosedLoop/build/`.

**Reviewed range:** `2199c446a025c1c1743a60dfb45e5780cb695556...36c4a2ea8026c6604eb5d2b62de3635baf98c62a`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. Two items are HIGH and should be fixed before the build closes. In both, a re-pin inside a live run can read `same` and move the pin with no `--reason`, although the output that matters was never compared.

- H1: two equal refusals of a graded command read as `same`.
- H2: the graded commands leave out the instruments that load the one being moved.

Four items are MEDIUM and one is LOW:

- M1: the re-pin fixture's git acts on whatever repository an exported `GIT_DIR` names.
- M2: a packet is deleted while another graded command is reading the same folder.
- M3: no suite arm reaches the decision to refuse a re-pin, the pins write or the command table.
- M4: the compare's plants reach two of its branches, and the others have no arm.
- L1: a chain registry that is present but names no build has no arm.

Six of the seven items are about the re-pin. No finding was confirmed against rendering the packet locally or against its removal from the tree.

## Review shape

Intensity **full** · raw **13** · confirmed **11** · refuted **1** · merged **1** · unverified **0** (0 uncertain) · precision **0.92**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 3 | 2 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 5 | 4 | 1 | 0 | 0 | 0 | 0.80 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

The 11 confirmed findings form **7 items**. H1 holds three findings, H2 and M3 hold two each, and the other four hold one each.

Adjudicated, by item: **0 BLOCKER · 2 HIGH · 4 MEDIUM · 1 LOW** (7 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 5 HIGH · 5 MEDIUM · 1 LOW** (11 findings).

Every finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 1 duplicate refutation counted as a merged confirmation, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 5 judged sound, 0 judged UNSOUND, 6 judged INSTANCE-ONLY (each cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: no spec was supplied to the harness. The intent lens had the caller's statement and the range's commit messages.
- Checklist: 50 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 5 lenses: security 10, correctness 10, seams 10, verification 10, intent 10.
- By design: the caller's byDesign, and 1 invariant from the checklist's by-design block.
- Shown to synthesis: 1 refuted finding and 0 same-address pairs. Id 10 says no suite runs `open.py`, and it is a twin of nothing confirmed. Id 2 is the merged finding, a duplicate of id 1 (H1).
- Dispositions: unclassed is `refuse`. 50 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or batch died, and no verdict was demoted or discarded.

The wrong `same` of H1 was reproduced by calling `check_outcomes` on two equal outcomes. H2 was established from the command table and the source. Nobody ran a real `--repin` for this review.

## HIGH

### H1. Two equal refusals of a graded command read as `same` (ids 1, 7, 12)

- **Where:** `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:632` (`derive_no_answer`, inside `check_outcomes`). The refusals it misses are printed at:
  - `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-open.py@2ff8826e:711`
  - `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-schedule.py@6184e571:110` and `:141`
- **What is wrong:** a pair of runs should read `unmeasured` when either side measured nothing. The function recognises a time limit, a traceback, exit 2, a nonzero exit with an empty stdout, and a missing packet. `open.py` and `schedule.py` print some refusals on stdout and exit 1, so none of those tests sees them. The missing-packet test applies to `packet.py --check` alone. An exit 0 with an empty stdout on both sides also reads `same`.
- **Seen:** the skeptics called `check_outcomes` on two equal outcomes with exit 1 and stdout `open: refused: x`. It returned `('same', [], [])`. A `schedule.py` claim refusal gave the same answer.
- **How a run gets there:** the tree must hold a fault that `packet.py --check` does not refuse on. Two examples are an unreadable `opened:` date, which only `open.py` checks, and a claim by a node user the fleet file does not list, which only `schedule.py` checks. The packet rows then still match.
- **Consequence:** `--repin` moves the pin with no `--reason` and records `verdict same`, although no output of the changed instrument was compared. This compare replaced the owner's typed yes. The docstring and the spec both promise that two equal failures never match. The path is narrow: `open.py` does not refuse on today's tree.
- **Fix:** let each row of `derive_graded_commands` say what an answer from that command looks like, and read anything else as unmeasured.
  1. Each command declares the start of its report's first line, for example `open: check of`, `open: summary of` or the schedule table's header. A nonzero exit without it is unmeasured. This is id 1's fix, judged SOUND.
  2. Each command also declares the exit codes that mean it measured something. That is 0 alone for the `schedule.py` table and `open.py --summary`, and 0 and 1 for the `--check` and `--report` forms. Any other code is unmeasured, and so is an empty stdout at any code. This is the skeptic's class-level fix for id 7.
- **What the narrower proposals leave open:** the finders of ids 7 and 12 proposed matching `<name>: refused: `. Both were judged INSTANCE-ONLY: they cure `open.py`, but the `schedule.py` lines do not hold that text. The skeptic's class-level fix for id 12 matches `\w+: refused: |schedule: ` instead. Step 1 covers both shapes without listing refusal wordings.
- **Watch, with H2:** H2's fix adds the plain and `--opened` runs of `bare-ids.py`. Those print no header, and with no hits they exit 0 with an empty stdout. Their rows must declare that as an answer, or every re-pin that grades them reads `unmeasured`.
- **Left-shift gate:** plants asserted in CP12 of `tools/chain-packet.test.sh`, in the `chain-packet self-test` leg. Each pair is equal in both versions, exits 1 and must give `verdict unmeasured`:
  - one stub printing `stub: refused: x`;
  - one stub printing a plain `stub: x`, the `schedule.py` shape.
  - See both read `same` on the current code first.

### H2. The graded commands leave out the instruments that load the moved one (ids 3, 13)

- **Where:** `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:591` (`derive_graded_commands`, its table at line 594). The spec's table, in `memory/builds/aUntrackedPacket/spec/2026-12-23-spec-TOOL-aUntrackedPacket-1.md`, has the same gap: `packet.py`, `bare-ids.py`, none more.
- **What is wrong:** the table is keyed on the moved file alone and ignores which other instruments load it.
  - **`bare-ids.py`** is graded by `packet.py --check` alone, which calls only its `read_roster`. `deviations.py` also calls its `read_asks` and `read_roster_units`, at `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-deviations.py@47182f20:657`, `:658` and `:747`.
  - **`deviations.py`** is graded without `asbuilt.py --check`, though `asbuilt.py` loads it and uses its `read_record` and `check_baseline`.
  - **`carries.py`** is loaded by `deviations.py`, and `open.py` reaches every other instrument through `packet.py`. None of those outputs is graded either.
- **Seen:** a skeptic ran `derive_graded_commands` for each instrument with `dTotalRecall` live. `bare-ids.py` got only `packet.py --check dTotalRecall`.
- **Consequence:** a change to `read_asks` can alter the departures report's run kind and open asks while every packet stays byte-identical. `--repin bare-ids.py` then says `same`, moves the pin with no reason and records that verdict. The change in graded output is neither caught nor recorded. The base asked for the owner's yes here, so this diff introduced the false `same`. Two live runs, `dTotalRecall` and `dWellOiledMachine`, hold asks that report reads. The path is narrow: it takes an edit to those functions during a live run.
- **Fix:** grade every instrument by its own outputs and by those of every instrument that loads it, directly or through another. This is id 3's main rule, judged SOUND, and the skeptic's class-level fix for id 13. Let the table carry an explicit script path, because it now always runs the moved file. Beside `packet.py --check <slug>` for each live build:

| Instrument moved | Graded commands |
|---|---|
| `bare-ids.py` | its plain and `--opened` runs, `deviations.py --report <slug>` per live build, `asbuilt.py --check`, `open.py --check` and `--summary` |
| `carries.py` | its own two, `deviations.py --report <slug>` per live build, `asbuilt.py --check`, `open.py --check` and `--summary` |
| `deviations.py` | its own report, `asbuilt.py --check`, `open.py --check` and `--summary` |
| `asbuilt.py`, `schedule.py` | their own, `open.py --check` and `--summary` |
| `packet.py` | `open.py --check` and `--summary` |
| `open.py` | its own two, as now |

  Correct the spec's table to match.
- **What the narrower proposals leave open:** id 13's finder proposed adding only `deviations.py --report` for `bare-ids.py`, judged INSTANCE-ONLY. The "at minimum" list in id 3 would also miss `open.py` for a `packet.py` re-pin.
- **Left-shift gate:** an arm in `tools/chain-packet.test.sh` that derives the loads between instruments from their source, and reds when a loader's output is missing from the loaded instrument's row. Check the build once by hand too: in a scratch clone with a live run, commit a change to `read_asks` that drops one ask, and expect `--repin bare-ids.py` to say `different`.

## MEDIUM

### M1. The re-pin fixture writes to the repository an exported `GIT_DIR` names (id 4)

- **Where:** `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:816` (`run_repin_fixture`), through `run_git_in` at line 534. `run_landing_fixture` at line 692 has the same fault.
- **What is wrong:** the fixture builds a scratch repository in a temporary folder, but its git calls inherit the whole environment. `run_graded`, added in the same change, does strip the variables in `tree_lib.GIT_ENV_LEAKS`. With `GIT_DIR` exported, as git does for a hook, `init`, `config`, `add` and `commit` act on the repository that variable names. An ambient `commit.gpgsign=true` also reaches the commits.
- **Seen:** the skeptic exported `GIT_DIR` to a throwaway repository and ran the `repin-same` plant. The throwaway gained two `stub` commits, a `user.name` of `fixture` and `core.autocrlf=false`, and the plant still answered `same`. The signing half was read and not run.
- **Consequence:** a `--fixture --plant repin-*` call in that state leaves stray commits and a fixture identity in a real repository. Where commits are signed, the plant can refuse for a reason that is not the compare, and CP12 reds. The effect is contained: it needs an exported `GIT_DIR`, and nothing is lost.
- **Fix (the skeptic's class-level fix; the finder's was judged INSTANCE-ONLY):**
  1. Add an `env` argument to `run_git_in`.
  2. Have both `run_landing_fixture` and `run_repin_fixture` pass an environment less `tree_lib.GIT_ENV_LEAKS` for every git call. That includes the `read_landed_derivation` and `run_compare` calls they make over a scratch root, and the direct `git cat-file` in `run_compare`.
  3. Set `commit.gpgsign=false` in both fixtures.
  4. Leave calls over the real root unchanged.
- **What the finder's proposal leaves open:** it covers the re-pin fixture alone. The landing fixture commits and pushes through the same call.
- **Left-shift gate:** an arm in `tools/chain-packet.test.sh` that exports `GIT_DIR` to a throwaway repository and runs one plant of each fixture. The throwaway's HEAD and config must be unmoved.

### M2. A packet is deleted while another graded command reads its folder (id 5)

- **Where:** `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:622` (`run_graded`). The reader is `memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-deviations.py@47182f20:421` and `:477`.
- **What is wrong:** up to four graded commands run at once in one worktree. `packet.py --check <slug>` writes a packet under that build's `prompts/`, and `run_graded` deletes it as soon as the command ends. A `deviations.py` re-pin runs `--report <slug>` beside it, which lists the whole build folder and then reads each file.
- **Consequence:** one of two failures, depending on timing.
  - The packet is listed and then gone. The report dies in a traceback, the pair reads `unmeasured`, and a harmless re-pin asks for a reason.
  - On Windows, the reader holds the file open. The delete raises `PermissionError`, nothing catches it, and the re-pin ends in a traceback.
  - The effect is contained: the pin never moves wrongly. The window is narrow, about 0.2 s to list and read a live build's folder. The skeptic saw the `PermissionError` on an open file but did not trigger the race itself.
- **Watch, with H2:** H2's fix runs `deviations.py --report` for two more instruments, so more re-pins meet this race.
- **Fix (judged SOUND by the skeptic):**
  1. Read a packet's bytes when its command ends, and delete all the packets only after the pool has drained.
  2. Keep a packet from appearing in the middle of a report's listing. Run the packet checks and the instruments' own commands as two successive batches, or give each its own worktree.
- **Left-shift gate:** a plant with two commands, asserted in CP12. One stub writes a packet, and the other loops over listing and reading that `prompts/` folder. It must read `same`.

### M3. No arm reaches the decision to refuse a re-pin, the pins write or the command table (ids 6, 8)

- **Where:** `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:791`, the refusal in `cmd_repin`. The suite stops short of it at `tools/chain-packet.test.sh@1a9fb1a6:750` (CP12).
- **What is wrong:** CP12 runs only the three `repin-*` plants, which return the compare's verdict and never enter `cmd_repin`. Four things therefore have no standing check:
  - the refusal of a verdict other than `same` without `--reason`, and of an empty `--reason` (line 766);
  - `write_pins` (line 482);
  - the folding in `render_repin` (line 676), which stops an output forging a pin line;
  - `derive_graded_commands` (line 591).
- **What is disclosed:** the suite's header says a real `--repin` over a live run is not checked. It does not name the refusal decision. The spec's AC8 to AC10 and AC12 observe these once by hand, which guards no later edit.
- **Consequence:** the refusal replaces the owner's typed yes. If a later edit drops or inverts it, a changed grader is pinned with no reason and every suite stays green. The effect is contained: the code is correct as read, and a moved pin still shows in the tracked diff.
- **Fix:** one arm in fixture T that loads `packet.py` and drives `cmd_repin` itself. Id 6's fix was judged SOUND, and steps 4 and 5 are the skeptic's class-level fix for id 8.
  1. Make `scan_live_run` return a live run, replace `run_compare` with fixed `same`, `different` and `unmeasured` results, and make one pin stale. A pin equal to HEAD's blob returns early.
  2. Without `--reason`, `different` and `unmeasured` exit 1 and leave the pins file byte-identical. An empty reason is refused.
  3. With `--reason`, the pin line moves, exactly one record is added and earlier records stay. A reason holding a newline and backticks adds no line that reads as a pin.
  4. Compare what `derive_graded_commands` returns, for every instrument and two live slugs, with a literal table written in the test. Use the table as H2 corrects it: the skeptic's note lists today's rows, with nothing more for `packet.py` and `bare-ids.py`.
  5. Have the stand-in for `run_compare` record the commands it receives, so the arm shows `cmd_repin` passes that table on. Restore the fixture's pins file afterwards.
- **What the finder's proposal leaves open:** id 8's own proposal, judged INSTANCE-ONLY, is steps 1 to 3, which never look at the command table.
- **Left-shift gate:** that arm, in the `chain-packet self-test` leg. Stage it red by deleting the branch at line 791.

### M4. The compare's plants reach two of its branches (id 9)

- **Where:** `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:816` (`run_repin_fixture`).
- **What is wrong:** each plant runs one stub that writes no packet and exits 0 or 2. Only a stdout difference and the exit 2 rule are exercised, beside the plain match. These have no arm:
  - the time limit, a traceback, a nonzero exit with an empty stdout, and `no packet written`;
  - a difference in exit code, in stderr or in packet bytes;
  - a differing pair beside an unmeasured one;
  - `run_compare`'s own two unmeasured returns, and the collection of the packet file in `run_graded`.
- **Consequence:** any of those rules can be deleted with CP12 green, and two crashes could start to read as `same`. Packet bytes are the main evidence for a re-pin of `packet.py` or `bare-ids.py`. The effect is contained, because these rules work as written today. M3 is about what acts on the verdict, and this item is about the verdict itself.
- **Fix (the skeptic's class-level fix; the finder's was judged INSTANCE-ONLY):**
  1. Test `check_outcomes` over a literal table: one row per unmeasured reason, one per differing field, and one with both a differing and an unmeasured pair.
  2. Add a plant with a sleeping stub and a small `COMPARE_SECONDS`, and assert `the time limit was reached`.
  3. Run the real `run_compare` in the scratch repository on a pinned blob id the clone lacks, asserting `the pinned blob is not in this clone`. Run it on a head that is no commit, asserting `the worktree could not be added`.
  4. Run a stub with a slug that writes the packet file. Give it different bytes in its two versions and assert a packet difference. Then have it write no file and assert `no packet written`.
- **What the finder's proposal leaves open:** it is steps 1 and 2, which never reach `run_compare`'s own returns or the packet collection.
- **Left-shift gate:** assert all of these in CP12, in the `chain-packet self-test` leg. H1's two plants belong in the same table.

## LOW

### L1. A chain registry that names no build has no arm (id 11)

- **Where:** `tools/check-spec-tokens.test.sh@b3623a54:2269`, the new refusal arm. The rule is at `tools/check-spec-tokens.py@dced8129:1946`.
- **What is wrong:** the check refuses when `memory/project/chain.toml` is absent and when it is present but names no chain build. The suite plants only the absent file. The second case was observed once by hand, as AC6.
- **Consequence:** a later edit that refuses only on a missing file would leave the suite green. An empty or renamed `build` table would then read as no live chain runs and pass. Both cases go through one test today, so shipped behaviour is correct.
- **Fix (judged SOUND by the skeptic):** beside the absent arm, overwrite the registry with a comment-only file. Assert `the registry names no chain build` with exit 1 and no `[packet]` hit, and raise `FLOOR_ASSERTIONS` by one.
- **Left-shift gate:** that arm, in the `spec-tokens self-test` leg. Stage it red by guarding the raise on `not registry.is_file()` alone.

## Order of repair

1. H1 and H2 together. Both change the rows of `derive_graded_commands`, and H1's rule for an empty stdout must admit the `bare-ids.py` runs H2 adds.
2. M2 next, because H2 makes its race more frequent.
3. M3 and M4 after those, so their literal tables hold the corrected rows and rules.
4. M1 and L1 in any order.

review-shape kind=diff-review round=1 intensity=full at=synth raw=13 confirmed=11 refuted=1 merged=1 unverified=0 blocker=0 high=5 medium=5 low=1 agents=11 out-tokens=97713 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=5 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:637 | high | high | confirmed | derive_no_answer in packet.py catches only a time limit, a traceback, exit 2, a nonzero exit with empty stdout, and a missing packet where slug is set. open.py main prints `open: refused: ...` on stdout and returns 1. schedule.py chain() and claims() print on stdout and sys.exit(1). I re-ran the probe by importing packet.py: equal exit-1 outcomes with an `open: refused: X` stdout, and with a schedule claim refusal, both returned ('same', [], []). It is reachable: claims() refuses on an unlisted node user, which packet.py --check never reads, and read_opening_date refuses on a bad `opened:` value, which only open.py checks. In those states the packet rows still match and --repin moves the pin with verdict same and no --reason. The compare is new in this diff, and both its docstring and the spec promise that two equal refusals never match. The state is narrow, so high and not blocker. The fix is sound: requiring each command's report header on a nonzero exit covers both the open.py and schedule.py refusals, and a real findings exit keeps its header, so it is still compared. | sound | fixture-passes-by-finding-nothing | new:equal-refusals-read-as-agreement |
| 2 | correctness | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:632 | high | - | refuted | duplicate of id=1: the same missing case in derive_no_answer, the same open.py and schedule.py exit-1 stdout refusals, and the same consequence. The claim itself reproduces. The fix is sound on the same ground: the report-header test, or treating any nonzero schedule.py exit as unmeasured, covers each refusal named. | sound | vacuous-any-over-an-empty-input | - |
| 3 | correctness | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:591 | high | high | confirmed | I ran derive_graded_commands for each instrument with dTotalRecall live: bare-ids.py gets only `packet.py --check dTotalRecall`, and deviations.py gets that plus its own --report, with no asbuilt.py --check. deviations.py loads bare-ids.py and calls bareids.read_asks and read_roster_units in derive_run_kind, and read_roster_units again in read_report_sources. packet.py calls only bareids.read_roster, and its asks come from its own read_asks. So a change to bare-ids.py#read_asks can alter the run kind and open asks in the departures report while --repin says same and asks for no reason. asbuilt.py likewise uses deviations.read_record and check_baseline in its --check, which a deviations.py re-pin does not run. The spec's table repeats the gap (`packet.py`, `bare-ids.py`: none more), and its general note that changes the commands do not print are unchecked does not say a dependent instrument's report is skipped. It is not in the by-design list. It needs a change to those functions inside a live run, so high. The fix is sound: its main rule, grading every instrument that loads the moved one with the loader's own path in argv, also reaches open.py for a packet.py re-pin, which today gets no open.py command. The `at minimum` list alone would not reach that case. | sound | - | new:graded-set-omits-the-loaders |
| 4 | correctness | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:816 | medium | medium | confirmed | Reproduced in the scratchpad: I loaded packet.py, exported GIT_DIR to a throwaway repository and called run_repin_fixture('repin-same'). It returned ('same', [], []). The throwaway's branch gained two `stub` commits by `fixture`, and its config changed from user.name=real to user.name=fixture with core.autocrlf=false. run_git_in (line 534) passes no env, while run_graded strips GIT_ENV_LEAKS. The function is new in this diff. The gpgsign half I read and did not run: nothing overrides commit.gpgsign before the commits at line 830. Contained, because it needs a --fixture call under an exported GIT_DIR, and what it writes is stray commits and config, not data loss. The fix covers only the re-pin fixture. run_landing_fixture (lines 692-719) commits and pushes through the same run_git_in with the same ambient environment and signing setting, so it still stands. | instance | fixture-inherits-ambient-machine-state | class:fixture-inherits-ambient-machine-state |
| 5 | seams | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:622 | medium | medium | confirmed | The code is as described. derive_graded_commands puts packet.py --check and deviations.py --report for the same live slugs in one list. run_graded runs four at once in one tree and unlinks each packet as its own command ends (line 622). For its slug, deviations.py lists then reads the whole build folder (line 421) and prompts/ (line 477), and its main catches only Unmeasured, so a vanished file is a traceback, which derive_no_answer reads as unmeasured. An unlink of a file held open here raised PermissionError, and nothing in run_graded, run_compare, cmd_repin or main catches that. Two live chain runs have such folders now: dTotalRecall (HELD, 1124 .md files) and dWellOiledMachine (VERIFYING, 1586). The window is narrow: listing plus a bare read of those folders took about 0.2 s, and I did not trigger the race itself. The outcome is a false refusal or a crash and never a wrongly moved pin, so it is contained. Running the packet checks as their own batch and unlinking after the pool drains removes both the vanishing file and the open-handle unlink for every reader. | sound | - | new:file-removed-under-a-concurrent-reader |
| 6 | seams | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:791 | medium | medium | confirmed | A grep of tools/ and the build folder finds cmd_repin called only from packet.py's main, and packet.py's write_pins and render_repin called only from cmd_repin. CP12 runs only the three repin-* plants, which go through run_fixture to run_repin_fixture and run_compare and return before cmd_repin. The refusal at line 791, the empty-reason refusal at line 766 and the pins write therefore have no standing arm. The suite header discloses that a real --repin and the pins write are not checked, and spec AC8 to AC10 and AC12 observe them once by hand, but neither guards a later edit. The present code is correct as read, and a moved pin still shows in the tracked diff, so the effect is contained. The proposed arm drives cmd_repin with a stubbed compare over all three verdicts, both reason states and the pins bytes. It needs a pin that differs from HEAD's blob, or cmd_repin returns early at line 774; its assertion that the pin line is written already forces that. | sound | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 7 | verification | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:632 | high | high | confirmed | I imported packet.py and called check_outcomes on equal pairs. Exit 1 with stdout 'open: refused: x' returned ('same', [], []), and so did exit 0 with empty stdout. Exit 1 with empty stdout, exit 2 and a timeout all returned unmeasured. open.py main (lines 710-712) prints 'open: refused: ...' on stdout and returns 1. derive_chain and read_opening_date raise Refusal before anything is checked, for --check and --summary alike. cmd_repin then moves the pin on 'same' with no --reason. The conditions are data faults packet.py --check need not refuse on (a malformed opened: date, or a Gaps part packet.py only lists as unparsed), so the other graded pair does not catch it. The path is narrow, but the check then certifies an output nobody measured, against the docstring's 'two equal failures never match'. The code is new in this diff. On the fix: it cures open.py, but schedule.py, also a graded command, prints 'schedule: <ChainError>' (chain()) and 'schedule: the claim on ... names node user' (claims()) on stdout and exits 1. Neither line matches '^\w+: refused: ', so two equal schedule.py failures would still read as same. | instance | - | new:equal-refusals-read-as-agreement |
| 8 | verification | tools/chain-packet.test.sh@1a9fb1a6:750 | medium | medium | confirmed | A grep over the tree's py, sh and js files finds cmd_repin, write_pins, render_repin and derive_graded_commands used only inside packet.py, with no test caller. CP12 (tools/chain-packet.test.sh@1a9fb1a6:750-760) runs only the three repin-* plants, and run_fixture returns run_compare's verdict without entering cmd_repin. So deleting the `verdict != "same" and reason is None` branch at memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:791 leaves every arm green, and that branch is what now replaces the old guard. One part of the claim is overstated: the suite header does disclose that 'a real --repin over a live run' is unchecked, which covers cmd_repin in general terms, though it does not name the refusal decision. The disclosure does not close the gap, and AC8 to AC10 and the empty-reason check in AC12 are one-off observations. The effect is contained because no shipped output is wrong today. On the fix: it covers the refusal, the pins write, the folding and the empty reason, but with run_compare replaced it asserts nothing about derive_graded_commands, which the claim names as unchecked. | instance | - | class:refusal-branch-with-no-arm |
| 9 | verification | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:816 | medium | medium | confirmed | run_repin_fixture (memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:816-834) runs one stub command with slug None, and its three plants give exit 0 with equal stdout, exit 0 with different stdout, and exit 2 on both sides. In derive_no_answer only the exit 2 clause is therefore reached. The time limit, traceback, empty-stdout and 'no packet written' clauses are not, and neither are the exit-code, stderr and packet differences or a differing pair beside an unmeasured one. No other caller of check_outcomes exists in the tree. Removing any of those clauses leaves CP12 green, and packet bytes are the main evidence for a re-pin of packet.py or bare-ids.py. AC10 exercises the time limit once by hand and is no standing check. This is distinct from id 8, which concerns what acts on the verdict. The effect is contained, since the rules work as written today. On the fix: the table and the sleeping stub cover check_outcomes and the time limit, but run_compare's own two unmeasured returns, a pinned blob missing from the clone and a worktree that will not add, stay unexercised, as does run_graded's collection of the packet file. | instance | - | class:refusal-branch-with-no-arm |
| 10 | verification | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-open.py@2ff8826e:444 | medium | - | refuted | Pre-existing. The facts hold: a grep of tools/ and .github finds no leg, suite or fixture that runs the opening script. But `git grep PLAY-dClosedLoop-1-open 2199c446a0 -- tools .github` is empty too, so the missing runner stands unchanged from the base, and this diff neither introduced it nor made it reachable. The diff repairs the unpack in read_contract. The claimed impact is also overstated. A new traceback in open.py is not silent at a re-pin inside a live chain run: check_outcomes flags `a traceback` as unmeasured and refuses the move without --reason. AC5 covers this change's own behaviour by observation. On the fix: fixture T is a full clone with the registry, contract file and generator present, so both modes can print their first line there, and the arm would red on a restored three-value unpack. | sound | - | - |
| 11 | verification | tools/check-spec-tokens.test.sh@b3623a54:2269 | low | low | confirmed | True, and new in this diff. scan_live_packets now raises on `if not slugs`, with two messages: `does not exist` and `names no chain build`. tools/check-spec-tokens.test.sh plants only the `rm -f chain.toml` case, and a grep of tools/ for `names no chain build` finds only the checker's own line. The docstring promises a refusal for a registry that `is absent, does not parse or names no build`, so the present-but-empty half has no standing arm, only the manual AC6. Shipped behaviour is correct: both cases pass through the one `not slugs` test, so only a later edit that splits the condition would slip by. That makes it a contained coverage gap with no present effect. On the fix: a comment-only file parses to an empty table, so `rows` is None and the named refusal prints with exit 1. FLOOR_ASSERTIONS exists there (297). The proposed RED staging would drop the raise for that case. | sound | - | class:refusal-branch-with-no-arm |
| 12 | intent | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:632 | high | high | confirmed | Reproduced. I imported packet.py and called check_outcomes on two equal outcomes with code 1, stdout `open: refused: x` and no stderr; it returned ('same', [], []). open.py main prints `open: refused: {e}` to stdout and returns 1. derive_no_answer tests only the time limit, a traceback, exit 2, a nonzero exit with EMPTY stdout, and a missing packet, and the missing-packet test applies only to packet.py --check commands. cmd_repin then moves the pin with no --reason and records `verdict same`. This contradicts the function's own docstring (`two equal failures never match`) and AC11's red condition, `two equal runs that measured nothing`. The repin-unmeasured plant stages exit 2 only, so CP12 cannot see it. The path is narrow because it needs open.py to refuse on the tree during a live run. The fix cures open.py but leaves a sibling standing: schedule.py, also a graded command, prints its refusals to stdout as `schedule: ...` and exits 1, for a ChainError in chain() and for a claim naming an unknown node user in claims(). Neither text holds `: refused: `, so two equal schedule refusals would still read `same`. | instance | staged-break-substitutes-a-synthetic-value | new:equal-refusals-read-as-agreement |
| 13 | intent | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:596 | high | high | confirmed | Read at 36c4a2ea80. memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@00507c89:594-597 has no INSTRUMENTS[6] key, so a re-pin of bare-ids.py runs only `packet.py --check <slug>` per live build; the spec table row says the same (`packet.py`, `bare-ids.py`: none more). packet.py uses only `bareids.read_roster` (line 249); its own `read_asks` (line 253) shells out to gen_build_index.py. deviations.py loads bare-ids.py (157-159) and calls `bareids.read_asks` in derive_run_kind (657) and `read_roster_units` (658, 747). render_report prints the kind and the open asks on the `run kind` line, and the kind also gates `product` and `switch_owed`. So a change confined to `read_asks` or `read_roster_units` leaves the packets unchanged and can change the report. check_outcomes then returns `same`, and cmd_repin moves the pin and records that verdict with no --reason. Reachable today: dTotalRecall (HELD) and dWellOiledMachine (VERIFYING) are live, and both hold own-slug asks in BACKLOG.md at their run base. The base required an owner's typed yes here, so the diff introduced the false `same`. None of the by-design items covers it. High rather than blocker: it needs an edit to this one instrument, in those functions, during a live run. Fix: it cures the cited instance, since the report would be graded. It leaves the same omission for other importers. deviations.py imports carries.py (split_clauses, CID, clause_hash), asbuilt.py imports deviations.py, and open.py imports packet.py and through it schedule.py and bare-ids.py, yet the table does not grade those importers' outputs. The own output of bare-ids.py, plain and --opened, is ungraded too. I judged this from source and ran no re-pin. | instance | - | new:graded-set-omits-the-loaders |
