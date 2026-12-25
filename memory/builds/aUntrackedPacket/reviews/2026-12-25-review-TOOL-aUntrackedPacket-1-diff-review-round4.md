**Serves:** diff-review TOOL-aUntrackedPacket-1
**Caused-by:** TOOL-aUntrackedPacket-1

# Diff review, round 4: TOOL-aUntrackedPacket-1, the commit that closes what round 3 left behind

Tier-2 · 2026-12-25 · on `branch/fix-packet-bd1303` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range is one commit, `1b9a16352a`, the third fix pass. Round 3's report is `memory/builds/aUntrackedPacket/reviews/2026-12-24-review-TOOL-aUntrackedPacket-1-diff-review-round3.md`.

Line refs are pinned to blobs at the reviewed sha `1b9a1635`. `packet.py`, `open.py`, `carries.py` and `deviations.py` are dClosedLoop instruments under `memory/builds/dClosedLoop/build/`. A **re-pin** (`packet.py --repin <instrument>`) inside a live chain run runs the graded commands on the new and the pinned version of an instrument. If it reads `same`, the pin moves with no reason given. **CP13** is the arm of `tools/chain-packet.test.sh` that guards this compare. A **driver** is a short inline script in `packet.py`, run with `python -c`, that loads an instrument and prints outputs none of its own modes prints whole.

**Reviewed range:** `1416e63c45c2c99a26b58cb9487022201988b8c0...1b9a16352a3896c808cafd5485a6b2e96b31f8b5`. **ROUND 4.**

## Verdict: CLEAN WITH FIXES

Three items were confirmed. None is a false `same`, and all three fail closed.

- **R4-H1 (HIGH, fix before the push):** CP13's new stub loop runs stale bytecode, so the self-test fails on correct code wherever `PYTHONDONTWRITEBYTECODE` is unset.
- **R4-L1 (LOW, does not stop the push):** the `open.py` driver crashes if an older opening row of the owed backlog is edited, and then every re-pin inside a live run is refused.
- **R4-L2 (LOW, does not stop the push):** the new plain run of `deviations.py` reads the moving ref `origin/main`, so a fetch in the middle of a compare can make equal versions read `different`.

### Are the round 3 items closed?

| Round 3 item | State | Why |
|---|---|---|
| R3-M1, CP13 does not hold what the `open.py` render command prints | closed | CP13 now loads `open.py` itself and requires the command's whole stdout to equal the opening line, every path and text, the owed rows and the contract rows. |
| R3-L1, the registry's list of records is out of date | closed | The `why` text of the `chain-packet self-test` row now names what the graded commands read, the deviation records and the `BACKLOG.md` files among them (`tools/govkit/registry.toml@478d87ef:816`). |
| The uncompared modes round 3 listed | closed | `open.py --families`, `--driver-builds`, `--carriers` and `--carriers --check` each have a row. So does `deviations.py` run without `--report`, under both policies. The owed rows that only `open.py --write` adds are printed by the `open.py` driver. What else `--write` writes and stages stays ungraded, and the docstring says so. |

"Closed" rests on reading the code, and no confirmed finding contradicts it. The commit message says each new arm was seen red by a direct probe, and that the suite itself has not run. R4-H1 is in one of those new arms.

### Can a re-pin still read `same` over an output nobody compared?

**Yes, in modes round 3 did not list, and the gap is older than this commit.** `deviations.py --report <slug> --check` and `--report <slug> --write` are in no graded row. Two skeptics noted the same of `carries.py` run without `--exit`. An edit that changes only one of those outputs would read `same`.

All five lenses raised this, as ids 1, 4, 5, 7 and 8. The skeptics found the facts true and refuted all five as out of scope, because the base commit `1416e63c45` had the same gap and this commit only added rows. The five are therefore not counted, graded or listed as items here. The skeptics called it a real leftover that merits its own follow-up.

### Does either driver hide or alter what its instrument prints?

No confirmed finding shows one that does. The nearest is R4-L1: in one state of the owed backlog the `open.py` driver ends in a traceback instead of its full output. That reads `unmeasured`, never `same`.

### Did this commit open a new way to a false `same` or a needless refusal?

