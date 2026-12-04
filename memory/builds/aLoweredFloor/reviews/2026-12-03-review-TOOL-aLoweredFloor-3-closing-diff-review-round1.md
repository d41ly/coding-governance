**Serves:** diff-review TOOL-aLoweredFloor-3 TOOL-aLoweredFloor-4 TOOL-aLoweredFloor-5 TOOL-aLoweredFloor-6 TOOL-aLoweredFloor-7
**Caused-by:** TOOL-aLoweredFloor-3

# aLoweredFloor — Tier-2 diff review of the cumulative diff landing on main, round 1

*2026-12-03. Five finder lenses ran, then skeptic batches prompted to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: NEITHER `specs` nor `context` was supplied, so the lenses had only the range's commit messages to read intent from. Checklist: 64 items, acquired by the harness from `--for-diff` over the range, each assigned to exactly one lens (security 13, correctness 13, seams 13, verification 13, intent 12). By design: 1 invariant from the checklist's by-design block.*

**Range reviewed: `33ca56dfda9e2246f5ac8cd5d11d37baf15c0dbb...e1c28a880635143bd77655aae29a0a9f1151fc12`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER.
Three items are HIGH.
H1: the scope pass marks a child `scoped` that the reuse block had already drawn as its sample, so the child is executed after dispatch, reported as nondeterministic and quarantined (findings 8, 16).
H2: evidence arm P5 runs on a stale proof, so it stays green under the break it names (finding 11).
H3: the build and units 3, 5, 6 and 7 read CLOSED while their ledgers still answer criteria `OWED to the close` (finding 17).
Ten items are MEDIUM and five are LOW.
Most of the MEDIUM items sit on the unit-7 path-proof mechanism, which no leg uses yet (paths-proof.txt holds no row), so they are latent today and become live with the first proven leg.
I recommend folding H1, H2 and H3 before the landing, and M1 with them because it can write to the graded repository.
The remaining MEDIUM items on `--prove-paths` should be folded before any leg declares `reads.paths`.
The LOW items can be folded or filed.

## Review shape

Intensity full, raw 20, confirmed 20, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 18 items (0 blocker, 3 high, 10 medium, 5 low).
Adjudicated tally by raw confirmed finding: 20 (0 blocker, 3 high, 11 medium, 6 low).
The two tallies differ because findings 8 and 16 describe one defect and form one item, and findings 10 and 15 describe one defect and form one item.
Every confirmed finding keeps its bracketed binding grade.
Finding 4's binding grade is the skeptic's MEDIUM, re-graded from the finder's HIGH.
No finding was refuted and no same-address pair was shown, so no twin is flagged.
Findings 2 and 4 both rest on `--prove-paths` dropping an out-of-root read, but their triggers and fixes differ (the skeptic of 4 says so), so they stay two items.
Findings 6 and 14 both sit in `run_leg`'s timeout, but one is a timeout read as a verdict and the other a timeout that does not bound, so they stay two items.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- 0 contradictory verdicts demoted to unverified.
- 0 orphaned duplicate refutations demoted to unverified.
- 0 duplicate refutations counted as merged confirmations.
- 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 17 judged sound, 0 judged UNSOUND, 3 judged INSTANCE-ONLY (findings 2, 3, 13), 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (finding 4, HIGH to MEDIUM).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed is `refuse`; 64 class slugs handed; 234 leg names read from tools/gate-legs.json.

No lens and no skeptic batch died, and no verdict was demoted or discarded.
The non-zero counts are the 3 INSTANCE-ONLY fixes and the 1 re-grade, each carried into its item below.
Several findings were established by reading alone: findings 1, 5 and 16 name what their skeptic could not run.

## HIGH

### H1. The scope pass marks a sampled or aged child `scoped`, so it is executed after dispatch and quarantined (findings 8, 16)

**Where:** `tools/run-gates/run-gates.sh@5181a3ce:4397` and `:4398`, the scope pass (:4390-4400).
The markers are written at :4265-4267 (`.aged`) and :4276-4278 (`.sampled`), and consumed at :5932-5957.

**What is wrong:** the reuse block draws a child holding a cached ok as its sample, writes `$WORK/$i.sampled` and leaves no `.rc`, meaning the leg is to execute.
The scope pass runs after both reuse blocks and tests only `.rc` and `.heldrun` on child and parent.
It therefore writes `scoped` into the sampled child's `.rc` and removes no marker.
The post-dispatch sample block enters its `.sampled` arm before the skip-set `case` at :5948 that lists `scoped`, sees `_rc` = `scoped`, not `0`, and runs `runleg "$i" .sample`.
It then prints `nondeterministic · <leg>` or `cache disagreement · <leg> · <key>` (deleting the cache entry), and :5956 writes `quarantine.<key>`.
The same miss leaves an `.aged` child scoped with its age count never reset.
Before this diff a sampled leg always held a numeric rc.

**Consequence:** a child the bar printed as `GATE skip <child> (scoped: ...)` is executed anyway, reported as nondeterministic though it ran once, and quarantined from reuse until its manifest row changes.
If that lone run is red, a valid cache entry is deleted under a `cache disagreement` line.
The path is real: scope-proof.txt holds a row for `positional (the citation check alone)` under `tags (the resolver's checks)`; the parent declares no read class, so push mode never reuses it, while the child declares `history` and is eligible for the 25% draw.
No bar verdict moves.
Finding 16 binds at HIGH: a false diagnosis and a persistent false quarantine on a narrow path, contradicting the spec's "spawns nothing".
Finding 8 binds at MEDIUM: its skeptic weighed the same defect as contained, since no verdict moves, and noted the saving is lost only on bars where the parent is reused.
The item takes the highest grade, HIGH.

**Fix (judged SOUND by the skeptic for each of 8 and 16; merged here):** in the scope pass, do not scope a leg the reuse block chose to execute: leave the child running when `$WORK/$i.sampled` or `$WORK/$i.aged` exists, beside the `.heldrun` test at :4397, or remove both markers when writing `scoped`.
Also make the sample block skip a non-numeric rc, which closes the general `.sampled` plus non-numeric-rc shape.

**Left-shift gate:** an arm in `tools/run-gates/run-gates.evidence.test.sh`, seen red first: a fixture pair with a proven child holding a cached ok, `GATE_REUSE=1 GATE_REUSE_SAMPLE=1`, the parent forced to execute, asserting no `nondeterministic` or `cache disagreement` line, no marker file and no `quarantine.*` file for the child.
Finding 16's probe gives the sequence on arm 15's stub pair: run `GATE_REUSE=1 GATE_REUSE_SAMPLE=0` twice, then `GATE_REUSE=1 GATE_REUSE_SAMPLE=1`.
Class: `invariant-held-on-one-admission-path`.

### H2. Arm P5 runs while pp's proof is stale, so it certifies a rule its fixture never triggers (finding 11)

**Where:** `tools/run-gates/run-gates.evidence.test.sh@81eb49e1:2283` (P5), after P4 at :2271-2279.

