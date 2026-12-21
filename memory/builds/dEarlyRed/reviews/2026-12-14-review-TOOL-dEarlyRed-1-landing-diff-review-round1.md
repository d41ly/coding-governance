**Serves:** diff-review TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7
**Caused-by:** TOOL-dEarlyRed-1

# dEarlyRed — Tier-2 diff review of the cumulative diff landing on main, round 1

*Node `d`, 2026-12-14. An adversarial pass over the whole diff of the seven dEarlyRed units as it lands on main. Five finder lenses ran, then skeptic batches prompted to refute each finding, then this synthesis. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent came from 7 spec documents supplied as `specs`, read beside the range's commit messages. The checklist had 73 items, each assigned to exactly one lens: security 15, correctness 15, seams 15, verification 14, intent 14. By design: none supplied, with no caller byDesign and no block. Every location below is pinned to the file's blob at the reviewed tip `4fb28718`.*

**Range reviewed: `0ce348c940c69bc6a66e81c17397d3941ea3ab1a...4fb2871884abd3219442307544e851dbb2845ff8`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER.
Three items are HIGH, covering four raw findings.
H1: the cached-R path of the attributed bar labels a silent red leg INHERITED where a live R run reads DEAD PROBE.
H2: the new attribution cache under the git common dir is unguarded and unbound, so one planted entry passes a leg as INHERITED.
H3: gate-guard's GR4 arm cannot fail, because its fixture lacks the runner it claims to exclude.
I recommend folding all three HIGHs before the landing.
H1 and M1 share one edit in the cached branch of `derive_attribution`.
The eight MEDIUMs are each a small edit or a missing arm.
The three LOWs can be folded or filed.
Per M8, a fold earns a round 2 over the fold itself.

## Review shape

Intensity full, raw 22, confirmed 19, refuted 3, merged 0, unverified 0 (0 uncertain), precision 0.86.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 7 | 6 | 1 | 0 | 0 | 0 | 0.86 |
| intent | yes | 5 | 3 | 2 | 0 | 0 | 0 | 0.60 |

Adjudicated tally by item: 14 items (0 blocker, 3 high, 8 medium, 3 low).
Adjudicated tally by raw confirmed finding: 19 (0 blocker, 4 high, 10 medium, 5 low).
The tallies differ because four items each hold more than one finding: H1 (4, 8), M1 (5, 9), M7 (14, 19) and L1 (7, 10, 20).
Every confirmed finding binds at its bracketed grade.
Finding 12 binds at medium, the skeptic's re-grade of the finder's high.
Refuted finding 21 is a twin of confirmed finding 15 (same address, same defect), and is flagged beside M8.
Refuted findings 16 and 22 describe defects no confirmed finding holds, so they get no flag.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- 0 contradictory verdicts demoted to unverified.
- 0 orphaned duplicate refutations demoted to unverified.
- 0 duplicate refutations counted as merged confirmations.
- 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 12 judged sound, 2 judged UNSOUND (findings 2 and 15), 5 judged INSTANCE-ONLY (findings 3, 6, 14, 19 and 20), 0 none proposed, 0 NOT JUDGED.
- An unjudged fix would be the finder's proposal and nothing more; none occurred.
- An INSTANCE-ONLY fix cures the cited instance and leaves its class standing, so each such item below carries the skeptic's class-level fix.
- An UNSOUND fix is replaced below by the skeptic's corrected fix.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (finding 12, high to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Refuted findings shown: 3. Same-address pairs shown: 1.
- Dispositions: unclassed is `refuse`; 73 class slugs handed; 234 leg names read from tools/gate-legs.json.

Every count above is zero where it would mark the run incomplete, so this run is complete.

## HIGH

### H1. The cached-R path labels a silent red leg INHERITED, where a live R run reads DEAD PROBE (findings 4, 8)

**Where:** `tools/run-gates/run-gates.sh@40e740f0:5451`, in the cached `fail` branch of `derive_attribution` (lines 5446-5457).

**What is wrong:** the cached branch compares the run-record copies: `$RUNDIR/<i>.out` at L and the cached `<key>.out` from R.
Each copy is written by `write_redacted` from `# run-gates | leg NAME | exit RC` followed by the output (lines 4571, 4588).
So neither copy is ever empty, even when the leg printed nothing.
The branch runs `read_offender_set` and goes straight to `cmp`.
The R-run path refuses with DEAD PROBE when either side normalises to nothing (lines 5505-5510, KF14), and its L side `$WORK/<i>.out` has no header.
The cached branch has neither guard.

**Consequence:** a leg that exits with the same rc and no output at L and at R's cached run gets two identical header-only copies.
`cmp` matches, and the leg reads `INHERITED · inherited 0`.
A live R run of the same leg reads DEAD PROBE, which README's verdict table blocks in every column.
INHERITED passes, and counts toward `land_n` and `ATTR_LANDABLE` under a `verdict.blocks` that passes it.
Two copies of rule 5 disagree, and the cache copy certifies an inheritance it never measured.
It is HIGH because the path is narrow: a silent red leg with a cached fail entry.

**Fix (judged SOUND by the skeptic, both findings):** in the cached `fail` branch, drop the header line from both copies first (`tail -n +2`, as the MIXED counts already do).
Then apply rule 5's two guards before `cmp`: when either body is empty after normalising (`grep -q '[^[:space:]]'`), set `A_WHY` to the R path's "normalises to nothing" wording and leave the verdict DEAD PROBE.
This is the same edit M1 needs, so fold the two together.

**Left-shift gate:** add a 7c sub-case to the `run-gates canary` leg: give the 7c fixture's `branch.sh` no echo, so it exits 1 silently at both A and B, and assert the attributed line reads DEAD PROBE and not INHERITED. See it red against today's code first.

### H2. The attribution cache can be planted to pass an own regression as INHERITED (finding 3)

