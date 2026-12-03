**Serves:** diff-review TOOL-aWarnedSuite-1 TOOL-aWarnedSuite-2 TOOL-aWarnedSuite-3
**Caused-by:** TOOL-aWarnedSuite-1

# Closing diff review, round 1: aWarnedSuite units 1 to 3, a slow suite runs only on the owner's typed opt-in

2026-11-17 · Tier-2 · on `branch/angry-chaum-18373f` · adversarial fan: 5 finder lenses (gov-diff-reviewer), then 4 skeptic batches (gov-skeptic), then this synthesis (gov-synthesizer). The subjects reviewed: the grant mint and grant-write refusal in `tools/hooks/scratch-guard.js`, the canonical block `tools/lib/suite-grant.sh` and its Python twin `tools/lib/suite_grant.py`, the inline copies in the 56 slow scripts and the four runners, `tools/check-slow-suites.py`, `help/slow-suites.md`, and the instruction carriers of unit 3.

**Reviewed range:** `8eda4a5a0028fdf15c540293fdf462a110532667...5b39b510a192a55ca8132670604a7ef4b32ea5e7`. **ROUND 1.**

## Verdict: BLOCKED

One blocker stands: the scratch-guard self-test no longer parses, so the held `scratch-guard self-test` leg is red on every owner run and in remote CI. No agent run can see the breakage, because the suite refuses under an agent before bash reaches the broken line. Two HIGH defects also stand. A grant keyed on the bare file name `selftest.py` admits six slow suites at once. The runners find carriers with a `git grep` that cannot see an untracked suite, so a new suite runs under an agent with no opt-in. Both defeat the owner's ruling this build exists to enforce.

## Review shape

Intensity **full** · raw **12** · confirmed **12** · refuted **0** · merged **0** · unverified **0** (0 uncertain) · precision **1.00**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

The 12 confirmed findings form **10 items**. The one merge is mine, made at write time: ids 2, 7 and 11 are three lenses' reports of one defect, the bare-name grant key, and all three carry the binding grade HIGH.

Adjudicated, by item: **1 BLOCKER · 2 HIGH · 3 MEDIUM · 4 LOW** (10 items).
Adjudicated, by raw confirmed finding: **1 BLOCKER · 4 HIGH · 3 MEDIUM · 4 LOW** (12 findings).
Every id keeps its bracketed binding grade. I re-grade none.

## Run integrity

- Lenses **5/5** returned, **0 DIED**.
- Skeptic batches **4/4** returned, **0 DIED**.
- **0** contradictory verdicts demoted to unverified.
- **0** orphaned duplicate refutations demoted to unverified.
- **0** duplicate refutations counted as merged confirmations.
- **0** spurious verdicts discarded, **0** duplicates.
- Fixes on confirmed findings: **10** judged sound, **1** judged UNSOUND (id 2), **1** judged INSTANCE-ONLY (id 6), **0** none proposed, **0** NOT JUDGED.
- Severity on confirmed findings: **0** UNGRADED by the skeptic, **0** RE-GRADED by the skeptic.
- Unverified findings: **0** answered UNCERTAIN, **0** with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: no spec was supplied. `context` was the caller's statement, beside the range's commit messages.
- Checklist: 135 items acquired by the harness from `--for-diff 8eda4a5a0028fdf15c540293fdf462a110532667..HEAD`, 27 to each of the 5 lenses.
- By design: 3 invariants from the checklist's by-design block. The security model is in scope as stated: the block stops forgetting, not evasion.
- Refuted findings shown: 0. Same-address pairs shown: 0. No twin flags.

The run is complete: every lens and every skeptic batch returned.

## Items

### B1 · BLOCKER · id 10 · the scratch-guard self-test does not parse

`tools/hooks/scratch-guard.test.sh@80d60ca9:1749`