**What is wrong:** P4 appends a byte to `fx/reader.py` and asserts the runner prints `paths — pp is keyed on the whole tree: proof stale`.
Nothing re-proves pp before P5, which runs on the same HEAD.
In P5 the thirteenth manifest field is therefore `!proof stale`, and `keyspecs[pp]` is empty.
P5 claims "the paths never scope a run", but there are no paths for pp to be scoped by.

**Consequence:** a regression that lets the guard pass read `keyspecs[$i]` in place of `guards[$i]` (the break spec AC6 and AC8 name) leaves pp unskipped in P5, so P5 stays green.
An unguarded leg skipped by a scoped bar on its key-only path set would ship unseen; the only other check is AC6's one-off grep, which is not a gate.
The product code is correct today and no manifest row declares paths, so the effect is a vacuous arm that misleads the next change: HIGH.

**Fix (judged SOUND by the skeptic):** re-prove pp before P5 (run `py_reads.py --prove-paths pp` after P4, commit the row, assert the PROVEN line), or move P5 to sit after P1 where the proof is fresh.
Add a control that the P5 run prints no `paths — pp is keyed on the whole tree` line.
Then stage the break (the guard pass reading `keyspecs[$i]`) and observe P5 red.

**Left-shift gate:** the control line above in the `run-gates evidence` leg, so P5 fails whenever its fixture is on the fallback.
Class: `fixture-passes-by-finding-nothing`.

### H3. The build and units 3, 5, 6 and 7 read CLOSED while their ledgers answer criteria `OWED to the close` (finding 17)

**Where:** `memory/builds/aLoweredFloor/README.md@97657487:68`, and the ledgers under `memory/builds/aLoweredFloor/build/` (3-1, 5-2, 6-1, 7-1).

**What is wrong:** specs 3, 5, 6 and 7 carry `**Status:** CLOSED` and the README's index reads `Build status: CLOSED`.
Their ledgers still answer criteria with `OWED to the close`: ledger 3-1 (AC4, AC7, AC8 and four partial lines), 5-2 (AC1, AC5, AC6), 6-1 (AC7, AC8, AC9), 7-1 (AC8, AC9, AC10).
Only unit 4 has a later ledger (4-3) observing its owed lines; ledger 7-2 answers AC9 alone, as UNPROVEN.
No seen-red line exists for any new arm, while the floors were raised (evidence 320 to 366, canary 505 to 524) on arms "counted by reading and unrun".
`memory/HYGIENE.md` allows two answer forms and no third; its check 23 reads shape only, so a backticked token followed by OWED passes.
`memory/LIVE.md` carries no row for the build, so the owed suite runs, staged reds and closing bar are tracked nowhere live.
Not checked by the skeptic: the claim that unit 6's proving output lives only in commit 45cc1f586's message.

**Consequence:** a closed status certifies criteria nobody observed, and the next reader takes the reuse and skip mechanisms as proven by a real bar.
Nothing has landed on main yet, so HIGH and not BLOCKER.

**Fix (judged SOUND by the skeptic):** keep units 3, 5, 6 and 7 non-terminal, or record the owed observations in a new ledger, until the main loop has seen each arm red then green, run the opted-in suites and the closing bar, and written OBSERVED or AMENDED lines.
Add unit 6's proving output to its record.

**Left-shift gate:** make check 23 in the `memory hygiene` leg refuse an `OWED` answer on a CLOSED spec, so the third form fails where the rule is stated.
Class: `rule-stated-with-no-check-that-fails`.

## MEDIUM

### M1. `--scope-prove` runs its scratch clone's git commands under the caller's `GIT_*` variables (finding 1)

**Where:** `tools/run-gates/pass_legs.py@e524fe40:355` (`run_git`), the clone at :376, the legs' env at :491.

**What is wrong:** `run_git` and the `git clone` call `subprocess.run` with no `env=`, and the legs' env drops only `GATE_` names.
The sibling `py_reads.py` builds a `GIT_`-free env for its git calls, and `fork-count.sh` unsets `GIT_*` for the same reason.

**Consequence:** started where git exports an absolute `GIT_DIR` (a hook, `git rebase --exec`, an alias in a linked worktree), `git -C <tmp> add -A` and `commit --no-verify` address the real repository with the clone as work tree.
The planted fixture files are staged into the real index and committed onto the real branch as `probe: scope case ...`, and the proof is judged on legs reading the real git dir.
The path is narrow (a hand-run verb) and recoverable, but it writes to the graded repository.
Not executed: the skeptic's reproduction was blocked by scratch-guard, so this rests on the source and git's documented `GIT_DIR` rule.

**Fix (judged SOUND by the skeptic):** build one env for `run_scope_case` that drops every `GIT_*` name as well as `GATE_*` and pass it to `run_git`, the `git clone` and both `run_leg` calls.

**Left-shift gate:** an evidence-suite arm running `GIT_DIR=$(git rev-parse --absolute-git-dir) python tools/run-gates/pass_legs.py --scope-prove '<child>'` in a throwaway clone and asserting `git log -1 --format=%s` does not read `probe: scope case ...`.
Class: `inherited-env-retargets-a-check`.

### M2. `--prove-paths` traces the leg under the inherited environment and drops every out-of-root read without a gap (finding 2)