**Where:** `tools/run-gates/run-gates.sh@40e740f0:5451`, in `derive_attribution` (lines 5430-5457), reading `tools/run-gates/attr_cache.py@04878175`.

**What is wrong:** a cache hit with status `fail` and a `.out` whose normalised bytes match L's sets `A_V=INHERITED`, with no re-run at R.
`attr_cache.py read` checks only that the entry is well-formed and that its `.out` exists; its docstring says it trusts its caller.
The key is public: `sha256('attr-cache v1\n' + row hash + '\n' + entry blob)[:32]`, and both inputs come from the tree.
The store `<common>/gate-attr-cache/` is an ordinary directory no hook guards: `grep -rln gate-attr-cache tools skills .claude` lists only attr_cache.py, README.md and run-gates.sh.

**Consequence:** a session can write `<common>/gate-attr-cache/<R[0:2]>/<R>/<key>` (status fail, rc, run, root, when) and a copy of its own red output as `<key>.out`.
The attributed bar then labels the session's own regression INHERITED, and README's table (`| INHERITED | pass | pass | block |`) lets the land pass.
Before this diff, INHERITED always required a live re-run at R.
The existing `gate-cache/` store is also unguarded and already lets a forged ok entry pass a leg under the reuse modes, so this is a new instance of an existing class.
It is HIGH because only a deliberately forging session reaches it.