- **A false `same`:** no confirmed finding shows one.
- **A needless refusal:** yes, two narrow ones, R4-L1 and R4-L2. Neither happens on today's tree.

## Review shape

Intensity **full** · raw **8** · confirmed **3** · refuted **5** · merged **0** · unverified **0** (0 uncertain) · precision **0.38**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| correctness | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| seams | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| verification | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| intent | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |

The 3 confirmed findings form **3 items**, one each.

Adjudicated, by item: **0 BLOCKER · 1 HIGH · 0 MEDIUM · 2 LOW** (3 items).
Adjudicated, by raw confirmed finding: **0 BLOCKER · 1 HIGH (id 3) · 0 MEDIUM · 2 LOW (ids 2, 6)** (3 findings).

Every finding keeps its binding grade.

### Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Verdict hygiene: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 3 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 3 spec documents supplied as `specs`.
- Checklist: 33 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one of 5 lenses: security 7, correctness 7, seams 7, verification 6, intent 6.
- By design: the caller's byDesign.
- Shown to synthesis: 5 refuted findings and 5 same-address pairs. Each pair sets id 6 beside one of ids 1, 4, 5, 7 and 8. None is a twin: id 6 is about a ref that moves under a row that does run, and the others are about modes that no row runs.
- Dispositions: unclassed is `refuse`. 33 class slugs were handed, and 259 leg names were read from `tools/gate-legs.json`.

No lens or batch died, and no verdict was demoted or discarded. The brief forbade a real `--repin`, any self-test suite and the full bar, so this review reports no result from them.

## HIGH

### R4-H1. CP13's stub loop runs stale bytecode and fails on correct code (id 3) — fix before the push

- **Where:** `tools/chain-packet.test.sh@27765f30:927`, the loop at lines 925-931 that tests the driver of the plain `deviations.py` run.
- **What is wrong:** the loop writes one file, `stub.py`, three times, for the exit codes 0, 1 and 2, and runs the driver over it each time in a child python.
  - The three texts have the same length, because only one digit changes.
  - The first child saves compiled bytecode in `__pycache__`. Python checks that cache by the source's size and its modification time in whole seconds.
  - Writes inside the same second therefore look unchanged, and a later child runs an earlier stub.
  - The loop passes no environment to the child, so nothing turns the cache off. The `sys.dont_write_bytecode` that `packet.py` sets does not reach a child process.
- **Evidence:** the finder and the skeptic each ran the same driver and stub with the variable removed. All five tries were wrong each time. Four returned exits 0, 0, 0 and one returned 0, 1, 1, where 0, 1, 2 is right.
- **Consequence:** the `chain-packet self-test` leg fails on correct code wherever `PYTHONDONTWRITEBYTECODE` is unset, and its message blames the driver for losing the exit code. Neither the suite nor remote CI's files set the variable. An agent shell that exports it as 1 hides the defect, so the arm can look green there and fail elsewhere. It certifies nothing false, which is why it is HIGH and not a blocker.
- **Fix (judged SOUND by the skeptic):** pass `env=dict(packet.SCRATCH_ENV, PYTHONDONTWRITEBYTECODE="1")` to that `subprocess.run`, which is what `run_graded` gives the real driver. One file per code, `stub{code}.py`, works too. The skeptic saw both forms return 0, 1, 2. See the arm red first under `env -u PYTHONDONTWRITEBYTECODE`, then green under the same command.
- **Left-shift gate:** none fits today. The class `staged-break-runs-stale-bytecode` is this defect, and its entry says it has no machine gate. That entry covers harnesses that stage breaks by hand, so add this incident to it: a tracked suite that rewrites one module between child runs. Until a gate exists, probe a new CP13 arm with the variable unset.

## LOW

### R4-L1. An edited opening row in the owed backlog makes every live re-pin refuse (id 2) — does not stop the push