**What is wrong.** When unit 2 inlined the block (6076f42ea), the injector also pasted the whole 45-line `check_suite_grant` body into the sed range pattern of the SGG round-trip fixture. That pattern used to read `sed -n '/^# >>> check_suite_grant/,/^# <<< check_suite_grant/p'`. The apostrophe in `gov's`, inside the pasted header, now closes the single-quoted sed script. `bash -n tools/hooks/scratch-guard.test.sh` at HEAD exits 2 with ``line 1749: syntax error near unexpected token `('``. The same probe is clean at ef3565f14 and 2257751bb.

**Consequence.** With CLAUDECODE unset, on the owner's runs and in remote CI, bash runs the 361 earlier arms and then exits 2 at line 1749. It never reaches FLOOR_ASSERTIONS or the PASS trailer, so the held `scratch-guard self-test` leg is red. The 13 SGG arms never run. They are the only end-to-end check of `writeSuiteGrant`, `checkGrantWrite` and the hook-to-block round trip (AC1, AC2, AC5, AC9). Under an agent the inline block at line 66 exits 77 first, so every agent run reports `skipped` and no agent can see the break. The unit-2 ledger's AC15 ran `bash -n` on three suites, and this was not one of them. `tools/check-slow-suites.py@5293f23a:172` checks only for the marker and the column-0 call, so it reports the file as clean.

**Fix** (judged SOUND by the skeptic). Restore line 1749 to `sed -n '/^# >>> check_suite_grant/,/^# <<< check_suite_grant/p' "$SGG_CANON"` and delete the pasted body through line 1795. Make the injector replace only text between markers that start at column 0. Then run `bash -n tools/hooks/scratch-guard.test.sh` (expect exit 0) and, on the owner's opt-in, the scratch-guard self-test, to see its 374 floor reached.

**Left-shift gate.** Add an arm to `slow suites carry the opt-in block` (`tools/check-slow-suites.py`), or a leg of its own, that runs `bash -n` over every tracked `*.sh` carrier, or every tracked `*.sh`. Observe it red on this blob before it lands. Add an injector arm that reds a marker found anywhere but column 0.

### H1 · HIGH · ids 2, 7, 11 · one grant for `selftest.py` admits six slow suites

`tools/lib/suite-grant.sh@317a3a5d:68` · `tools/lib/suite_grant.py@469f0860:75` · `tools/govkit/selftest.py@d470d03c:20051`

**What is wrong.** A grant is keyed on the suite's bare file name. The shell block passes `${0##*/}`, the Python twin passes `os.path.basename(sys.argv[0])`, and every runner passes `${_oi_c##*/}`. The match is a bare-name match: `*" ${1} "*` in the shell, `" %s " % name in " %s " % names` in Python. Six slow carriers share the name `selftest.py`: `tools/{branch-reconcile,drift-audit,govkit,lexicon,memory-recall,runlog}/selftest.py`. Probe: `git grep -l '^# >>> suite_grant_py' | awk -F/ '{print $NF}' | sort | uniq -c` prints `6 selftest.py`. Id 11 says seven, and the skeptics' count of six is the one recorded here. The shell carriers have no collision. `SUITE_PHRASE` in `tools/hooks/scratch-guard.js@0a1d4cdf:1856` refuses a `/`, and `help/slow-suites.md:24` states the bare name as the rule.

**Consequence.** Drift-audit's refusal (2300 s) tells the owner to type `slow suites: selftest.py`. For 12 h that line also admits govkit's selftest (11750 s), memory-recall's (2730 s) and the other three, run directly or through run-selftests, run-gates and run-held-wsl. An agent can then start five slow suites the owner never named. That is the forgetting this build exists to stop. The refusal also tells the owner to type a phrase wider than the suite it names.

**Fix.** Id 2's own proposal was judged UNSOUND by its skeptic. The fix written here is that skeptic's correction, and it agrees with the fixes judged SOUND on ids 7 and 11. Key each grant on the repo-relative path, for example `tools/govkit/selftest.py`, in the shell canonical, the Python twin, every runner's subshell call and the refusal line. Widen `SUITE_PHRASE` so a name may hold `/` and a path segment may start with `.`, while still refusing `..` segments. Update `help/slow-suites.md`. The build must probe it with two `selftest.py` carriers in different directories: a grant for `tools/drift-audit/selftest.py`, typed from its printed phrase, must leave govkit's selftest exiting 77.

**Left-shift gate.** Add a reverse arm to `slow suites carry the opt-in block` (`tools/check-slow-suites.py`) that reds two slow scripts deriving the same grant name. Observe it red on today's six `selftest.py` carriers.

### H2 · HIGH · id 1 · an untracked slow suite is never asked for the opt-in

`tools/run-gates/run-gates.sh@39c02856:3326` · `tools/run-gates/run-selftests.sh@903be53e:1239` · `tools/run-gates/run-held-wsl.sh@b2f90359:394`

**What is wrong.** All three runners find the suites that need the owner's opt-in with `git grep -l -E '^# >>> (check_suite_grant|suite_grant_py) ' -- <scripts>`, and send its stderr to `/dev/null`. Plain `git grep` searches only tracked files. Probe in a scratch repo: with one tracked and one untracked carrier, the grep printed only the tracked file and exited 0.

**Consequence.** During any build that adds a slow suite, the agent writes a new `*.test.sh` with the block, adds its leg or budget row, and runs `GATE_SELFTESTS=1 run-gates.sh` or run-selftests.sh before committing. The new suite is never listed, so it never reaches `OPTIN_REFUSED`. The runner then runs `unset CLAUDECODE` (tools/run-gates/run-gates.sh@39c02856:3395, tools/run-gates/run-selftests.sh@903be53e:1262), and the suite's own `check_suite_grant` returns at its first line. The slow suite runs under an agent with no opt-in. A `git grep` that fails for any other reason, such as a pathspec it rejects, fails open the same way and says nothing. The base had no such code.

**Fix** (judged SOUND by the skeptic). Find carriers in the files on disk, not in the index: `grep -l -E '^# >>> (check_suite_grant|suite_grant_py) ' -- "${scripts[@]}"`, or at least `git grep --untracked`. Fail closed: treat any grep status other than 0 or 1 as a refusal, and keep its stderr.

**Left-shift gate.** Add an arm to `run-selftests self-test`, and the matching arms to run-gates.test.sh and run-held-wsl's suite, that stages an untracked carrier with no grant under CLAUDECODE and expects exit 77, not a run.

### M1 · MEDIUM · id 3 · run-gates asks the opt-in of a leg it would not run

`tools/run-gates/run-gates.sh@39c02856:3369`

**What is wrong.** The opt-in pass asks every held carrier, before the guard loop decides anything. Inside the loop, the `optin` test comes ahead of the docs-mode `docskip` test and the guard `changed ... || skip` test. Under `GATE_SELFTESTS=1` with CLAUDECODE set and no grant, a held leg whose guard paths did not move is recorded as `optin` instead of `skip`. A leg the reuse cache would have answered is recorded the same way. One such leg is `scratch-guard self-test`, whose guard is `{prefix}/hooks/` and `{prefix}/lib/` (tools/gate-legs.json@2408042d:371-374).

**Consequence.** Line 4321 adds each such leg to `optins`, and line 5816 then turns an otherwise GREEN verdict into `gates REFUSED` with exit 77. The bar tells the owner to grant a suite it would never have started. The comment at 3392 ("asked the owner's opt-in of every carrier it would launch") does not hold. The effect is a false refusal, not a false green.

**Fix** (judged SOUND by the skeptic). Move the `optin` test after the docs-mode and guard decisions, and apply it only to a leg that would actually dispatch: not `skip`, `docskip`, `ondemand` or reused. Alternatively, run the opt-in pass only over the legs that survive the guard loop.

**Left-shift gate.** Add a run-gates.test.sh arm: a held carrier whose guard did not move, under CLAUDECODE with no grant, must report `GATE skip` and exit 0.

### M2 · MEDIUM · id 4 · the pooled sweep prints GREEN for a run that skipped suites

`tools/run-gates/run-selftests.sh@903be53e:1964`

**What is wrong.** In `--pooled`/`--sweep` mode, when st is 0, the runner prints `sweep GREEN — ... $OPTIN_NOTE` and only then runs `[ "$OPTIN_K" = 0 ] || st=77`. For the same state the serial tail (2298-2299) prints `self-tests SKIPPED`, and `--attribute` (2261) sets `a_verdict=skipped`. Three summary copies of one rule disagree.

**Consequence.** The pooled verdict token says GREEN while the exit is 77. The runner's own help says to read the verdict line rather than the counts, and `help/slow-suites.md:85` promises a refused suite is "never green". The exit status is right and `OPTIN_NOTE` gives the skipped count, so the effect is contained to the token.

**Fix** (judged SOUND by the skeptic). When `OPTIN_K > 0` and st is 0, print `sweep SKIPPED — ... · <k> skipped for want of the owner's opt-in`, mirroring the serial branch, instead of `sweep GREEN`.

**Left-shift gate.** Assert the `sweep SKIPPED` token in `run-selftests self-test` for a pooled run with a refused row.

### M3 · MEDIUM · id 8 · upgrade_walk.py refuses its fast `--list` and `--case` modes

`tools/govkit/upgrade_walk.py@30ed17cd:1337`

**What is wrong.** `upgrade_walk.py` calls `check_suite_grant` unconditionally under `__main__` (1336-1337), before `main()` parses its arguments. Its documented modes `--list` and `--case <case>` (usage lines at :5-6) are refused under an agent along with the slow full walk. Every other dual-mode carrier calls the block only inside its selftest branch, for example `tools/memory-tree/corpus_ids.py@f48e901c:1858`, `tools/memory-tree/routed_commits.py@3601151a:1275`, `tools/run-gates/measure_legs.py@7f0ea434:2093` and `tools/policy/check_policy.py@15b3c832:5179`.

**Consequence.** Under CLAUDECODE, `python tools/govkit/upgrade_walk.py --list` exits 77. `--list` builds a release tree but runs neither the full walk nor the leg. The agent is told to ask the owner for a slow-suite grant for a command that runs no suite. `check-slow-suites.py` states it does not check placement, so no gate catches this.

**Fix** (judged SOUND by the skeptic). Call the block only on the path that runs the walk, the no-argument leg invocation, as `corpus_ids.py` does inside `if mode == "--selftest"`. Leave `--list` unguarded, and guard `--case` only if a single case is slow. Probe: `CLAUDECODE=1 python tools/govkit/upgrade_walk.py --list` prints its listing and does not exit 77.

**Left-shift gate.** Add an arm to `upgrade-walk` or `govkit selftest` that runs `--list` under CLAUDECODE with no grant and expects exit 0.

### L1 · LOW · id 5 · a runner launched by a relative path from a subdirectory ignores a live grant

`tools/lib/suite-grant.sh@317a3a5d:40`

**What is wrong.** The block finds its repository with `_csg_d=${0%/*}` and `cd -- "$_csg_d"` against the current directory (tools/lib/suite-grant.sh@317a3a5d:38-41). Each runner runs `cd "$ROOT"` first (tools/run-gates/run-gates.sh@39c02856:108, tools/run-gates/run-selftests.sh@903be53e:40, tools/run-gates/run-held-wsl.sh@b2f90359:320). So from `tools/`, `bash run-gates/run-selftests.sh --serial` fails that cd, `_csg_c` stays empty, and the grant file is never read.

**Consequence.** Under an agent, the owner's grant is ignored and every carrier row reads `skipped — owner opt-in absent`, which asks the owner to type a phrase they already typed. It fails closed, and an agent launching from the repo root is unaffected.

**Fix** (judged SOUND by the skeptic). When `cd -- "$_csg_d"` fails, fall back to walking up from `$PWD`, which in a runner is the toplevel of the same repository. Alternatively, have each runner capture an absolute `$0` before its `cd "$ROOT"`. Mirror the change in the Python twin's `os.path.abspath(os.path.dirname(sys.argv[0]))` if the same rule should hold.

**Left-shift gate.** `shell hygiene (a location probe asked from a moved directory)` names this class, and should be extended to read the inline block. Add a runner arm that launches by a relative path from `tools/` with a live grant and expects a run.

### L2 · LOW · id 6 · run-gates spells "refused by its own block" two ways

`tools/run-gates/run-gates.sh@39c02856:5465`

**What is wrong.** `report_one` (4317) treats a leg that exited 77 like `optin`: a skip, not a red. The reuse-cache disagreement pass (5465) and the held-record pass (5706) list only the word `optin`. A leg whose rc file reads 77 therefore has its cached `ok` deleted as a cache disagreement and is quarantined (5470-5474), and its held green record is removed (5715). The finding's claim about the cache writer is overstated: at 5737-5738, `[ "$_crc" = 0 ] || continue` already writes nothing for 77.

**Consequence.** A leg that refused itself destroys the proven-green records an earlier run earned and forces re-execution. The path is narrow today, because the hold pass unsets CLAUDECODE (3395) before any leg runs. It is reachable by a leg that exits 77 and by the run-gates.test.sh x77 fixture.

**Fix** (judged INSTANCE-ONLY by the skeptic; the class-level fix is written here). Normalise rc 77 to the word `optin` where the worker writes the leg's rc, before the `.leg` status at 4201 (`case "$rc" in 0) st=ok ;; *) st=fail ;; esac`) and the `.rc` file are written. Every reader then sees one spelling, and the ledger stops recording a self-refused leg as `fail`. The finder's proposal, adding `77` beside `optin` in the case lists at 5465, 5706 and 5737, cures the cited instance alone.

**Left-shift gate.** Add a run-gates.test.sh arm in which an x77 leg leaves an earlier run's cached `ok` and held record in place.

### L3 · LOW · id 9 · the help page's example names a suite that does not exist

`help/slow-suites.md@1b5218ba:20`

**What is wrong.** The example phrase is `slow suites: scratch-guard.test.sh, govkit.test.sh`. `git ls-files | grep -c govkit.test.sh` prints 0. govkit's slow suite is `selftest.py`.

**Consequence.** An owner who copies the example grants nothing for govkit and gets a refusal. The page also hides the real, ambiguous name (H1).

**Fix** (judged SOUND by the skeptic). Use real carrier names in the example, and move it to the unique-name spelling once H1's fix lands.

**Left-shift gate.** Extend `help page commands` so every suite name in a `slow suites:` example resolves to a tracked carrier.

### L4 · LOW · id 12 · the help page puts the block's canonical in the wrong kit

`help/slow-suites.md@1b5218ba:8`

**What is wrong.** Line 8 says both parts live in the hooks kit. `check_suite_grant` lives in `tools/lib/suite-grant.sh`, gov's lib dir, whose own header says `<prefix>/lib/` travels to nobody. Each suite carries an inline copy. The page's next bullet itself places the block there.

**Consequence.** A reader or an adopter who looks for the block in the hooks kit's install will not find it. They may conclude a suite's copy is unowned, or that installing the hooks kit gives them the canonical. Behaviour is unaffected.

**Fix** (judged SOUND by the skeptic). Reword line 8: the prompt branch ships in the hooks kit, and the block's canonical is `suite-grant.sh` in gov's lib dir, carried inline by each slow suite.

**Left-shift gate.** Add an entry to the project's bug-class checklist: a help page that names where a mechanism lives cites the path its canonical header gives.

review-shape kind=diff-review round=1 intensity=full at=synth raw=12 confirmed=12 refuted=0 merged=0 unverified=0 blocker=1 high=4 medium=3 low=4 agents=10 out-tokens=100126
review-round round=1 limit=- prior=- count=5 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/run-gates/run-gates.sh@4d214623:3326 | high | high | confirmed | All three runners find carriers with `git grep -l -E '^# >>> (check_suite_grant\|suite_grant_py) ' -- <scripts>` and send its stderr to /dev/null: tools/run-gates/run-gates.sh@39c02856:3326-3327, tools/run-gates/run-selftests.sh@903be53e:1239 and tools/run-gates/run-held-wsl.sh@b2f90359:394. Plain git grep only searches tracked files. So a new untracked suite that already carries the block, and whose leg or budget row is already declared, never reaches OPTIN_REFUSED. Under GATE_SELFTESTS the runner then runs `unset CLAUDECODE` (run-gates.sh, right after the hold pass). The suite's own check_suite_grant therefore returns at once, and the slow suite runs with no owner opt-in. A git grep that errors fails open the same way and says nothing. The base had no such code (`optin` occurs 0 times in run-gates.sh at 8eda4a5), so this diff introduced it. Graded high because it is a narrow path: the suite must be uncommitted at the moment the runner is called. | sound | - | new:git-grep-searches-only-the-index |
| 2 | correctness | tools/lib/suite-grant.sh@317a3a5d:68 | high | high | confirmed | A grant is keyed on the bare file name: `${1}` comes from `${0##*/}` in the shell block, from `os.path.basename(sys.argv[0])` in the Python twin (e.g. tools/govkit/selftest.py@1667e91f:20051, tools/runlog/selftest.py@723fc3b3:8873, tools/drift-audit/selftest.py@f4b54838:4630), and from `${_oi_c##*/}` in the runners. The match at tools/lib/suite-grant.sh@317a3a5d:68 is `*" ${1} "*`. A git grep at HEAD lists six carriers named selftest.py: branch-reconcile, drift-audit, govkit, lexicon, memory-recall and runlog. So once the owner types `slow suites: selftest.py` for one of them, all six run for that session. help/slow-suites.md documents the name as the bare file name. This is real and reachable whenever any one of those suites is granted. | unsound | - | class:name-search-resolves-a-namesake |
| 3 | correctness | tools/run-gates/run-gates.sh@4d214623:3369 | medium | medium | confirmed | In run-gates.sh the opt-in pass covers every held carrier before the guard loop runs. Inside the loop, the `optin` test (about line 3369) comes before the docs-mode `docskip` test and the guard `changed ... \|\| skip` test. So under GATE_SELFTESTS=1 with CLAUDECODE set and no grant, a held leg whose guard did not move is recorded as `optin` instead of `skip`. One such leg is `scratch-guard self-test`, whose guard in tools/gate-legs.json@2408042d:371-374 is {prefix}/hooks/ and {prefix}/lib/. Line 4321 adds each such leg to `optins`, and line 5816 then turns a GREEN verdict into REFUSED with exit 77. The bar asks the owner to grant a suite it would never have started. Graded medium because the effect is a false refusal, not a false green. | sound | - | new:opt-in-asked-of-a-leg-that-would-not-run |
| 4 | correctness | tools/run-gates/run-selftests.sh@c0692e02:1964 | medium | medium | confirmed | At tools/run-gates/run-selftests.sh@c0692e02:1963-1965, when st is 0 the pooled/sweep branch prints `sweep GREEN — ... $OPTIN_NOTE` and only after that does `[ "$OPTIN_K" = 0 ] \|\| st=77`. The serial tail at 2298-2299 prints `self-tests SKIPPED` for the same state, and --attribute at 2261 sets a_verdict=skipped. So a pooled run with refused rows prints the GREEN token and exits 77. That contradicts help/slow-suites.md:85 ('never green') and the runner's own OPT-IN help text. The OPTIN_NOTE suffix does say how many rows were skipped, and the exit status is right, so the effect is contained to the summary token. | sound | - | class:verdict-printed-before-the-step-that-reverts-it |
| 5 | correctness | tools/lib/suite-grant.sh@317a3a5d:40 | low | low | confirmed | tools/run-gates/run-selftests.sh@903be53e:40 runs `cd "$ROOT"` before the inline block at 1245 calls `check_suite_grant`. The block (tools/lib/suite-grant.sh@317a3a5d:38-41) takes `_csg_d=${0%/*}` from the runner's own $0 and runs `cd -- "$_csg_d"` relative to the current directory, which is now ROOT. A relative $0 such as `run-gates/run-selftests.sh` launched from tools/ therefore fails that cd. `_csg_c` stays empty and the grant file is never read, so the suite is refused even with a live grant. This only matters when CLAUDECODE is set, it fails closed, and an agent launching from the repo root is unaffected, so it is low. | sound | - | gate:shell hygiene (a location probe asked from a moved directory) |
| 6 | correctness | tools/run-gates/run-gates.sh@4d214623:5465 | low | low | confirmed | report_one at tools/run-gates/run-gates.sh@39c02856:4317 treats rc 77 like `optin`: it is counted as a skip and an opt-in. The reuse-disagreement pass (5465) and the held-record pass (5706) skip only the word `optin`. A leg whose rc file reads 77 therefore has its cached ok deleted and is quarantined (5470-5474), and its held record is removed (5715). At base, report_one had no 77 case, so this diff introduced the inconsistency. One part of the claim is overstated: at the cache writer (5737-5738) a 77 already writes nothing, because `[ "$_crc" = 0 ] \|\| continue` skips it. The path is narrow because the hold pass unsets CLAUDECODE (3395), so this is low. | instance | - | class:two-answers-to-one-question |
| 7 | seams | tools/govkit/selftest.py@1667e91f:20051 | high | high | confirmed | I ran the probe and got `6 selftest.py` from the suite_grant_py carriers: branch-reconcile, drift-audit, govkit, lexicon, memory-recall and runlog. Each one calls check_suite_grant(os.path.basename(sys.argv[0]), ...), for example tools/govkit/selftest.py@d470d03c:20051 and tools/drift-audit/selftest.py@6b856d00:4630. The Python block admits a suite when `" name " in " names "`, a bare-name match. tools/run-gates/run-gates.sh@39c02856:3332 and tools/run-gates/run-selftests.sh@903be53e:1245 also pass `${_oi_c##*/}`. SUITE_PHRASE in tools/hooks/scratch-guard.js@0a1d4cdf:1856 rejects `/`, and help/slow-suites.md says a name has no directory. So a grant for `selftest.py`, which drift-audit's refusal tells the owner to type, also admits govkit's 11750 s selftest and the other four for 12 h. The shell carriers have no name collisions. check-slow-suites.py has no uniqueness arm. The block and help page are new in this diff. | sound | - | class:name-search-resolves-a-namesake |
| 8 | seams | tools/govkit/upgrade_walk.py@bf1ca7c3:1337 | medium | medium | confirmed | tools/govkit/upgrade_walk.py@30ed17cd:1336-1337 calls check_suite_grant first thing under `__main__`, before main() parses its arguments. Under CLAUDECODE with no grant, `--list` and `--case` therefore exit 77, and both are documented usage lines at :5-6. `--list` is not trivial: main() still builds a release tree with with_target=False. But it runs neither the full walk nor the leg, so refusing it as a slow suite is wrong. The effect is contained: an agent asks the owner for a grant it does not need. The finder's comparison holds for tools/memory-tree/corpus_ids.py@f48e901c:1858, which guards inside its selftest branch. | sound | - | new:slow-guard-covers-a-fast-mode |
| 9 | seams | help/slow-suites.md:20 | low | low | confirmed | help/slow-suites.md (new in this diff) shows `slow suites: scratch-guard.test.sh, govkit.test.sh` as its example. `git ls-files \| grep -c govkit.test.sh` printed 0, and govkit's carrier is selftest.py. The defect is in documentation only: copying the example grants nothing for govkit. | sound | - | class:doc-names-an-argument-the-code-never-reads |
| 10 | verification | tools/hooks/scratch-guard.test.sh@ee848fd7:1749 | blocker | blocker | confirmed | I ran `bash -n tools/hooks/scratch-guard.test.sh` at HEAD 5b39b510a. It exits 2 with "line 1749: syntax error near unexpected token `('". Line 1749's sed script now holds the pasted block header, and the apostrophe in `gov's` closes the quote. Line 66 calls check_suite_grant and exits 77 under an agent, so no agent run reaches 1749. With CLAUDECODE unset, the owner's runs and CI both reach it, so the held scratch-guard leg goes red there and the SGG arms never run. tools/check-slow-suites.py@5293f23a:172 checks only the marker and the column-0 call, so it reports this file as clean. | sound | - | new:inline-injector-rewrites-a-quoted-marker |
| 11 | intent | tools/lib/suite_grant.py@469f0860:75 | high | high | confirmed | Six slow carriers share the file name `selftest.py`: branch-reconcile, drift-audit, govkit, lexicon, memory-recall and runlog. Each calls `check_suite_grant(os.path.basename(sys.argv[0]), ...)`. suite_grant.py's match is `" %s " % name in " %s " % names`, keyed only on that bare name. The refusal tells the owner to type `slow suites: selftest.py`. Once the owner types it, all six suites are admitted for 12 h. This diff introduced the whole mechanism (tools/lib/suite-grant.sh does not exist at the base). The result is that the guard admits suites the owner never named, which defeats the build's stated intent. | sound | name-search-resolves-a-namesake | class:name-search-resolves-a-namesake |
| 12 | intent | help/slow-suites.md:8 | low | low | confirmed | help/slow-suites.md line 8 says both parts are "in the hooks kit". The next bullet itself places check_suite_grant in tools/lib/suite-grant.sh. That file's header says `<prefix>/lib/` travels to nobody, so each suite carries an inline copy. The page gets where the block lives wrong. Behaviour is unaffected. | sound | - | new:doc-places-a-canonical-in-the-wrong-kit |