**Fix (judged INSTANCE-ONLY by the skeptic; this is the skeptic's class-level fix):** treat every verdict store under the git common dir that can pass a leg (`gate-cache/`, `gate-attr-cache/`, `gate-run/`) as one class.
Have scratch-guard deny agent writes to all of them, as it does for `suite-grants/`.
Have each read bind an entry to the run record that earned it: the entry's status, rc and a digest of its `.out` must match that run's own per-leg row and output, or the read counts a miss.

The finder's proposal cures the cited instance alone: bind each attr-cache entry to an existing run record under `gate-run/` (or store a `.out` digest and cross-check it), and add `gate-attr-cache/` to scratch-guard's deny list.

**Left-shift gate:** add a suite arm to the `run-gates canary` leg: a hand-planted fail entry with no matching run record yields a cache miss and a live R run, not INHERITED. Add a `scratch-guard self-test` arm per store: an agent write to each of the three directories is denied.

### H3. GR4's "the runner at VERIFYING writes nothing" can never fail (finding 11)

**Where:** `tools/unattended/gate-guard.test.sh@3399b868:951`.

**What is wrong:** the grant fixture `$GR` plants only `tools/ka` and `tools/kb` (lines 903-907).
So the GR4 command `bash tools/${RUN_GATES}/run-selftests.sh` names a file that does not exist there.
`writeTouchedSuiteGrants` throws at `fs.statSync(file)` (`tools/unattended/gate-guard.js@4db07e3b:903`) and swallows the error.
Nothing is granted whether or not the `h.what === 'suite'` filter (line 941) or the runner classification (lines 519-520) still exists.

**Consequence:** Spec 4 AC4 says this arm reds when a many-kit runner reaches the grant file, and that property is not checked.
If a change dropped the `suite` filter or stopped tagging `run-selftests.sh` as `runner`, GR4 would still print ok.
The floor comment at line 988 counts GR4's two assertions toward 238.
It is HIGH rather than BLOCKER because the shipped code behaves correctly today; the defect will mislead the next change to the grant arm.

**Fix (judged SOUND by the skeptic):** plant the runner as a real file: add `tools/<RUN_GATES>/run-selftests.sh` carrying the check_suite_grant block, plus a `kit.toml` beside it, and commit both after `GR_BASE` so that kit's diff is non-empty.
Then assert `G` is still absent after the GR4 payload.
Observe it red once by removing the `what === 'suite'` filter in a scratch copy of gate-guard.js.

**Left-shift gate:** the fixed GR4 arm is the gate. Add the class to the `harness arms (fail branches armed or pinned)` reading: an absence assertion whose input path does not exist in the fixture is flagged as vacuous.

## MEDIUM

### M1. The cached comparison includes the exit-code header, so a cache hit and a live R run disagree (findings 5, 9)

**Where:** `tools/run-gates/run-gates.sh@40e740f0:5449-5451`, in the cached branch of `derive_attribution`.

**What is wrong:** both run-record copies begin with `# run-gates | leg NAME | exit RC`, and the cached branch `cmp`s them whole.
The R-run path compares `$WORK/<i>.out` (no header, line 4577) against R's raw output, and never compares the exit codes.
The MIXED counts on the cached branch already strip the header with `tail -n +2` (lines 5458-5460).

**Consequence:** with identical output and different non-zero exits (1 at L, 2 at R), a live R run reads INHERITED and a cache hit reads MIXED.
The MIXED line then reads `inherited n · own 0`, which contradicts itself.
MIXED blocks in two of the three columns, so whether the cache answered decides whether the land is blocked.
The effect is a spurious block, so MEDIUM.

**Fix (judged SOUND by the skeptic, both findings):** drop the header line from both normalised copies (`tail -n +2`) before the `cmp`, so the cached path and the R-run path apply one rule.
Fold this with H1's edit.

**Left-shift gate:** add a 7c sub-case to the `run-gates canary` leg where R exits 2 and L exits 1 with the same output, and assert INHERITED.

### M2. The grant arm grants by basename to any file under a touched kit, so a decoy grants another kit's suite (finding 1)

**Where:** `tools/unattended/gate-guard.js@4db07e3b:909`, in `writeTouchedSuiteGrants` (lines 895-920).

**What is wrong:** a file qualifies when it resolves inside the root, is a regular file, contains the substring `check_suite_grant` (line 904), has a `kit.toml` above it, and that kit is touched in base..HEAD.
Nothing checks that the file is tracked or is the kit's own suite.
The grant line is `path.basename(file)`, and every one of the 41 blocks matches only `check_suite_grant "${0##*/}"`, with no kit or path.

**Consequence:** at VERIFYING with any committed change under `tools/run-gates/`, an agent can create an untracked `tools/run-gates/adopt-roles.test.sh` holding the text `check_suite_grant` and run it.
The hook writes a grant for `adopt-roles.test.sh`, and the untouched roles kit's slow suite then runs for 12 hours without the owner's `slow suites:` line.
The same collision needs no decoy: `selftest.py` is shared by several kits, so a touched kit's `selftest.py` grants every kit's.
Spec 4 §5's "exactly the suites of the touched kits" is false.
The effect is wasted time and compute; nothing is certified, so MEDIUM.

**Fix (judged SOUND by the skeptic):** grant only a file tracked at HEAD (`git ls-files --error-unmatch -- <rel>` beside `checkKitTouched`).
Grant only when no other tracked `*.test.sh` or `*selftest.py` outside the kit shares the basename.
Stronger: require that the kit's base..HEAD diff names this suite or its kit sources.

**Left-shift gate:** add a gate-guard suite arm: an untracked decoy under a touched kit, named like another kit's suite, gets no grant line.

### M3. The grant arm takes its authority from an agent-writable RUN.md (finding 2)

**Where:** `tools/unattended/gate-guard.js@4db07e3b:938`, reading via `resolveRunPhase` (lines 820-833).

**What is wrong:** the arm reads `run-branch`, `phase` and the new `base:` fact from `memory/builds/<slug>/RUN.md` in the work tree.
`checkKitTouched` accepts any 7-40 hex base.
No hook blocks writes to RUN.md: scratch-guard only reads it, and `memory/` is outside ROUTED_PATHS.

**Consequence:** before this diff, only scratch-guard's prompt branch, from the owner's typed line, wrote `<common>/suite-grants/<sid>.tsv`.
Now a session outside any run can write a RUN.md with its own branch, `phase: VERIFYING` and `base: <root commit>`.
Every kit then reads as touched, and every named suite carrying the block is granted.
This bypasses the owner-only grant path; slow suites run without the owner's line, which is contained, so MEDIUM.

**Fix (the finder's fix was judged UNSOUND; this is the skeptic's corrected fix):** read the grant's authority (run branch, phase, base) from driver-owned state outside the work tree, under the git common dir beside the lease.
Make scratch-guard deny agent shell and write-tool writes to that path, as it does for `suite-grants/`.

**Left-shift gate:** add the probe as a gate-guard suite arm: a hand-written RUN.md on a non-run branch gets no grant line. Add the matching `scratch-guard self-test` arm for the new state path.

### M4. The attr cache's staleness guards have no permanent arm (finding 12)

**Where:** `tools/run-gates/attr_cache.py@04878175:74` and the writer guard at `tools/run-gates/run-gates.sh@40e740f0:6442-6443`.

**What is wrong:** these properties are checked only by one-time acceptance commands (Spec 5 AC1-AC4): the key moves when the row hash or the entry script blob changes (`derive_entry_key`, `derive_worktree_blob`), a truncated or malformed entry misses (`parse_entry`), the 30-day prune works (`remove_aged`), and the writer skips a dirty or moved tree (`TREE_CLEAN = yes`, `tree_moved = no`).
Spec 5 §7 arms AC5 alone; the only suite line naming attr_cache.py is the 7c copy line (`tools/run-gates/run-gates.test.sh@cb07b22d:3080`).

**Consequence:** a key that ignores the row hash or blob, or a writer that caches a dirty-tree run, would pass every gate.
A changed leg would then read an old R verdict, and a red the diff caused would read INHERITED.
Nothing is wrong today; the gap is a missing regression check, so MEDIUM (the skeptic's re-grade of the finder's high).

**Fix (judged SOUND by the skeptic):** add an attr_cache arm, or a `--selftest` in the module run by the canary.
Write an entry, then read with a changed `--row` and with the entry script edited, and expect exit 1 for both.
Truncate the entry and expect exit 1.
Backdate a sha dir 31 days, remove the `pruned` stamp, write another sha, and expect the old dir gone.
In run-gates.test.sh, extend 7c: dirty the fixture before the bar at A, then expect the attributed bar to make an R worktree with no ` · 1 from the cache` suffix.
Observe each red by reverting the guarded line.

**Left-shift gate:** those arms, in the `run-gates canary` leg.

### M5. Three new branches of `derive_attribution` and `derive_age` are never exercised (finding 13)

**Where:** `tools/run-gates/run-gates.sh@40e740f0:5442-5464` and `:5640`; arm 7c at `tools/run-gates/run-gates.test.sh@8fe72266:3073`.

**What is wrong:** arm 7c builds one fixture whose cached status is `fail` with byte-identical output.
No arm reaches the cached `ok` branch (OWN, "green at R, cached from run"), the cached MIXED branch with its `tail -n +2`/`comm` counts, or `derive_age` creating the R worktree on demand via `add_attr_worktree` for a cache-answered INHERITED leg under `GATE_INHERITED_RED_MAX_AGE`.

**Consequence:** a wrong MIXED count, a mislabelled cached-ok leg, or an age probe that silently prints "age unproven" would all stay green.
The effect is limited to the bar's attribution and age lines, so MEDIUM.

**Fix (judged SOUND by the skeptic):** add three sub-arms to 7c's fixture.
(a) A leg green at A that reds at B reads `OWN · green at R, cached from run`.
(b) A leg whose B output adds one line to A's cached failing output reads `MIXED · inherited <k> · own 1`.
(c) The INHERITED case under `GATE_INHERITED_RED_MAX_AGE=10` prints an age and makes exactly one R worktree.
Observe each red by stubbing the matching branch.

**Left-shift gate:** those sub-arms, in the `run-gates canary` leg.

### M6. The AC6 ledger proof is blind to the ordering it certifies (finding 18)

**Where:** `tools/run-gates/run-gates.sh@40e740f0:5468`; the ledger line `memory/builds/dEarlyRed/build/2026-12-14-build-TOOL-dEarlyRed-5-1-acceptance-ledger.md:23`.

**What is wrong:** TOOL-dEarlyRed-5 moved the R run's worktree creation into a new helper, `add_attr_worktree` (lines 5539-5546).
`derive_attribution` runs 5388-5534 and now calls the helper at 5468.
The only line holding `add_scratch_worktree` is 5541, inside the helper and outside the function.
The ledger cites "before line 5541 holding add_scratch_worktree" as AC6's bound.

**Consequence:** that bound passes for a cache read placed anywhere after the comparator line (5418), including after the worktree is made at 5468.
So the ledger certifies an order its probe cannot measure.
The current code orders correctly and arm 7c's no-R-worktree check covers the behaviour, so MEDIUM; the record can mislead the next change.

**Fix (judged SOUND by the skeptic):** re-grade AC6 against the `add_attr_worktree` call inside `derive_attribution` (5468), bounded by the function's own closing brace.
Correct the ledger's AC6 line, or record a deviation moving the criterion's anchor from `add_scratch_worktree` to `add_attr_worktree`.

**Left-shift gate:** file the class in the project's bug-class checklist (a-helper-extraction-blinds-a-per-function-rule): a line-order criterion must name its bound inside the function it grades.

### M7. pass_shell.py's spawn-idiom mode, `none` verdict and refusal branches have no arm (findings 14, 19)

**Where:** `tools/run-gates/pass_shell.py@83a1c29b:110-126` (the second try at 110-111, refusals at 117, 119, 126, 164, 171) and `tools/run-gates/pass-legs.sh@8ae614de:388` (the `*) PL_SHELL=refused` catch-all, exit 1 at 451).

**What is wrong:** arm 14h2, the only new arm for TOOL-dEarlyRed-1, stages the shell-role growth plant and the unarmed control.
Its fixture manifest holds no `--spawn-idioms` row, so that mode always reads `unarmed` there.
No case reaches the `tries.append([])` retry, the `none` return, or any refusal: `grep -n 'shell refused' tools/run-gates/run-gates.test.sh` prints nothing.
Spec 1 §2 says the mode is "observed by AC1, AC3, AC4 and AC6", but no arm discharges that.

**Consequence:** removing the retry, a `.test.sh`-only pass reading `none`, or a refusal regressing to exit 0 or to `clean` would red no gate.
The skeptic re-ran the missing-ledger trigger: the scanner exits 2 with "SUPPLIED and does not resolve to a file", so it would reach the :126 branch.
The effect is contained to the pass-time shell scan, so MEDIUM.

**Fix (judged INSTANCE-ONLY by the skeptic on both findings; this merges the skeptic's two class-level fixes):** cover every untested verdict in 14h2.
(1) Add a `--spawn-idioms` row with a fixture registry, touch only a `.test.sh` holding `x=$(printf '%s' y)`, and expect `FINDING shell:` and `shell red` (exercises the second try).
(2) Touch only a non-shell file and expect the NOTE line, `shell none` and exit 0.
(3) Stage every refusal source, each asserting one `pass-legs: FINDING shell refused:` line, `read_pl_key shell` = refused and `PL_RC` = 1: the missing-ledger scanner exit 2 (126), an unresolvable `--base` (164), a manifest that does not read as JSON (171), and a row ceiling a sleeping Python scanner stub overruns (117).
Raise FLOOR_ASSERTIONS by the total.
Observe each red by removing the second try and by mapping exit 2 to clean.

The finders' proposals cure the cited instances alone: 14's adds only the spawn-idiom row and a ceiling refusal; 19's adds only the missing-ledger refusal.

**Left-shift gate:** those arms, in the `run-gates canary` leg. Add the class to the `harness arms (fail branches armed or pinned)` reading for pass_shell.py's `return VERDICT_CODES[...]` sites.

### M8. A layout-dependent skip of arm 14h2 counts toward the floor (finding 15)

**Where:** `tools/run-gates/run-gates.test.sh@8fe72266:4831-4833`.

**What is wrong:** when `resolve_kit_dir` cannot find the gate-lint kit, the else branch prints `canary: 14h2 SKIPPED` and adds `n=$((n+8))` without setting fail.
The suite's earlier counted skips depend on host capability; this one depends on repository layout.
In this repository gate-lint always ships, so a `resolve_kit_dir` regression would hide the arm without failing the floor.

**Consequence:** a skip reads as coverage, which the charter's [gate] rule forbids.
The skip line is announced, so the effect is contained: MEDIUM.

**Twin (refuted, flagged only):** refuted finding 21 cites the same address and the same defect. Its refutation rests on the suite's floor contract at lines 537-542. The flag changes no grade or count.

**Fix (the finder's fix was judged UNSOUND; this is the skeptic's corrected fix):** keep the counted, announced skip only where gate-lint is genuinely not part of the tree.
When `git -C "$ROOT" ls-files --error-unmatch tools/gate-lint/sh_hygiene.py` succeeds (the source repository) and `resolve_kit_dir` still fails, set fail=1 with a message naming the resolution failure.
Observe it red by renaming the kit directory in a scratch copy.

**Left-shift gate:** that fail branch is the gate, in the `run-gates canary` leg.

## LOW

### L1. A crash of pass_shell.py is recorded as `shell red`, not `refused` (findings 7, 10, 20)

**Where:** `tools/run-gates/pass-legs.sh@8ae614de:388`, reading `tools/run-gates/pass_shell.py@83a1c29b`.

**What is wrong:** under `--verdict-exit`, exit 1 means red, and tools/run-gates/pass-legs.sh@8ae614de:388 maps it to `PL_SHELL=red`.
Python also exits 1 on any uncaught exception.
pass_shell.py has no top-level handler, so a failed module-level import of `pass_legs` or `precommit` (lines 48-49), an `os.path.relpath` ValueError across Windows drives, or a FileNotFoundError from the `git` call at :155 all exit 1.
Finding 10's integer-argv path is wrong (`resolve_prefix_token` begins with `str(spelled)`); its other paths stand.

**Consequence:** the record reads `shell TAB red` with no `FINDING shell` line, only a traceback, where the step of Spec 1 §4 that handles a failure to scan calls it `refused`.
The exit is 1 either way (lines 449-451), so only the record word and the report are wrong: LOW.

**Fix (judged SOUND on findings 7 and 10, INSTANCE-ONLY on finding 20; this is the skeptic's class-level fix from finding 20):** move the `--verdict-exit` codes off 1 (for example 10 clean, 11 red, 12 refused, 13 unarmed, 14 none), and map every other code, 1 included, to refused in tools/run-gates/pass-legs.sh@8ae614de:388.
Also wrap main's body to catch Exception and print one `pass-legs: FINDING shell refused: <exception>` line.
A try in main alone cannot catch the module-level ImportError.

The finder's proposal on 20 (a catch-all in main, or codes off 1) cures the cited instance alone.

**Left-shift gate:** a 14h2 sub-case in the `run-gates canary` leg: run with `precommit.py` absent from the fixture and assert the record reads `refused`.

### L2. The pass's REMEDY line tells a shrink to widen the row (finding 6)

**Where:** `tools/run-gates/pass_shell.py@83a1c29b:141`, in `run_scan`.

**What is wrong:** every kept finding gets the same REMEDY line: raise the row through `ratchet.py widen` and file a deviation record for growth.
The scanner's `count fell` finding (tools/gate-lint/sh_hygiene.py@fadd0860:1525, "lower the row to N in this commit") is kept too when a touched shell file shrinks.

**Consequence:** a pass that trims a shell file goes red correctly but is told to widen the row and file a spurious deviation record. Only the advice is wrong: LOW.

**Fix (judged INSTANCE-ONLY by the skeptic; this is the skeptic's class-level fix):** pick the remedy by finding kind in both modes.
A shrink or a drained or gone site (shell-role `count fell`, `unmeasured row`, a spawn-idiom registry line whose measured count is below its declared count, or "scan no longer finds it — delete the row") gets a remedy to lower or delete the row in this commit.
Only growth and undeclared-site findings get the widen remedy.
Alternatively, drop the extra remedy line and rely on the scanner's own.

The finder's proposal (a lower-the-row remedy for `count fell` alone) cures the cited instance alone.

**Left-shift gate:** a 14h2 sub-case in the `run-gates canary` leg: shrink a touched shell file below its row and assert no `widen` text follows the `count fell` finding.

### L3. GR5's label says "twice" but the arm sends the payload once (finding 17)

**Where:** `tools/unattended/gate-guard.test.sh@3399b868:955`.

**What is wrong:** `set_grant_phase VERIFYING` (line 950) wipes `.git/suite-grants`, GR4 writes nothing, and GR5 sends the ka payload exactly once.
So `G` holds one line when the grammar check runs.

**Consequence:** the repeat-grant case (two appends to one session file, both parsing) is never run, though `writeSuiteGrant` (tools/unattended/gate-guard.js@4db07e3b:877-884) appends.
A regression corrupting the file on a second append, such as a missing trailing newline, would not red.
Spec 4 AC5 asks only that each line parse, so the effect is a misleading label and a missing case: LOW.

**Fix (judged SOUND by the skeptic):** send the ka payload twice before the parse, and assert `G` holds two lines that both match `\d+\ts1\tka\.test\.sh`. Otherwise, drop "twice" from the label.

**Left-shift gate:** the doubled payload is the gate, in the gate-guard suite.

## Refuted findings (not counted)

- 16 (selftest-budgets.txt not re-priced): no overrun is shown, and landing arms without a re-price is the tree's ordinary practice. Not a twin.
- 21 (14h2 skip counted toward the floor): twin of confirmed finding 15, flagged under M8.
- 22 (tools/process-monitor/adopt-process-monitor.test.sh@008d5e09:485 counts a different source): the arm counts the merged fragments, which the expectation's `git ls-files` reads. Not a twin.

review-shape kind=diff-review round=1 intensity=full at=synth raw=22 confirmed=19 refuted=3 merged=0 unverified=0 blocker=0 high=4 medium=10 low=5 agents=11 out-tokens=137435 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=4 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/unattended/gate-guard.js@4db07e3b:909 | medium | medium | confirmed | In writeTouchedSuiteGrants (tools/unattended/gate-guard.js@4db07e3b:895-920), a file qualifies when it resolves inside the root, is a regular file, contains the substring 'check_suite_grant', has a kit.toml above it, and that kit is touched in base..HEAD. Nothing checks that the file is tracked, and the grant line written is path.basename(file). The inlined check_suite_grant block matches only `" $_csg_n "` against `${1}` (the suite's own basename) for the session id, with no kit or path. So an untracked decoy under a touched kit, named after an untouched kit's suite, gets a grant that the other suite honours. The same name collision exists with no decoy: `git grep -l check_suite_grant \| basename \| uniq -d` prints selftest.py, so a tracked selftest.py in a touched kit grants every kit's selftest.py. Spec 4 §5 claims the widening is 'exactly the suites of the touched kits', and that is false. The consequence is a slow suite running without the owner's line, which wastes time and compute but certifies nothing, so medium. | sound | invariant-held-on-one-admission-path | class:invariant-held-on-one-admission-path |
| 2 | security | tools/unattended/gate-guard.js@4db07e3b:938 | medium | medium | confirmed | resolveRunPhase (tools/unattended/gate-guard.js@4db07e3b:820-833) takes run-branch, phase and the new base: fact from memory/builds/<slug>/RUN.md in the work tree. checkKitTouched accepts any 7-40 hex base. No hook in tools/hooks or tools/unattended blocks writes to RUN.md: scratch-guard only reads it, and memory/ is outside ROUTED_PATHS. At base 0ce348c9, RUN.md only drove gate-guard's denies, so forging it could not mint a suite-grant line; only scratch-guard's prompt branch wrote suite-grants/. After the diff, a hand-written record (phase VERIFYING, the session's own branch, base set to the root commit) marks every kit as touched, so every named suite with the block gets a grant. This bypasses the owner-only grant path. The consequence is slow suites run without the owner's line, so it is contained: medium. | unsound | invariant-held-on-one-admission-path | class:invariant-held-on-one-admission-path |
| 3 | security | tools/run-gates/run-gates.sh@af5c2183:5451 | high | high | confirmed | In derive_attribution (tools/run-gates/run-gates.sh@af5c2183:5430-5457), a cache hit with status fail and a .out whose normalised bytes match L's sets A_V=INHERITED with no re-run at R. attr_cache.py read checks only that the entry is well-formed and its .out exists; its own docstring says it 'trusts its caller'. The key is derivable from the row hash and the blob. `grep -rln gate-attr-cache tools skills .claude` lists only attr_cache.py, README.md and run-gates.sh, so no hook guards the store. README's verdict table passes INHERITED for landing. So one write under <common>/gate-attr-cache turns an own regression into a passing INHERITED, which the base could not do, since it always re-ran the leg at R. This is mitigated by the existing base gate-cache/ store, which is also unguarded and already lets a forged ok entry pass a leg under the reuse modes. That makes this a new instance of an existing class, reachable only by a deliberately forging session: high. | instance | invariant-held-on-one-admission-path | class:invariant-held-on-one-admission-path |
| 4 | correctness | tools/run-gates/run-gates.sh@af5c2183:5451 | high | high | confirmed | lout is $RUNDIR/$i.out. That file and the cached .out (copied by attr_cache.py from the same run-record files) are both written by write_redacted from $logged = '# run-gates \| leg NAME \| exit RC\n<out>\n' (tools/run-gates/run-gates.sh@af5c2183:4571,4588). The cache fail branch (5446-5457) runs read_offender_set in text mode and goes straight to cmp, with no empty-body guard. The R-run path (5506-5511) refuses with DEAD PROBE when either side normalises to nothing (KF14), and its L side is $WORK/$i.out, which has no header. So a leg that fails silently with the same rc at L and at R's cached run gets two matching header-plus-blank copies. It reads INHERITED, with A_I computed from $WORK/$i.out as 0. A fresh R run would read DEAD PROBE, which the README table blocks in every column, whereas INHERITED passes. The silent-fail path is narrow but certifies an inheritance it never measured: high. | sound | vacuous-any-over-an-empty-input | class:two-answers-to-one-question |
| 5 | correctness | tools/run-gates/run-gates.sh@af5c2183:5449 | medium | medium | confirmed | The header line in both run-record copies carries 'exit RC' (tools/run-gates/run-gates.sh@af5c2183:4571). The cache path cmp's the full normalised copies including that header (5450-5451). Its MIXED counts already strip it with tail -n +2 (5458-5460), and the in-code comment says the header names the exit. The R-run path compares $WORK/$i.out with R's raw output, neither of which has a header (5497-5498, 5514). So identical bodies with different non-zero exits read MIXED from the cache and INHERITED from a live R run. MIXED is the stricter verdict, which blocks in two of the three columns, so the effect is a spurious block: medium. | sound | - | class:two-answers-to-one-question |
| 6 | correctness | tools/run-gates/pass_shell.py@83a1c29b:141 | low | low | confirmed | pass_shell.py is new in this diff. Its run_scan (line 141) adds the same REMEDY line after every kept finding, and that line says to raise the row with `ratchet.py widen` and calls growth a deviation record. The scanner keeps tools/gate-lint/sh_hygiene.py@fadd0860:1525's `count fell` finding (`lower the row to N in this commit`), since that finding starts with a touched path, so a shrink is followed by a widen remedy that contradicts the scanner's own words. The pass still goes red correctly, so only the advice is wrong. | instance | - | new:remedy-text-ignores-the-finding-kind |
| 7 | correctness | tools/run-gates/pass-legs.sh@8ae614de:388 | low | low | confirmed | tools/run-gates/pass-legs.sh@8ae614de:388 maps exit 1 to PL_SHELL=red. pass_shell.py imports pass_legs and precommit at module top and catches only OSError and TimeoutExpired, so any other exception, including a failed import, becomes a Python traceback with exit 1 and is recorded as `shell red` with no FINDING line. Lines 449-451 exit 1 for red and for refused alike, so only the record's word is wrong. | sound | - | new:crash-exit-code-collides-with-a-verdict-code |
| 8 | seams | tools/run-gates/run-gates.sh@af5c2183:5451 | high | high | confirmed | tools/run-gates/run-gates.sh@af5c2183:4571 builds `# run-gates \| leg NAME \| exit RC` + output, and write_redacted writes that to $RUNDIR/$i.out. attr_cache.py stores that copy as <key>.out for a failed leg (writes are gated on a clean tree, not a green bar). In the cached branch (about 5446-5456), read_offender_set only applies sed, so lset and rset always hold the header. When a leg exits with the same rc and prints nothing at both L and R, the two files are byte-identical, cmp succeeds, and the leg gets A_V=INHERITED with A_I=0. The R-run path for the same leg stops at the 'normalises to nothing' guards (about 5505-5510) and keeps the default DEAD PROBE. That gives a wrong verdict on a narrow path: a silent red leg with a cached fail entry. | sound | - | class:two-answers-to-one-question |
| 9 | seams | tools/run-gates/run-gates.sh@af5c2183:5451 | medium | medium | confirmed | On the cached branch, cmp compares the two run-record copies, and each copy's first line contains `exit RC`. The R-run path compares $WORK/$i.out, written by printf '%s\n' "$out" with no header, against R's raw output, and never compares rc_r to rc. So identical output with different non-zero exits is INHERITED when uncached and MIXED when cached. The MIXED counts then strip the header with tail -n +2, which gives inherited n and own 0. The verdict therefore depends on whether the cache answered, and the effect is a spurious block. | sound | - | class:two-answers-to-one-question |
| 10 | seams | tools/run-gates/pass-legs.sh@8ae614de:388 | low | low | confirmed | duplicate of id=7. It is the same exit-1 collision at tools/run-gates/pass-legs.sh@8ae614de:388. One of its named paths is wrong: precommit.resolve_prefix_token begins with `spelled = str(spelled)`, so an integer argv element does not crash run_scan. The os.path.relpath ValueError across drives, and the import and other uncaught exceptions, still reach exit 1 and are recorded as `red`. | sound | - | new:crash-exit-code-collides-with-a-verdict-code |
| 11 | verification | tools/unattended/gate-guard.test.sh@3399b868:951 | high | high | confirmed | I checked this one and it holds. The $GR fixture at tools/unattended/gate-guard.test.sh@3399b868:903-907 plants only tools/ka and tools/kb, so the GR4 command `bash tools/${RUN_GATES}/run-selftests.sh` points at a file that does not exist. In writeTouchedSuiteGrants (tools/unattended/gate-guard.js@4db07e3b:903), `fs.statSync(file)` throws on that path and the catch swallows it, so nothing is granted whether or not the `h.what === 'suite'` filter (line 941) or the runner classification (lines 519-520) still exists. The absence check after GR4 therefore cannot fail. GR4 came in with this diff (dEarlyRed-4), and the floor comment counts its exit. This is a test that certifies a property it never checks, which will mislead the next change to the grant arm. It is graded high rather than blocker because the shipped code currently behaves correctly. | sound | - | class:fixture-passes-by-finding-nothing |
| 12 | verification | tools/run-gates/attr_cache.py@04878175:74 | high | medium | confirmed | I checked this one and it holds. Across tools/, the only suite that mentions attr_cache.py is tools/run-gates/run-gates.test.sh@cb07b22d:3080, and that is the 7c copy line. Spec 5 §7 adds one arm, and it covers AC5 only. AC1-AC4 (key movement, truncated entry, prune) are one-time acceptance commands. No arm dirties the tree to test the writer guard at tools/run-gates/run-gates.sh@af5c2183:6442-6443 (`TREE_CLEAN = yes`, `tree_moved = no`). If the key derivation or the writer guard regressed, every gate would stay green and stale verdicts could be read as INHERITED. Nothing is wrong today, though, and the effect is a missing regression check, so it is medium. | sound | - | class:rule-stated-with-no-check-that-fails |
| 13 | verification | tools/run-gates/run-gates.sh@af5c2183:5442 | medium | medium | confirmed | I checked this one and it holds. Arm 7c (run-gates.test.sh, the 7c block) builds a single fixture whose cached status is `fail`, with byte-identical output. It asserts only the INHERITED label, the run name, the ` · 1 from the cache` summary and the absence of 'R worktree'. No arm reaches the cached `ok` branch (run-gates.sh around 5442, OWN 'green at R, cached from run') or the cached MIXED branch with its `tail -n +2`/`comm` counts. No arm combines the cache with GATE_INHERITED_RED_MAX_AGE either. These branches are new in this diff, and their effect is limited to the attribution lines. | sound | - | new:changed-branch-with-no-arm |
| 14 | verification | tools/run-gates/pass_shell.py@83a1c29b:110 | medium | medium | confirmed | I checked this one and it holds. The 14h2 fixture manifest adds only the `--shell-role` portability row. Searching run-gates.test.sh finds no `--spawn-idioms` row and no case that ends `refused`. As a result, pass_shell.py's `tries.append([])` retry (lines 110-111), its `none` return, and tools/run-gates/pass-legs.sh@8ae614de:388's mapping of exit 2 and other codes to `refused` (exit 1 at line 451) are never executed by a gate. All of that is new in this diff. The effect is limited to the pass's advisory shell scan. | instance | - | class:observed-by-claim-no-arm-discharges |
| 15 | verification | tools/run-gates/run-gates.test.sh@cb07b22d:4833 | medium | medium | confirmed | I checked this one and it holds. At tools/run-gates/run-gates.test.sh@cb07b22d:4831-4833 the else branch prints `canary: 14h2 SKIPPED` and does `n=$((n+8))` without setting fail, so a skipped 14h2 still counts toward the floor. AGENTS.md:98's [gate] rule says never to read a skip as coverage. The skip is a new instance in this diff. Unlike the suite's earlier counted skips, which depend on host capability (e.g. line 2337), this one depends on the repository layout. In this repository gate-lint always ships, so a resolve_kit_dir regression would hide the arm without failing the floor. The effect is contained because the skip line is announced. | unsound | - | new:layout-dependent-skip-counted-toward-the-floor |
| 16 | verification | tools/run-gates/selftest-budgets.txt:171 | medium | - | refuted | It is true that tools/run-gates/selftest-budgets.txt is absent from the diff. The claimed consequence is not established, and the precedent the finding relies on is contradicted by the tree. In unattended.test.sh, the FLOOR_SHARD_8 history shows TOOL-dFreeFlow-3 (+23), TOOL-dFreeFlow-14 (+5) and TOOL-dTotalRecall-115 (+5) adding region-8 assertions. The shard-8 budget row carries no dFreeFlow or dTotalRecall entry; grep finds 1 match in the whole file, and it is not in that row. So 'every earlier region-8 addition being priced in' is false, and arms landing without a re-price is the tree's ordinary practice. The additions are also small against the ceilings. Spec 5 prices 7c as 'two bars over a one-leg fixture, seconds' against the canary's 3660 s. The replay fixture is 8 assertions against shard 8's 6877 s. The gate-guard row (:171) is self-declared as an estimate that 'the main loop's first VERIFYING reading is the one this row is re-derived from'. No reading shows any of these rows being exceeded. I could not establish an overrun, and the finder graded this medium, so it is refuted. | sound | - | - |
| 17 | verification | tools/unattended/gate-guard.test.sh@3399b868:955 | low | low | confirmed | Confirmed at gate-guard.test.sh@3399b868. Line 950 `set_grant_phase VERIFYING` runs `rm -rf .git/suite-grants`. GR4's two run_grant calls write nothing, and the suite asserts that the directory stays absent. GR5 then sends the ka payload exactly once (line 955), so G holds one line when the python grammar check runs. GR1's earlier grant was wiped by the set_grant_phase calls that follow it. writeSuiteGrant (tools/unattended/gate-guard.js@4db07e3b:877-884) appends, so a second append to the same session file is a real path, and this arm never exercises it, despite the label 'twice'. Spec 4 AC5 itself only asks that each line of G parse after AC1, so the effect is limited to a misleading label and a missing repeat case. | sound | - | new:arm-label-claims-a-case-it-never-runs |
| 18 | intent | tools/run-gates/run-gates.sh@af5c2183:5468 | medium | medium | confirmed | Observed at run-gates.sh@4fb28718. derive_attribution opens at 5388 and closes at 5534. The single 'attr_cache.py read' hit is at 5431, after the comparator line at 5418. The R run now calls add_attr_worktree at 5468, and the only line holding add_scratch_worktree is 5541, inside the new helper add_attr_worktree (5539-5546), outside derive_attribution. At base 0ce348c9, add_scratch_worktree sat at 5419 inside the function, so this diff moved the anchor. The ledger's AC6 line cites 'before line 5541 holding add_scratch_worktree' as the bound. That bound would pass for a read placed anywhere after 5418 within the function, including after the worktree is made at 5468. The current code orders correctly, and arm 7c's no-R-worktree check covers the behaviour. The defect is a certification record whose cited evidence cannot detect the violation it claims to rule out, and it can mislead the next change. | sound | a-helper-extraction-blinds-a-per-function-rule | class:a-helper-extraction-blinds-a-per-function-rule |
| 19 | intent | tools/run-gates/pass_shell.py@83a1c29b:126 | medium | medium | confirmed | `grep -n 'shell refused' tools/run-gates/run-gates.test.sh` finds nothing. Arm 14h2 (tools/run-gates/run-gates.test.sh@cb07b22d:4797-4833) stages only the red growth case and the module-absent unarmed control. Spec 1's ACs (AC1-AC8) also stage no refusal. AC6 is the unarmed no-row case, and the spec's one new arm covers AC2 only. So none of these is exercised by any gate or AC: the refusal returns at tools/run-gates/pass_shell.py@83a1c29b:117, 119, 126, 164 and 171, tools/run-gates/pass-legs.sh@8ae614de:388's catch-all mapping to refused, and the exit 1 at :451. I re-ran the proposed trigger: `sh_hygiene.py --shell-role fx/missing.txt ...` exits 2 with 'no ledger at ... SUPPLIED and does not resolve to a file' and no 'graded NOTHING', so it would reach the :126 branch. A regression there would ship silently. The effect is contained to the pass-time scan's refusal path. | instance | refusal-branch-with-no-arm | class:refusal-branch-with-no-arm |
| 20 | intent | tools/run-gates/pass-legs.sh@8ae614de:388 | low | low | confirmed | pass_shell.py has no top-level exception handler. Two things can escape. One is the module-level imports at :48-49 (pass_legs, precommit.resolve_prefix_token). The other is anything uncaught in main, for example FileNotFoundError from subprocess.run(['git',...]) at :155, which catches nothing. Either exits with Python's code 1. Under --verdict-exit, 1 is 'red', and tools/run-gates/pass-legs.sh@8ae614de:388 maps it to PL_SHELL=red. The record then reads shell TAB red with no FINDING line, where spec 1 §4 step 5 and §5 treat a failure to scan as refused. Exit 1 at :451 is the same for red and refused, so only the record word and the report are wrong. The path is narrow and the effect is contained. | instance | - | new:crash-exit-code-collides-with-a-verdict-code |
| 21 | intent | tools/run-gates/run-gates.test.sh@cb07b22d:4833 | low | - | refuted | The description of the code is accurate. At tools/run-gates/run-gates.test.sh@cb07b22d:4832-4834 the else branch prints 'canary: 14h2 SKIPPED' and runs n=$((n+8)), and line 4967 checks the floor only as n >= FLOOR_ASSERTIONS. It is still not a defect, because this suite defines its floor contract explicitly at lines 537-542: 'FLOOR_ASSERTIONS grades whether this SUITE still carries its arms, not whether this BOX could run them, and the SKIP below is what reports the host.' That comment also says skip-branch increments are kept on purpose, so that a missing host dependency does not red an adopter's bar. The floor comment at lines 384-385 records 14h2's eight as 'counted where no scanner sits beside the kit too', so this is the documented design. The skip announces itself, the same way base arm 14j does (base line 4807-4808). The floor never claimed to certify that the arm ran, so the skip is not read as coverage and the floor does not certify something it does not check. In this repo gate-lint always resolves beside run-gates, so the arm does run here. | unsound | - | - |
| 22 | intent | tools/process-monitor/adopt-process-monitor.test.sh@008d5e09:485 | low | - | refuted | The finding cites the wrong code. The arm at tools/process-monitor/adopt-process-monitor.test.sh@008d5e09:485 does not exercise the adopter's per-event counter (tools/process-monitor/adopt-process-monitor.sh@2b75151a:362-368). It runs grep -c 'procmon-hook' over the repo's real .claude/settings.json, and that wiring is produced by merging the kit's fragments. So the source behind what the arm counts is the set of tracked fragments, and spec 3 §4 explicitly lists 'a git ls-files count for a tree population' as an allowed reader. Both tracked fragments (procmon-hook.fragment.json and procmon-session.fragment.json) carry marker/hook_path procmon-hook.js, and the expectation (2) agrees with the tree. The claimed false red needs a hypothetical future fragment that wires a different script. Nothing in the tree reaches that case, so for a low-graded finding it is not established as a reachable defect. | sound | - | - |