- **Where:** `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@49aeb96f:147`, in `OPENING_DRIVER`.
- **What is wrong:** the driver now calls `add_owed_rows` of `open.py` over the committed `memory/builds/dClosedLoop/BACKLOG.md`. That function raises `Refusal` when an opening row before the last one of its kind no longer stands byte for byte. The driver does not catch it, so the whole `open.py derive_opening` command ends in a traceback with exit 1. Its row admits exit 0 alone, so it reads `unmeasured` on both versions.
- **Consequence:** one in-place edit of an older ask or SEV row would do it, for example a changed severity word. The command is in the row of every instrument, so every later re-pin inside a live run would refuse until someone passed `--reason`, even with equal versions. Before this commit the same state still printed the renders. It fails closed, and today every opening row stands.
- **Fix (judged SOUND by the skeptic):** either of two forms.
  - Feed the function a text later edits cannot change: `module.render_owed_backlog(chain, date)` with the last row of each kind cut.
  - Or catch `module.Refusal` around that one call and print its message, so equal versions still compare equal and a changed refusal reads different.

  CP13 builds the same expected text, so change it the same way.
- **Left-shift gate:** an arm in the `chain-packet self-test` leg that edits an older opening row in the fixture's owed backlog and requires the render command, compared with itself, to read `same`. See it red on the current driver first.

### R4-L2. A fetch during the compare can make equal versions read `different` (id 6) — does not stop the push

- **Where:** `memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@49aeb96f:645`, the new `print_population` row.
- **What is wrong:** the plain run of `deviations.py` reads `memory/DECISIONS.md` at `origin/main`. It is the only graded command that reads a ref which can move. The compare runs in a linked worktree, which shares that ref with every other session. The new version runs to its end before the pinned one starts, and the plain run alone takes about 850 s (MEASURED 2026-12-25, node a).
- **Consequence:** if another session fetches or lands between the two runs, and the new tip changes a decision row that a deviation record cites as its approval, the refused count, the refused lines or the exit can differ. The re-pin then reads `different`, moves nothing and blames the instrument. A second run clears it. It is very narrow: the skeptic checked the last 60 first-parent tips of `origin/main`, and the refused set never changed.
- **Fix (judged SOUND by the skeptic):** resolve `origin/main` to a sha once per compare and pass it to `POPULATION_DRIVER` as an extra argument. The driver then wraps `module.read_decision_rows`, so that a ref of `origin/main` reads that sha. The printed label stays `origin/main`. CP13's expected argument list must follow. The finder's alternative is to resolve the ref before and after the two phases and report a move as `unmeasured: origin/main moved`.
- **Left-shift gate:** a new class, `compare-sides-read-a-moving-ref`: a compare that runs its two sides one after the other must fix every ref either side reads. The arm that would hold it here is in the `chain-packet self-test` leg: move the fixture's `origin/main` between the two sides, over a stub or a short population, and require `same`.

## Order of repair

1. **R4-H1 before the push.** It changes `tools/chain-packet.test.sh` alone.
2. **R4-L1 and R4-L2 can wait.** Both change `packet.py`, so the blob that `tools/chain-packet.py` holds for it must move in the same commit, and its pin goes stale again. The commit message leaves the current re-pin of `packet.py` to the landing. Taking both fixes before that landing saves a second re-pin.