**Where:** `tools/run-gates/py_reads.py@c52743ee:664` (the traced leg's env), and the `elif derive_rel(value) is not None` branch at :700.

**What is wrong:** the traced leg runs under `dict(os.environ, ...)` with nothing stripped, and the proof row names no override.
A traced read outside the root is discarded with no gap.
`tools/run-gates/pass_legs.py@e524fe40:129` and `tools/run-gates/derive-ceilings.py@b8c1709f:140` read `GATE_LEGS` in preference to the in-root manifest.

**Consequence:** a proving run with `GATE_LEGS` exported to an out-of-root file makes a manifest-reading leg read the override; the in-root read never happens, the out-of-root read is dropped, and the set is PROVEN without the manifest.
The runner then keys the leg on the declared paths alone, so a later manifest edit does not move its key and a stale green is reused, at the push boundary too.
Latent today: no leg declares `reads.paths`.

**Fix (the finder's fix was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** make the out-of-root gap mandatory.
In `run_prove_paths`, a `read` or `list` row whose path is outside the root and not under the interpreter's prefixes (`sys.prefix`, `sys.base_prefix`) or the system temp directory is a gap (kind `read`, detail the absolute path).
Keep the `GATE_*`/`GIT_*` strip for the traced leg alongside it.
The finder's proposal (strip `GATE_*` and `GIT_*` only, with the out-of-root gap optional) cures the cited instance alone: other retargeting variables (CODEBASE_MAP_ROOT, PROCMON_ROOT, GOV_SETTINGS_JSON, SPEC_TOKENS_CACHE, FX_AGENT_ROOT) stay standing.

**Left-shift gate:** one `py_reads.py` selftest plant for the out-of-root gap, and an arm proving a fixture leg with `GATE_LEGS` exported to an out-of-root file that must end UNPROVEN or prove the same set as the clean run.
Class: `inherited-env-retargets-a-check`.

### M3. `--prove-paths` passes a leg that reads git-dir state when run from a linked worktree (finding 4)

**Where:** `tools/run-gates/py_reads.py@c52743ee:700`, with the admitted `rev-parse` forms at :495-496.

**What is wrong:** `check_git_admitted` admits `git rev-parse --git-dir` and `--git-common-dir`, so a leg can learn the git dir without a spawn gap and open files there.
In the main checkout those reads are `.git/...` inside the root and are `read` gaps.
In a linked worktree the git dir and common dir are outside the root, so the same reads are silently dropped.

**Consequence:** the proof result depends on where it is run, and builds here run in worktrees.
A leg reading HEAD, refs or `gate-ledger.tsv` reads PROVEN, is keyed on its declared paths alone, and a reuse carries a verdict that depends on state the key does not hold.
Binding grade MEDIUM (the skeptic's, re-graded from the finder's HIGH): latent since no leg declares `reads.paths`, it needs a leg opening git-dir files from Python directly, and the post-merge full bar bounds a too-narrow set.

**Fix (judged SOUND by the skeptic):** in `run_prove_paths`, resolve `git rev-parse --git-dir` and `--git-common-dir` once and treat a `read` or `list` row under either as a gap (kind `read`, detail the git-dir-relative path).
M2's mandatory out-of-root gap would also cover it; the two fixes should be designed together.

**Left-shift gate:** one `scan_trace_gaps` selftest plant, and a probe proving a stub leg that opens `<git-common-dir>/HEAD` from a linked worktree, observed UNPROVEN.
New class: `unseen-read-counts-as-no-read`.

### M4. The trace hook records no `os.fork`, so a forked child's reads never reach the proof (finding 5)

**Where:** `tools/run-gates/py_reads.py@c52743ee:437`, in `TRACE_HOOK` (:408-464); the `untraced child` count at :539.

**What is wrong:** the hook handles `open`, the listings and the spawn family, and no arm handles `os.fork` or `os.forkpty`.
Rows are written by an `atexit` handler, so a forked child leaving through `os._exit` (what `multiprocessing.popen_fork` does) writes no block.
A fork adds no spawn row, so the `untraced child` count balances.
A forked child that exits normally adds a block and can mask one genuinely untraced Python spawn.

**Consequence:** on a POSIX node a leg using fork reads files in children the trace never sees, and the set reads PROVEN.
Established by reading; not run, as the reviewing node is Windows.
Latent: no Python file under tools/ or skills/ uses fork, and no leg declares a path set.

**Fix (judged SOUND by the skeptic):** record `os.fork` and `os.forkpty` as a `spawn` row that `scan_trace_gaps` grades as a gap (kind `spawn`, detail `os.fork`).

**Left-shift gate:** the selftest plant for it, and on a POSIX node a stub leg that forks, reads an undeclared file in the child and calls `os._exit(0)`, which must end UNPROVEN.
New class: `unseen-read-counts-as-no-read`.

### M5. A leg killed at its ceiling is read as an ordinary red verdict by the scope-case rule (finding 6)

**Where:** `tools/run-gates/pass_legs.py@e524fe40:368` (`run_leg` maps the timeout to 124), the case rule at :406-413.

**What is wrong:** `run_leg` returns rc 124 with the partial output on a timeout, and the rules never distinguish it from a leg's own red exit.

**Consequence:** a parent that times out satisfies "the parent exits non-zero wherever the child does" without reaching the shared checks.
A child that times out after printing its `expect` rows also holds, with its later rows never compared.
A clean case in which both legs time out leaves `why` empty with zero rows.
`--scope-prove` then writes a proof row and the bar skips the child on full bars.
Contained: a parent killed before printing the child's rows still fails on `missing`, and the real ceilings are 300 to 12720 s (PINNED).

**Fix (judged SOUND by the skeptic):** in `run_scope_case`, set `why` (for example `the parent/child ran past its ceiling`) when either exit is the timeout branch, before the other rules.
Carry a flag from `run_leg`, not the number 124, which a leg may exit with itself.

**Left-shift gate:** an evidence-suite arm with a stub parent that sleeps past a 1 s (PINNED) ceiling, expecting UNPROVEN.
New class: `timeout-exit-read-as-a-verdict`.

### M6. The refusing side of `--prove-paths` has no gate (finding 12)

**Where:** `tools/run-gates/py_reads.py@c52743ee:622` (`run_prove_paths`), the row removal at :717-718.

**What is wrong:** the only end-to-end run of the verb in any suite is the PROVEN fixture (evidence suite :2236-2240).
The selftest feeds synthetic rows to `scan_trace_gaps`, so the path from the trace hook through `derive_spawn_words`, the exe substitution and `derive_rel` to an UNPROVEN verdict and the row's removal is executed by no check.
`--paths-check` and the `no proof row` reading have no arm either.
Spec AC4 and AC5 were one-off fixture probes.

**Consequence:** a change that stops the hook or its translation from surfacing an outside read or a non-admitted spawn would write PROVEN rows for legs that read outside their set, with every suite green.
Contained today because no manifest row declares `paths`.

**Fix (judged SOUND by the skeptic):** add evidence-suite arms over the pp fixture, one per AC4 change: the reader also opens `other/b`, lists the root, spawns `git ls-files` with no pathspec, spawns `bash`; the row declares `unused/`; `gp/f` holds `broken`.
Each asserts exit 1, `prove-paths: UNPROVEN pp`, the named gap kind, and no `pp` row in paths-proof.txt after a row was present.
Add one `--paths-check` arm for `proof stale` and one for `no proof row`, and raise FLOOR_ASSERTIONS by the count.

**Left-shift gate:** those arms, in the `run-gates evidence` leg.

### M7. The runner's path and key fallback branches have no check (finding 13)

**Where:** `tools/run-gates/run-gates.sh@5181a3ce:3252` (`!not plain`), with `!guarded` at :3107, `no proof reader` at :3105, `no proof row`, and unit 3's non-plain dash branch in `build_input_keys` near :3909.

**What is wrong:** P4 covers `proof stale` only.
A grep of both run-gates suites for `not plain`, `no proof reader`, `guarded` and `no proof row` returns only the P4 line.
`no proof reader` is the state of every adopter tree, since kit.toml withholds py_reads.py.

**Consequence:** each branch decides whether a leg is keyed on the whole tree, a path set or nothing, and a regression in any of them passes every suite.
Examples: a proven set with a glob element reaching `git ls-files` as a pattern; a missing py_reads raising out of the manifest program and stopping an adopter's bar.
The branches fail toward more work, so the effect is contained.

**Fix (the finder's fix was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** one arm per reason word the read loop can print, including the cited line 3252: a proven, unguarded row whose `reads.paths` holds a non-plain element, asserting stderr names `not plain` and the leg is not reused after an outside commit.
Add that to the finder's four arms over the lineage fixture: (a) py_reads.py deleted from the scratch kit, the bar still runs, pp executes after an `other` commit, stderr names `no proof reader`; (b) the proof row deleted, asserting `no proof row`; (c) a row with `paths` and a guard, asserting the stderr wording and that the row's key moves with its guard; (d) a guarded leg whose argv names a tracked file with a non-plain byte, asserting no `GATE reuse` under GATE_REUSE=1.
Stage each red once.
The finder's (a) to (d) alone cure the cited instances and leave the reason-word class standing.

**Left-shift gate:** those arms, in the `run-gates evidence` leg.

### M8. `run_leg`'s ceiling does not bound a leg whose descendants hold the pipe (finding 14)

**Where:** `tools/run-gates/pass_legs.py@e524fe40:365`.

**What is wrong:** `run_leg` uses `subprocess.run(..., stdout=PIPE, timeout=bound)`.
On Windows, after the timeout, only the root process is killed and `communicate()` then waits for pipe EOF with no timeout.
The leg is started as `bash -c 'exec "$@"'`, which under MSYS leaves the real leg and its children holding the pipe.
The skeptic reproduced the shape: a 2 s timeout raised only after the child's 12 s (PINNED) sleep ended.
The docstring (:424) says each leg is "bounded by its row's `ceiling`".

**Consequence:** a hung leg, the case the ceiling exists for, blocks `--scope-prove` with no bound on the node where proofs are written.
The rc 124 branch is observed by no check.
No wrong proof is written; the effect is a hang on a hand-run verb.

**Fix (judged SOUND by the skeptic):** use `Popen` with `communicate(timeout=bound)`; on timeout kill the tree (`taskkill /T /F` on Windows, a process group elsewhere) before the final read, or write the leg's output to a temp file.
M5 and M8 touch the same lines and should be folded together.

**Left-shift gate:** an evidence arm with a stub parent that starts a sleeping child and exceeds a ceiling of a few seconds, asserting the verb returns within a bound and ends UNPROVEN or refused.
Class: `bounded-through-a-pipe-is-unbounded`.

### M9. Unit 7 ships its mechanism off for every leg and is CLOSED with no Parked decisions entry (finding 18)

**Where:** `memory/builds/aLoweredFloor/README.md@97657487:49` (Parked decisions), against the rule at :36.

**What is wrong:** `py_reads.py --paths-check` prints nothing, paths-proof.txt holds only its header, and no manifest row carries `paths`: 0 of 14 candidates proved.
Ledger 7-2 says the mechanism is "built and off", names the switch (an owner decision on which git forms count as proof), and says AC9's whole output and second run were not taken.
The README's "Fires, or it is open" rule requires the switch and its measurement under Parked decisions, which names levers 1 and 2 alone.
Spec 7 stays CLOSED at rev-1.
The skeptic narrowed one part: S8 is not strictly unmet by an empty result; the spec's goal sentence and AC9's kept-output clause are what went unmet, and AC10 is vacuous.

**Consequence:** the build index reads as five mechanisms delivered while one fires for no leg.
Contained to records.
It overlaps H3 only on unit 7's owed criteria; the missing Parked entry is a separate defect.

**Fix (judged SOUND by the skeptic):** add a Parked decisions entry for unit 7 naming the owner decision and the measurement in ledger 7-2, and amend spec 7 (S8, AC9, AC10) by an AMENDED ledger line or a revision.

**Left-shift gate:** no existing check reads the "Fires, or it is open" rule; record the class in the project's bug-class checklist, and consider a build-README check that a unit whose proof file holds no row has a Parked entry.
New class: `mechanism-shipped-off-with-no-parked-entry`.

### M10. Three suites gained arms and raised floors while their budget rows kept the earlier readings (finding 19)

**Where:** `tools/run-gates/run-gates.evidence.test.sh@81eb49e1:371` (the floor), against the unchanged `tools/run-gates/selftest-budgets.txt`.

**What is wrong:** the evidence suite's floor went 320 to 366 with K1-K8, P1-P5 and the scope-proof arms, about 18 new bar or proving invocations; its row still reads `run-gates evidence 2250 worst of 12 readings 1500s, x1.5`.
`run-gates.test.sh` went 505 to 524 against `run-gates canary 3660`, and `govkit selftest` gained `check_paths_emission`.
The range does not touch the budgets file and no ledger says why.

**Consequence:** the margin shrinks unseen until a loaded node cuts a suite as a timeout at an unrelated commit.
Whether the added cost exceeds the x1.5 margin is not established, since the suites were not run.

**Fix (judged SOUND by the skeptic):** when the main loop first runs each suite alone on the owner's opt-in, rewrite the three budget rows from that reading at the file's stated margin and check each leg's `ceiling` against `ceiling-margin.txt`, or record in the unit ledgers why the rows hold.

**Left-shift gate:** the class is already recorded as `budget-row-not-remeasured-after-added-arms`; a check that a commit raising a suite's FLOOR_ASSERTIONS also touches its budget row or names the reason would make it fail at the commit.

## LOW

### L1. The plant-path refusal compares `.git` case-sensitively (finding 3)

**Where:** `tools/run-gates/pass_legs.py@e524fe40:458`.

**What is wrong:** the refusal tests `parts[0] == ".git"` exactly, so a case in scope-cases.json planting `.GIT/hooks/post-commit` or `.Git/config` passes.
This repo reports `core.ignorecase` true, where that path is the clone's git dir.

**Consequence:** on a case-insensitive filesystem a case file can write into the scratch clone's `.git`: `--no-verify` does not skip `post-commit`, and a planted `config` runs a command on the next `git add -A`.
The refusal is weaker than its message.
LOW: scope-cases.json is a tracked, project-owned file, so no boundary is crossed.

**Fix (the finder's fix was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** decide on the resolved target, not the spelling.
In `run_scope_case`, before each plant or append write, refuse when `os.path.normcase(os.path.realpath(path.parent))` is not under the realpath of `tmp`, or is the realpath of `<tmp>/.git` or under it.
Keep a case-folded, trailing-dot-and-space-stripped `.git` component check in `run_scope_prove` as the early refusal.
The finder's proposal (a case-folded comparison over every component) cures the cited instance alone: the NTFS short alias `GIT~1` still passes a name comparison.

**Left-shift gate:** add `.GIT/x` to the refusal's selftest arm.
New class: `containment-judged-by-spelling`.

### L2. The fallback line says a guarded leg is keyed on the whole tree (finding 7)

**Where:** `tools/run-gates/run-gates.sh@5181a3ce:3255`, field `!guarded` from :3107.

**What is wrong:** for a row carrying both `reads.paths` and a guard, the runner prints `<leg> is keyed on the whole tree: guarded`, while :3258 keys the leg on its guard's specs.

**Consequence:** a stderr line that states the wrong key.
No effect on key or verdict; `leg_factory.check_declarations` refuses such a row in gov's own manifest, so it is reachable only through a hand-edited or fixture manifest.

**Fix (judged SOUND by the skeptic):** print a separate wording when the reason is `guarded`, for example `run-gates: paths — <leg> keeps its guard's key: its reads.paths is not used`, or skip the line for that reason.

**Left-shift gate:** M7's arm (c), asserting the stderr wording for a row with `paths` and a guard.
New class: `one-message-printed-for-a-reason-it-misstates`.

### L3. The scoped count is subtracted from `ran` but written by no verdict-record writer (finding 9)

**Where:** `tools/run-gates/run-gates.sh@5181a3ce:6494` (the final writer, :6489-6499), with the RED writer at :6247-6260 and the REFUSED writer at :6277-6288.

**What is wrong:** `scopeds` is subtracted from `ran` at :6190 and printed in the summary note at :6161, but the durable record writes `ran`, `failed`, `skipped`, `held`, `reused` and no scoped count.

**Consequence:** a reader of the run record sees `ran` shrink with `skipped 0` and nothing naming why, the silent shrink the runner's comment at :6163 says the other classes are named to prevent.
No verdict or stamp reads the missing key.

**Fix (judged SOUND by the skeptic):** write `printf 'scoped\t%s\n' "${scopeds:-0}"` beside `skipped` in the GREEN and RED writers and 0 in the REFUSED one, and state it in the README's record key list.

**Left-shift gate:** an assertion in the scope arms of the `run-gates canary` suite that the verdict record carries a `scoped` key equal to the count the summary prints.
New class: `result-class-absent-from-the-durable-record`.

### L4. `SCOPE_REASONS` and `PATHS_REASONS` are called the closed reason set, yet nothing reads them and the runner prints words outside both (findings 10, 15)

**Where:** `tools/run-gates/pass_legs.py@e524fe40:74` and `tools/run-gates/py_reads.py@c52743ee:400`; the runner's words at `tools/run-gates/run-gates.sh@5181a3ce:3128`, :3105, :3107 and :3251-3252; the `keypaths` array at :3231 and :3254.

**What is wrong:** `SCOPE_REASONS` is commented "Closed: the runner prints the word and a reader may match on it", yet the runner prints `no proof was read`, which is not a member.
`PATHS_REASONS` lists two words while the runner also prints `no proof reader`, `guarded` and `not plain`.
Neither tuple is referenced outside its definition and a docstring.
The `keypaths` array is appended per row and never read (finding 10).
The skeptics noted `PATHS_REASONS` carries no "closed" comment of its own, so that half of the claim is weaker.

**Consequence:** a consumer written against the catalogue would miss reasons the runner emits, and the tuples can drift further with no gate noticing.
No behaviour is affected.

**Fix (judged SOUND by the skeptic for each of 10 and 15; merged here):** either drop the two tuples and the `keypaths` array, or make the tuples the single source by adding the runner-side words, or state that they cover only the proof reader's own words.

**Left-shift gate:** one selftest assertion that every `!reason` literal in the runner's manifest program and read loop is a member of the matching tuple.
Class: `two-answers-to-one-question`.

### L5. Spec 3's criteria preamble spells the scratch location `%TEMP%` (finding 20)

**Where:** `memory/builds/aLoweredFloor/spec/2026-12-02-spec-TOOL-aLoweredFloor-3.md@02b8006d:221`.

**What is wrong:** the preamble places every probe's scratch repository under `%TEMP%`, a cmd.exe spelling, while the probes are bash fixture bars.
Specs 6 and 7 say "the system temp directory".

**Consequence:** pasted into bash, the spelling makes a literal `%TEMP%` directory inside the worktree the same sentence says the fixture must sit outside of.
The skeptic judged this weak: the token sits in prose, not in a command, and the spec is CLOSED with its suite built.

**Fix (judged SOUND by the skeptic):** spell it `$TEMP` or "the system temp directory", as the sibling specs do.

**Left-shift gate:** the class is recorded as `a-cmd-percent-var-in-a-bash-criterion-stays-literal`; a spec-audit grep for `%[A-Z]+%` in a criteria section would catch the next one.

review-shape kind=diff-review round=1 intensity=full at=synth raw=20 confirmed=20 refuted=0 merged=0 unverified=0 blocker=0 high=3 medium=11 low=6 agents=11 out-tokens=187609 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=3 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/run-gates/pass_legs.py@e524fe40:355 | medium | medium | confirmed | Read tools/run-gates/pass_legs.py@e524fe40:344-394 and :491. `run_git` (:355) and the `git clone` (:376) call subprocess.run with no `env=`, so they inherit the caller's environment whole; the legs' env at :491 drops only `GATE_`. A grep for `GIT_` in the file matches nothing, while tools/run-gates/py_reads.py@c52743ee:253 and :645 both build a `GIT_`-free env for their git calls. With an absolute GIT_DIR exported and no GIT_WORK_TREE, git takes the cwd as the work tree, so `git -C <tmp> rev-parse HEAD` answers the real HEAD (equal to `head`, so the checkout at :381 is skipped), and `add -A` (:389) plus `commit --no-verify` (:390) stage and commit the clone's files with the plants onto the real branch. The preflight at :468-478 does not stop it: started from the repo root it resolves the same root. `run_scope_case` and `--scope-prove` are absent at the base, so the diff introduced it. Not executed: my throwaway-repo reproduction was blocked by scratch-guard, so this rests on the source and git's documented GIT_DIR rule. Medium: a write to the graded repository, but only on a hand-run verb under an exported absolute GIT_DIR, and recoverable. | sound | - | class:inherited-env-retargets-a-check |
| 2 | security | tools/run-gates/py_reads.py@4ae8e33b:664 | medium | medium | confirmed | Read tools/run-gates/py_reads.py@4ae8e33b:645-704. The traced leg runs under `dict(os.environ, ...)` (:664) with nothing stripped, although the same function builds a `GIT_`-free `genv` for its own git calls (:645) and tools/run-gates/pass_legs.py@e524fe40:491 strips `GATE_` for its legs. `derive_rel` returns None outside the root and the `elif derive_rel(value) is not None` branch (:700) drops such a row with no gap. tools/run-gates/pass_legs.py@e524fe40:129 and tools/run-gates/derive-ceilings.py@b8c1709f:140 do read `GATE_LEGS` in preference to the in-root manifest, so an exported override moves that read out of the root and out of the trace. The spec (TOOL-aLoweredFloor-7 spec, lines 151 and 153) states both behaviours, but its 'What this does not check' list (lines 277-291) names neither, and the harness's by-design list does not cover it. `run_prove_paths` is new in this diff. The path is narrow: the author must derive and prove the set under the override, otherwise a declared manifest path prints a `dead path` gap. It is also latent: paths-proof.txt holds no row and the unit-7 record says no leg can be proven yet. The effect is contained, hence medium. The proposed fix is graded instance because Python tools here read many other retargeting variables (CODEBASE_MAP_ROOT, PROCMON_ROOT, GOV_SETTINGS_JSON, SPEC_TOKENS_CACHE, FX_AGENT_ROOT), which stripping two prefixes leaves standing; the out-of-root gap the finder marks optional is the part that cures the class. | instance | inherited-env-retargets-a-check | class:inherited-env-retargets-a-check |
| 3 | security | tools/run-gates/pass_legs.py@e524fe40:458 | low | low | confirmed | Read tools/run-gates/pass_legs.py@e524fe40:455-459 and :382-388. The refusal tests `parts[0] == ".git"` exactly, so `.GIT/hooks/post-commit` or `.Git/config` passes it and `run_scope_case` writes `pathlib.Path(tmp, rel)` with parents created. `git config core.ignorecase` in this worktree printed `true`, so that path is the clone's git dir here. The commit at :390 passes `--no-verify`, which does not skip post-commit, and the `add -A` at :389 reads the clone's config. So the refusal's own claim ('a path outside the clone's tracked tree') does not hold. The code is new in this diff. Low: scope-cases.json is a tracked, project-owned file whose author can already change the leg scripts themselves, so no boundary is crossed; the defect is a refusal weaker than its message. The proposed fix is graded instance because, on NTFS with 8.3 names enabled, the short alias of `.git` (`GIT~1`, the form git's core.protectNTFS guards) still passes a case-folded name comparison. | instance | - | new:containment-judged-by-spelling |
| 4 | correctness | tools/run-gates/py_reads.py@4ae8e33b:700 | high | medium | confirmed | Read tools/run-gates/py_reads.py@4ae8e33b:680-704 and :484-503. `derive_rel` maps any path whose relpath from the realpath'd root starts `../` to None, and the `elif` at :700 drops that row with no gap. `check_git_admitted` (:495-496) admits `rev-parse` with `--git-dir` and `--git-common-dir`, so a leg can learn the git dir without a spawn gap and then open files there. In a linked worktree such as this one the git dir sits under the main checkout's `.git/worktrees/`, outside the worktree root, so those reads vanish; in the main checkout the same reads are `.git/...` inside the root and are `read` gaps that can never be declared away (no tracked file matches). The proof therefore depends on where it is run. Spec step 3 (line 153) states the in-root filter, but its 'What this does not check' list (lines 277-291) does not name git-dir reads, and the harness's by-design list does not cover it. `run_prove_paths` is new in this diff. Not a duplicate of id=2: a different trigger, and id=2's env strip does not cure it. Graded medium, not the finder's high: it is latent (paths-proof.txt holds no row; the unit-7 record shows all 14 candidates unprovable on spawn gaps), it needs a leg that opens git-dir files from Python directly, and the spec's own residual (line 290) bounds a too-narrow set by the post-merge full bar. The proposed fix is sound for the git-dir class the claim names: it makes the worktree result match the main checkout's and leaves such a leg unprovable, which is right for state no key holds. | sound | - | new:unseen-read-counts-as-no-read |
| 5 | correctness | tools/run-gates/py_reads.py@4ae8e33b:437 | medium | medium | confirmed | Read TRACE_HOOK at tools/run-gates/py_reads.py@4ae8e33b:408-464. `_hook` handles `open`, the listings, `glob.glob/2`, the `_ARGV_AT` spawn family and `os.system`/`os.startfile`; no arm handles CPython's `os.fork` or `os.forkpty` audit events. Rows are written only by the `atexit` handler (and on `os.exec`), so a forked child leaving through `os._exit` writes no block. `scan_trace_gaps` (:539) raises `untraced child` only when Python spawn rows exceed `blocks - 1`, and a fork adds no spawn row, so the count balances; a forked child that exits normally adds a block and can offset one untraced Python spawn. The module docstring's not-seen list (:16-18) names `a child that is not Python`, which does not cover a forked Python child. The hook is new in this diff (no `TRACE_HOOK` at the base). Not run: this node is Windows and has no fork. Graded medium because the path is latent: a grep for `os.fork\|multiprocessing\|forkpty` over tools/ and skills/ found no Python file, and the head commit records that no leg declares a path set, so no proof row can carry the hole today. | sound | - | new:unseen-read-counts-as-no-read |
| 6 | correctness | tools/run-gates/pass_legs.py@e524fe40:368 | medium | medium | confirmed | Read tools/run-gates/pass_legs.py@e524fe40:362-414. `run_leg` maps `TimeoutExpired` to rc 124 with the partial output, and the rules at :406-413 never distinguish it: a timed-out parent satisfies `child_rc != 0 and parent_rc == 0` being false, and a clean case in which both legs time out leaves `why` empty with zero rows. `run_scope_prove` (:493-500) only prints the exit numbers and writes the proof row when `why` is empty. The docstring's WHAT IT DOES NOT CHECK (:430-432) does not admit this. `run_scope_case` does not exist at the base. Contained: a parent killed before printing the child's rows still fails on `missing`, so only the exit-status rule and the rows after the kill go unchecked, and the real ceilings are 300 to 12720 s. | sound | - | new:timeout-exit-read-as-a-verdict |
| 7 | correctness | tools/run-gates/run-gates.sh@107fa894:3255 | low | low | confirmed | Read tools/run-gates/run-gates.sh@107fa894:3104-3107 and :3250-3259. A row with both a guard and `reads.paths` gets field `!guarded`, and :3255 prints `<leg> is keyed on the whole tree: guarded` for any `!` entry, while :3258 sets the key source to the guard (`_ks_src=$gd_`), so the leg is keyed on its guard's specs. The line is absent at the base. Wording only on stderr; key and verdict are unaffected. | sound | - | new:one-message-printed-for-a-reason-it-misstates |
| 8 | seams | tools/run-gates/run-gates.sh@107fa894:4397 | medium | medium | confirmed | Read tools/run-gates/run-gates.sh. The reuse block writes `$WORK/$i.sampled` and continues with no `.rc` (:4276-4278), and likewise `.aged` (:4265-4267). The scope pass (:4390-4400) tests only `.rc` and `.heldrun` for child and parent, so it writes `scoped` into the sampled child's `.rc`. The post-dispatch block (:5932-5946) takes the `.sampled` branch first, sees `_rc` = `scoped` rather than `0`, runs `runleg "$i" .sample`, prints `nondeterministic` or `cache disagreement` (deleting the cache entry), and :5956 writes the quarantine file. The `scoped` exemption at :5948 sits in the else branch only. The scope pass is new in this diff (the base has no `printf 'scoped'`); the `.sampled` logic was already there. Reachable: scope-proof.txt holds a row for `positional (the citation check alone)` under `tags (the resolver's checks)`; the manifest gives the parent no read class, so push mode (:4246-4248) never reuses it, while the child declares `history` and is eligible for the SAMPLE_PM=2500 draw. No bar verdict moves. One overstatement in the finding: a quarantined child is still scoped whenever its parent executes, so the saving is lost only on bars where the parent is reused. | sound | - | class:invariant-held-on-one-admission-path |
| 9 | seams | tools/run-gates/run-gates.sh@107fa894:6494 | low | low | confirmed | Observed in tools/run-gates/run-gates.sh: `scopeds` appears only at 429, 4771, 4774, 6161 and 6190, and is absent at the base commit, so this diff introduced it. Line 6190 subtracts it from `ran` and 6161 prints it in the stdout note, but the RED writer (6247-6260), the REFUSED writer (6277-6288) and the final writer (6489-6499) write `ran`, `failed`, `skipped`, `held`, `reused` and no scoped count. A scoped child is deliberately kept out of `skips` (comment at 4770-4773), so in the durable verdict record `ran` shrinks with nothing naming why, which is the silent-shrink the comment at 6163-6165 says the other classes are named to prevent. No verdict or stamp reads the missing key, so the effect is confined to the record's legibility. | sound | - | new:result-class-absent-from-the-durable-record |
| 10 | seams | tools/run-gates/pass_legs.py@e524fe40:74 | low | low | confirmed | Observed: tools/run-gates/pass_legs.py@e524fe40:73-74 comments SCOPE_REASONS as 'Closed: the runner prints the word and a reader may match on it', yet tools/run-gates/run-gates.sh@5181a3ce:3128 sets `!no proof was read`, which line 4394 prints as `run-gates: scope — <leg> runs: no proof was read`, a word outside the tuple. PATHS_REASONS (tools/run-gates/py_reads.py@c52743ee:400) carries no 'closed' comment of its own, only the read_path_proofs docstring, so that half of the claim is overstated, but the runner does print `no proof reader` (3105), `guarded` (3107) and `not plain` (3251) after `paths —`, all outside it. A grep over tools/ finds both tuples only at their definitions and docstring mentions, and `keypaths` only at 3231 and 3254 (appended, never read); all three are new in this diff. No behaviour is affected: a stale 'closed' comment and dead plumbing. | sound | policy-value-with-no-route | class:two-answers-to-one-question |
| 11 | verification | tools/run-gates/run-gates.evidence.test.sh@8d8354e2:2283 | high | high | confirmed | Observed in tools/run-gates/run-gates.evidence.test.sh: P4 (line 2271) appends a byte to fx/reader.py and asserts at 2279 that the runner prints `paths — pp is keyed on the whole tree: proof stale`. Nothing runs `--prove-paths` between there and P5 (2283), and P5 runs on the same HEAD, so pp's thirteenth field is `!proof stale`. In run-gates.sh the read loop then leaves `_ks_src` empty (3257-3258) and `keyspecs[pp]` is the empty string. The guard pass at 3772-3775 reads `guards[$i]`; under the regression the arm names (reading `keyspecs[$i]` there) pp's entry is still empty, so pp is still not skipped, while pa's keyspecs (`ga/` plus `fx/a.sh`) still miss a diff of `other` and pa is still skipped. P5 therefore stays green under the break it claims to catch. The product code is correct today and no manifest row declares paths, so the consequence is a vacuous arm that will mislead the next change, not a wrong result shipped now. | sound | - | class:fixture-passes-by-finding-nothing |
| 12 | verification | tools/run-gates/py_reads.py@4ae8e33b:622 | medium | medium | confirmed | Observed: the only end-to-end run of `--prove-paths` in any suite is the PROVEN fixture at tools/run-gates/run-gates.evidence.test.sh@81eb49e1:2236-2240. The selftest in py_reads.py (749-772) feeds hand-built tuples to `scan_trace_gaps` and one string to `derive_spawn_words`, so the trace hook, the block parsing, the exe substitution and `derive_rel` translation (690-704), the `rc != 0` branch and the row removal at 717-718 are executed by no check. A grep finds `--paths-check` and `UNPROVEN` for paths in no test file, and `no proof row` has no arm; `proof stale` is reached only through the runner in P4. The UNPROVEN arms in the evidence suite at 3730-3747 belong to scope-prove, a different verb. The gap is real and new with this diff; its effect is contained because no manifest row declares `paths` (commit e1c28a880). | sound | - | gate:run-gates evidence |
| 13 | verification | tools/run-gates/run-gates.sh@107fa894:3252 | medium | medium | confirmed | Observed: grepping tools/run-gates/run-gates.test.sh and run-gates.evidence.test.sh for `not plain`, `no proof reader`, `no proof row`, `guarded` and `keyed on the whole tree` returns only evidence line 2279 (P4, `proof stale`). The P1-P5 arms (evidence 2212-2289) copy py_reads.py into the scratch and never remove it, never delete the proof row, and never stage a guard beside paths. The unit-3 K1-K8 arms use only `fx/a.sh`-style words, so the `check_plain_guard "${kp[@]:${#gp[@]}}"` dash branch in build_input_keys (run-gates.sh ~3909) has no arm. The only `not plain` test is tools/run-gates/leg_factory.py@718872c3:1138, which is the factory's lint, not the runner's branch at 3252. The `!guarded` detail also holds: line 3107 sets it, line 3255 prints `is keyed on the whole tree: guarded`, while line 3258 keys the leg on its guard. All of these branches were added by this diff. Effect is a coverage gap on fallback branches that fail toward more work, so contained. | instance | - | gate:run-gates evidence |
| 14 | verification | tools/run-gates/pass_legs.py@e524fe40:365 | medium | medium | confirmed | Observed: tools/run-gates/pass_legs.py@e524fe40:364-365 runs `subprocess.run(argv, ..., stdout=PIPE, stderr=STDOUT, timeout=bound)`, and run_scope_prove builds argv as `[bash, "-c", 'exec "$@"', "scope-prove"] + leg argv`. I reproduced the shape on this win32 node in the scratchpad: `subprocess.run(['bash','-c','exec "$@"','leg','bash','-c','sleep 12; echo done'], stdout=PIPE, timeout=2)` raised TimeoutExpired only after 12.0 s, with the child's `done` in e.stdout. So the bound does not hold while a descendant keeps the pipe open, and a truly hung leg blocks `--scope-prove` without limit. The docstring says each leg is `bounded by its row's ceiling`; the ponytail note at line 350 covers only leftover files. No evidence arm stages a ceiling breach (grep for timeout/124 on the scope arms returns nothing). run_scope_case is new in this diff. Graded medium: it is a manually run proving verb, the effect is a hang, and no wrong proof is written. | sound | bounded-through-a-pipe-is-unbounded | class:bounded-through-a-pipe-is-unbounded |
| 15 | verification | tools/run-gates/pass_legs.py@e524fe40:74 | low | low | confirmed | Observed: tools/run-gates/pass_legs.py@e524fe40:73-74 calls SCOPE_REASONS `Closed: the runner prints the word and a reader may match on it`, yet tools/run-gates/run-gates.sh@5181a3ce:3128 sets `!no proof was read`, which the scope pass at 4394 prints as `<child> runs: no proof was read`; that word is not in the tuple. PATHS_REASONS (tools/run-gates/py_reads.py@c52743ee:400) holds two words, while the runner also emits `no proof reader` (3105), `guarded` (3107) and `not plain` (3252), and README:530 lists five. PATHS_REASONS carries no `closed` comment, so that half is weaker, but the SCOPE_REASONS half is a false statement. Neither tuple is referenced outside its definition and a docstring, so nothing ties them to the runner. No effect on behaviour. | sound | route-names-an-output-its-actor-never-emits | class:two-answers-to-one-question |
| 16 | intent | tools/run-gates/run-gates.sh@107fa894:4398 | high | high | confirmed | Observed by reading; no runner was run. The cache block writes `$WORK/$i.sampled` and continues with no `.rc` (tools/run-gates/run-gates.sh@5181a3ce:4276-4278). The scope pass, after both reuse blocks, tests only `.rc` and `.heldrun` on child and parent (4392, 4397) and writes `scoped` to the child's `.rc`; nothing removes `.sampled` (it is referenced only at 4277, 4715 and 5932). The sample block at 5932-5946 enters the `.sampled` arm before the skip-set `case` at 5948 that lists `scoped`, sees `_rc` = `scoped`, not 0, and runs `runleg "$i" .sample`. It then prints `nondeterministic` or `cache disagreement` (erasing the entry) and writes `quarantine.<key>` at 5956. So a child the bar reported as `GATE skip ... (scoped: ...)` is executed after the pool and quarantined until its row changes. The scope pass is new in this diff, and scope-proof.txt holds two proven pairs. Narrow: GATE_REUSE env or push mode, child holding a cached ok and drawn, parent executing. Graded high because the bar prints a false diagnosis and leaves a persistent false quarantine on that narrow path. The fix removes the marker at the write and makes the sample arm skip a non-numeric rc, which closes both the cited path and the general `.sampled` plus non-numeric-rc shape; the proposed probe exercises it. | sound | invariant-held-on-one-admission-path | class:invariant-held-on-one-admission-path |
| 17 | intent | memory/builds/aLoweredFloor/README.md:68 | high | high | confirmed | Observed: specs 3, 5, 6 and 7 all carry `**Status:** CLOSED` and the README's generated index reads `Build status: CLOSED`. `grep -n OWED memory/builds/aLoweredFloor/build/*.md` shows the owed answers standing at the tip: ledger 3-1 (AC4, AC7, AC8 and four more partial lines), 5-2 (AC1, AC5, AC6), 6-1 (AC7, AC8, AC9), 7-1 (AC8, AC9, AC10). Only unit 4 has a later ledger (4-3) observing its owed lines; ledger 7-2 answers AC9 alone, as UNPROVEN, and says the whole output was not kept. `grep -rn seen-red` over the build folder finds one prose mention ('Its seen-red line is the close's to record') and no seen-red line, while the floors were raised 320 to 366 and 505 to 524. memory/HYGIENE.md:930 states 'TWO forms and no third', and line 943 says the gate reads shape only, so a backticked token followed by OWED passes. memory/LIVE.md carries no row for the build (only a dormancy note naming it). All of these records are new in this range (the build folder is absent at the base), so the defect is introduced here. Consequence is a closed status that certifies criteria nobody observed, which misleads the next reader; nothing has landed on main yet per the README's own rule, so I grade it high and not blocker. Not checked: the claim that unit 6's proving output lives only in commit 45cc1f586's message. | sound | rule-stated-with-no-check-that-fails | class:rule-stated-with-no-check-that-fails |
| 18 | intent | memory/builds/aLoweredFloor/README.md:49 | medium | medium | confirmed | Observed: `python tools/run-gates/py_reads.py --paths-check` prints nothing (rc 0), tools/run-gates/paths-proof.txt holds only its comment header, and no row of tools/gate-legs.json carries `paths`. Ledger 7-2 says 'the first population yields 0 proven legs of 14 ... The mechanism is built and off', names the switch as an owner decision on which git forms count as proof, and states the whole output AC9 asks for was not kept and no second run was taken. The README's rule at line 36 ('Fires, or it is open ... its switch and the measurement it waits on are listed under Parked decisions') is not met: Parked decisions lists levers 1 and 2 only, and spec 7 stays CLOSED at rev-1. One part of the claim is overstated: S8 itself says 'A leg that does not prove gets no declaration', so S8 is not strictly unmet by an empty result; the spec's goal sentence and AC9's kept-output clause are what went unmet, and AC10 is vacuous. The core defect, a mechanism that fires for no leg with no Parked entry, stands. It overlaps id=17 only on unit 7's owed AC lines; the missing Parked entry is a separate defect. Effect is contained to records, so medium. | sound | - | new:mechanism-shipped-off-with-no-parked-entry |
| 19 | intent | tools/run-gates/run-gates.evidence.test.sh@8d8354e2:371 | medium | medium | confirmed | Observed: the range's `git diff --stat -- tools/` lists run-gates.evidence.test.sh (+328), run-gates.test.sh (+82) and govkit/selftest.py (+63) and does not list tools/run-gates/selftest-budgets.txt. The diff moves FLOOR_ASSERTIONS 320 to 366 and 505 to 524. The budget rows still read `run-gates evidence 2250 worst of 12 readings 1500s, x1.5`, `run-gates canary 3660 worst of 12 readings 2436s, x1.5`, and the govkit row's last re-pricing is dated 2026-11-23. The added evidence-suite lines include about 18 new bar or proving invocations. No ledger or spec in the build folder mentions the budgets file (grep for 'selftest-budgets' and 'budget row' there returns nothing relevant). This is exactly the recorded class memory/gotchas/budget-row-not-remeasured-after-added-arms.md, and the budgets file's own rows show the convention of re-pricing a row when arms are added. Whether the added cost actually exceeds the x1.5 margin is not established, since the suites were not run; the defect is the unrecorded shrink, with a contained effect (a later timeout on a loaded node), so medium. | sound | budget-row-not-remeasured-after-added-arms | class:budget-row-not-remeasured-after-added-arms |
| 20 | intent | memory/builds/aLoweredFloor/spec/2026-12-02-spec-TOOL-aLoweredFloor-3.md:221 | low | low | confirmed | Observed: memory/builds/aLoweredFloor/spec/2026-12-02-spec-TOOL-aLoweredFloor-3.md:221 reads 'in a scratch repository under `%TEMP%`, outside the worktree', and the file is new in this range. Specs 6 (lines 170, 321) and 7 (line 369) say 'the system temp directory'; grep finds no other `%TEMP%` in the build's specs. The spelling is a cmd.exe form in a spec whose probes are bash fixture bars. The claimed consequence is weak: the token sits in prose naming a location, not in a command, and the spec is CLOSED with its suite already built, so no behaviour changes. Cosmetic wording inconsistency, hence low. | sound | a-cmd-percent-var-in-a-bash-criterion-stays-literal | class:a-cmd-percent-var-in-a-bash-criterion-stays-literal |