review-shape kind=diff-review round=4 intensity=full at=synth raw=8 confirmed=3 refuted=5 merged=0 unverified=0 blocker=0 high=1 medium=0 low=2 agents=10 out-tokens=71938 trigger=- shape=- efforts=- role-sha=-
review-round round=4 limit=- prior=- count=1 state=-

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@49aeb96f:644 | medium | - | refuted | PRE-EXISTING, so out of scope under the harness's scope rule; the facts themselves are true. Observed: in deviations.py, check_bytes, scan_written_report, derive_report_path and write_report are called only from cmd_report under mode write or check (lines 961-967) and from the fixture (1365-1380), and no other instrument calls them. The graded rows run only `--report <slug>` and the plain run, so an edit to check_bytes alone would read same. But at the base 1416e63c45, packet.py@56e2e6c6:622 graded deviations.py by `--report <slug>` alone, so both modes were ungraded there in the same way. deviations.py is not in the diff, and this commit only adds a row, so it neither opened nor widened the gap. The docstring makes no new false claim: 'a change the graded commands neither print nor write' stood at the base, and the new text adds examples after 'among them', which is not a closed list. The modes that the round 3 report lists are all graded now, except the declared `open.py --write`. This is still a real leftover against the fix brief's broad goal ('no re-pin reads same over a mode of deviations.py that no command ran'), so it merits a follow-up or a docstring mention. | sound | amendment-leaves-its-other-half-standing | - |
| 2 | security | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@49aeb96f:147 | low | low | confirmed | This diff introduced it. OPENING_DRIVER now calls module.add_owed_rows over the committed owed backlog, and the base driver called neither that function nor read that file. In open.py, add_owed_rows raises Refusal when an opening row is lacked before the last held one, and the driver catches nothing, so the command exits 1 with a traceback. Its row admits exit 0 alone, so the outcome is unmeasured on both versions. I re-ran the probe in memory: changing MED to LOW in the first SEV row raised `Refusal ... SEV rows in order (8 of 9 held)`; with the driver's cut of the last row it is 7 of 9, as the finder reports. In the same state open.py check_opening only adds an 'owed asks: ... lacks the opening's row' finding and exits 1, which its row admits. The derive_opening row is in the list of every instrument, through the loaders table, so any re-pin inside a live run would need --reason until the row is restored. It fails closed, needs an in-place edit of an opening row, and does not happen on today's tree, so the effect is small. Fix: feeding the function the rendered backlog with its last rows cut always satisfies its precondition and still shows how it adds; printing the caught refusal also keeps equal versions equal and a changed refusal different. | sound | - | gate:chain-packet self-test |
| 3 | correctness | tools/chain-packet.test.sh@27765f30:927 | high | high | confirmed | Reproduced. I ran packet.py's own DRIVER_HEAD + POPULATION_DRIVER over the arm's own STUB text, rewriting one stub.py for codes 0, 1 and 2 as the arm's loop does, with PYTHONDONTWRITEBYTECODE removed from the environment. In 5 tries the (wanted, got) list was four times [(0,0),(1,0),(2,0)] and once [(0,0),(1,1),(2,1)], so every try was wrong. The three texts have equal length and are written within the same second, so a later child reuses the stale pyc. The loop's subprocess.run passes no env. A grep for BYTECODE finds nothing in tools/chain-packet.test.sh or .github, and run-gates.sh sets the variable only for its govkit child, stating 'No leg inherits it'. The sys.dont_write_bytecode that packet.py sets does not reach a child process. This agent shell exports the variable as 1, which hides the defect here. The STUB loop is absent at the base, so this diff introduced it. Consequence: CP13 reds on correct code wherever the variable is unset, and its message blames the driver's exit. It fails closed and certifies nothing false, so it is high and not blocker. Fix: the same probe with PYTHONDONTWRITEBYTECODE=1 in the child's env gave 0, 1, 2, and so did one file per code. packet.SCRATCH_ENV is already restored to its clean value before the loop. The stub loop is the only place the arm rewrites a module outside run_graded, which sets the variable itself. | sound | - | class:staged-break-runs-stale-bytecode |
| 4 | correctness | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@49aeb96f:644 | medium | - | refuted | Pre-existing, so out of scope by the harness's scope rule; the facts themselves are true. Observed at HEAD: check_bytes, scan_written_report and derive_report_path are called in cmd_report only under mode 'write' or 'check', outside its fixture code. The deviations.py rows are plain --report <slug> and print_population, and neither reaches them. carries.py is graded only by --report and --build <slug> --exit. At base 1416e63c45 the table held only --report for deviations.py and the same two carries.py rows, so --report --check, --report --write and carries.py without --exit were equally ungraded there. This diff only added commands, and the finding itself says the omission predates the commit. The docstring makes no new false claim: it still lists 'a change the graded commands neither print nor write' as unchecked, and the named modes follow 'among them', which is not an exhaustive list. It is a real leftover against the fix brief's goal that no re-pin reads same over a mode of open.py or deviations.py that no command ran, so it merits a follow-up outside this fold review. On the fix: its second option grades --check but leaves the file name that --write derives ungraded, and carries.py is offered only a row or a docstring mention. | instance | - | - |
| 5 | seams | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@49aeb96f:644 | medium | medium | refuted | PRE-EXISTING, so out of scope for this fold review; the facts themselves hold. Observed: cmd_report gets mode None from the graded `--report <slug>` row, so its write and check branches never run there. check_bytes, scan_written_report, derive_report_path and write_report are otherwise reached only by run_report_fixture, whose --fixture mode is ungraded by design. But the table at base 1416e63c45 already graded deviations.py by bare `--report <slug>` alone, and deviations.py is not in this diff. The commit only added the print_population row, so it neither opened the gap nor made it newly reachable, and the finding says the gap is older. The new text makes no false claim of completeness that would bring it into scope. The docstring still excludes any change the graded commands neither print nor write, and it introduces the fixture modes and `open.py --write` with 'among them', which is not an exhaustive list. Deviation 7's After line lists exactly the modes added. Its title is loose, but it follows the round 3 list. This is a real leftover for a follow-up, not a defect of this diff. Fix judged separately: its two alternatives each leave part of the class ungraded. Calling check_bytes and scan_written_report skips derive_report_path and write_report, and calling only the write path skips scan_written_report and the differing-file branch. | instance | - | - |
| 6 | seams | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@49aeb96f:645 | low | low | confirmed | The code is as described and this diff introduces it. print_population defaults to ref='origin/main', and read_decision_rows runs `git show origin/main:memory/DECISIONS.md`. The new POPULATION_DRIVER calls main(), which passes no ref. A grep of the chain instruments shows no other graded command that reads origin/main: --report reads rows at P, and schedule.py and open.py read HEAD. run_compare adds a linked worktree, which shares the remote-tracking refs, and runs the HEAD side fully before the pinned side, so a fetch between them can change the ref the two sides read. check_records feeds the refused count, the refused lines and the `--policy refuse` exit, so a changed cited row would read `different` for an unchanged instrument. It fails closed and a re-run clears it. It is very narrow: I evaluated check_records over the tree's 3558 records at the last 60 first-parent tips of origin/main, and the refused set changed 0 times (25 refused throughout). Hence low. Fix: resolving the ref once and having the driver wrap the module-global read_decision_rows gives both sides the same rows, and the printed ref label stays `origin/main`. This is the only moving-ref read among the graded commands, so the class is covered. CP13's expected argv must follow if the sha becomes an extra argument. | sound | - | new:compare-sides-read-a-moving-ref |
| 7 | verification | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@49aeb96f:643 | medium | - | refuted | PRE-EXISTING, so out of scope by the harness's scope rule; the facts themselves are true. Observed at 1b9a1635: the deviations_py rows are only plain `--report <slug>` and `print_population`; cmd_report reaches derive_report_path, write_report, scan_written_report and check_bytes only when mode is write or check, and their only other caller is run_report_fixture. But at the base 1416e63c the deviations_py row was already only `--report <slug>`, and deviations.py is the same blob (47182f20) on both sides. So the two modes were ungraded before this diff, and it neither opened the gap nor made it more reachable; it only added a row. The new docstring text does not deny it: it says ungraded changes include, `among them`, the listed modes, so the list is not exhaustive. Fix brief 3's items name only the run without --report for deviations.py, and that was delivered. The finding itself says the omission is older than this commit. It is a real leftover that merits its own follow-up, as the round 3 leftovers did. On the fix: the --check row, the fixed-date driver and a CP13 list of mode flags with a literal exemption list together cover the class. | sound | - | - |
| 8 | intent | memory/builds/dClosedLoop/build/2026-10-20-build-PLAY-dClosedLoop-1-packet.py@49aeb96f:646 | medium | - | refuted | PRE-EXISTING, so out of scope, and the same gap as id 7; the facts are true. Observed: `--report <slug> --write` and `--check` are in no graded row at HEAD, and they were in none at the base 1416e63c, where the only deviations_py row was plain `--report <slug>`; deviations.py is unchanged by the diff (blob 47182f20 on both sides). The intent angle does not make it a defect of this diff: the Goal sentence of fix brief 3 is broad, but its item 2 defines the deviations.py work as the run without --report under both policies, and that row is present. The docstring's new list opens with `among them`, so it does not claim that only the named modes are left. The finding itself says the gap is older than this commit and that no wrong pin exists today. It merits a follow-up. On the fix: the driver covers these two modes only. Other non-fixture forms stay in no row, such as `carries.py` run without --build or --exit, and nothing would catch the next missing mode. | instance | - | - |
