**Serves:** diff-review TOOL-dWellOiledMachine-994 TOOL-dWellOiledMachine-995 TOOL-dWellOiledMachine-996 TOOL-dWellOiledMachine-997 TOOL-dWellOiledMachine-998
**Caused-by:** TOOL-dWellOiledMachine-994

# Closing diff review, round 2: dWellOiledMachine, the Runtime build of the dClosedLoop chain

Tier-2 · 2026-12-19 · on `branch/compassionate-antonelli-90535c` · adversarial fan through `tier2-review.js`: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds the five units built after round 1. Units 994 to 997 fix round 1's seven confirmed findings, and unit 998 clears the reds of the `python reads` leg. The records commits beside them are in the range too. Every line ref in the items below is pinned to its blob at the reviewed sha `1304074e`.

**Reviewed range:** `710b9f0c07a0fea8b280610990695fada874dd51...1304074ed1c28ba64e0527aa684644ce9b2d4e42`. **ROUND 2.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or a high. Two items are MEDIUM and four are LOW, one confirmed finding per item. All six sit in or beside a round 1 fix: one guard is still short of the kits its fixture reaches, two refusals have no arm, one fixture loop can stop early, one budget row is stale and one sentence in a spec is false. No item shows shipped runtime behaviour that is wrong today.

Many acceptance criteria of the five units are owed to the close, because a build pass runs no gate and no suite. This verdict does not stand in for those runs.

## Review shape

Intensity **full** · raw **9** · confirmed **6** · refuted **3** · merged **0** · unverified **0** (0 uncertain) · precision **0.67**.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| seams | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| verification | yes | 5 | 4 | 1 | 0 | 0 | 0 | 0.80 |
| intent | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 6 items, 0 BLOCKER, 0 HIGH, 2 MEDIUM, 4 LOW.
Adjudicated tally by raw confirmed finding: 6 findings, 0 blocker, 0 high, 2 medium (ids 5, 6), 4 low (ids 2, 7, 8, 9).
No item merges findings, so the two tallies agree. Every finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 5 judged sound, 0 judged UNSOUND, 1 judged INSTANCE-ONLY (id 5), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 7, medium to low).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: 6 spec documents supplied as `specs`, beside the range's commit messages.
- Checklist: 54 items acquired by the harness from `--for-diff 710b9f0c07a0fea8b280610990695fada874dd51..1304074ed1c28ba64e0527aa684644ce9b2d4e42`, each assigned to exactly one of 5 lenses: security 11, correctness 11, seams 11, verification 11, intent 10.
- By design: the caller's byDesign.
- Refuted findings shown: 3. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 54 class slugs and 250 leg names were handed.

No lens or skeptic batch died and no finding is outstanding, so this run is complete.

## Round 1's findings, as this round leaves them

This table reads the confirmed findings against round 1's items. A row with no item means no confirmed finding of this round stands against that fix; it does not mean the criteria owed to the close were observed.

| round 1 | fixed by | state at `1304074e` |
|---|---|---|
| H1, PowerShell allowance | 994 | The shipped operator set is right. Its brace half has no regression arm: M2 below. |
| H2, fixtures no leg ran | 995 | Seven legs and a conformance arm were added. The door fixture's new loop can stop early: L1 below. |
| H3, four short guards | 996 | The import closure is covered on all four. The bindings guard still omits three kits its fixture runs or reads: M1 below. |
| M1, build branch started at HEAD | 997 | Both refusals are right. One of the two has no arm: L3 below. The new plants left a budget row stale: L2 below. |
| M2, goal ask never closed | 997 | The ask derives CLOSED. The sentence the fix rests on is false: L4 below. |
| L1, sweep reaps `_build` | 997 | No finding against the code. Its plant `build-sweep` is one of the two the stale budget row leaves out: L2 below. |
| L2, retired name in a comment | 997 | No finding. |

## MEDIUM

### M1 · The bindings leg's guard omits three sibling kits its fixture reaches (id 5)

**Where:** `tools/runtime/kit.toml@0aad0ae1:240`, the `runtime bindings fixtures` guard, rendered at `tools/gate-legs.json@5b4cadf4:1877`.

**What is wrong:** unit 996 rewrote this row as part of the fix for round 1's H3. The comment it added says the guards name each sibling kit the leg reaches. This guard holds files of the runtime kit only, and the fixture reaches three others:

- **memory-tree:** `run_fixture_shell` sets `GOV_DOOR_SCRIPT` to that kit's `gov_record.py` (`tools/runtime/bindings.py@7dd45735:774`), and `bindings.sh` runs it as the record door.
- **playbook:** `read_key_table` opens that kit's `edges.toml` (`tools/runtime/bindings.py@7dd45735:224`).
- **policy:** `bindings.sh` runs that kit's `policy-shim.sh get trace.identity` on every binding write (`tools/runtime/bindings.sh@26000158:949`). The finding did not name this one; the skeptic found it.

The omission dates from the base, but the H3 fix and its comment claim to have closed it.

**Consequence:** an edit to one of those three kits can break binding writes while a scoped bar skips this leg or reuses its stale green. `py_reads.py --guards` stays clean, because it walks Python imports and reads no subprocess target. The effect is contained: `runtime selftest --modules` runs the same plants, and its guard names all three kits. Binding grade medium.

**Fix (the finder's fix was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** add `"{prefix}/memory-tree/"`, `"{prefix}/playbook/"` and `"{prefix}/policy/"` to the guard in `tools/runtime/kit.toml`, then re-render `tools/gate-legs.json` with `leg_factory.py --write`. Any check added for the class must read the `resolve_kit_dir` homes in the shell files a fixture runs (`bindings.sh`, `session-binding.sh`) as well as those in its Python modules. The finder's proposal adds the memory-tree and playbook entries alone, so it cures the cited instance and misses the policy kit.

**Left-shift gate:** extend `py_reads.py --guards` to report a literal `resolve_kit_dir` home that a guarded leg's Python or shell files name and its guard does not cover. Skeptics' probes found other guarded legs that already hold such a gap, so that check would red on arrival and needs those rows widened or listed first. Until it exists, the class entry is the check. Disposition `class:held-suite-guard-misses-a-sibling-kit`.

### M2 · No arm tests the brace half of the PowerShell operator set (id 6)

**Where:** `tools/runtime/act_binding.py@cdd3b959:766`, the probe tuple in `run_plant_shell`, and the matching loop at `tools/runtime/dispatch.test.sh@c326a51d:132`. The set itself is `POWERSHELL_COMPOUND_RE` at `tools/runtime/dispatch.js@51babd27:61`.

**What is wrong:** unit 994 added `(`, `)`, `{` and `}` to the characters that refuse a PowerShell prefix allowance. The only PowerShell refusal probes are `git log (Remove-Item x)` and `git log @(iex x)`, and both contain `(`. With `{}` removed from the set, both are still refused and every committed arm passes. The script-block case was checked once by hand, in unit 994's AC2.

**Consequence:** a later edit that drops the braces would let `PowerShell(git log:*)` approve `git log {Remove-Item x}` with no person asked, and no gate would red. The shipped set is correct today and no preset ships an allowance, so the effect is contained. Binding grade medium.

**Fix (judged SOUND by the skeptic):** add `("PowerShell", "git log {Remove-Item x}")` to the probe tuple in `run_plant_shell`, and the same string to the loop in `dispatch.test.sh`.

**Left-shift gate:** the new row in `run_plant_shell` is the gate, run by the `runtime selftest` leg. Stage the break by removing `{}` from the set, and watch that row alone fail. The class entry already asks for a refused case per construct that runs a command inside an argument. Disposition `class:prefix-allowance-guard-speaks-one-shell`.

## LOW

### L1 · One raising case ends the whole door fixture run (id 2)

**Where:** `tools/memory-tree/door_fixture.py@a9c8ca33:944`, the run-every-case loop in `main`.

**What is wrong:** unit 995 made a bare run walk every case. The loop catches only `OSError`, `LookupError` and `subprocess.SubprocessError`. `check_namespace_coverage` (`tools/memory-tree/door_fixture.py@a9c8ca33:711`) and the `unwired` case (`tools/memory-tree/door_fixture.py@a9c8ca33:794`) call `text.index`, which raises `ValueError` when a kit's copy of the `gov_ref_sh` block is absent. `ValueError` is not a `LookupError`. The six sibling runtime fixtures catch `Exception` per case, for example at `tools/runtime/graph_fixture.py@126d2115:292`.

**Consequence:** one such fault ends the `record door fixtures` leg in a traceback. Later cases do not run, and the promised `<n> case(s) · <m> missed` line never prints. The leg still exits non-zero, so nothing passes falsely and only diagnostics are lost. Binding grade low.

**Fix (judged SOUND by the skeptic):** catch `Exception` in the loop, as the siblings do. The case is then printed as `raised <type>`, counted MISSED, and the loop goes on. `check_case` already removes its world in a `finally` block.

**Left-shift gate:** an arm that plants a kit copy without the `# >>> gov_ref_sh` marker, and asserts that the cases after `unwired` still print and the count line appears. Record the class too: a run-all loop catches every exception per case. Disposition `new:one-raising-case-ends-the-whole-run`.

### L2 · The workspace leg's budget row still prices six plants (id 7)

**Where:** `tools/run-gates/selftest-budgets.txt@f734c5a2:149`, beside `PLANTS` at `tools/runtime/workspace.py@90a892b7:739`.

**What is wrong:** unit 997 added the plants `remote` and `build-sweep`, so the leg runs eight. The row still reads a budget of 83 s, from six plants read at 55.3 s. The unit's ledger records this as a deviation and times the new plants at about 3 s and 6 s. The row carries no MEASUREMENT OWED mark, and nothing grades it.

**Consequence:** the expected run is about 64 s, so the file's x1.5 rule gives about 97 s against the 83 s written. The thinner margin can give a false OVER BUDGET red on a loaded node, and the note is wrong. The finder's claim that the budget cuts the suite as a timeout does not hold: the serial runner compares the time after the suite ends. The skeptic re-graded it from medium to low for that reason, and low is the binding grade.

**Fix (judged SOUND by the skeptic):** set the row to at least 97, change "six plants" to eight, and mark it MEASUREMENT OWED so the close's reading replaces it. That stays under the leg's 180 s ceiling.

**Left-shift gate:** `check_plant_tokens` in `run-selftests.sh` already compares a row's `plants=` token with its module, for loop-kit rows only. Extend it to any row whose leg runs a module with a `PLANTS` table, and give this row the token. Disposition `class:budget-row-not-remeasured-after-added-arms`.

### L3 · The second build-branch refusal runs in no fixture (id 8)

**Where:** `tools/runtime/workspace.py@90a892b7:223`, in `resolve_build_branch`.

**What is wrong:** when the remote ladder names a default branch that resolves neither on the remote nor locally, the code refuses with `neither refs/remotes/<remote>/<branch> nor refs/heads/<branch> names a commit`. Spec 997's S1 gives the start refusal to AC1, and its section 4 lists two reasons for it. The `remote` plant reaches only the first, the unset branch. No fixture sets `GOV_DEFAULT_BRANCH` to a name that does not exist, which is the ordinary way to reach the second.

**Consequence:** a change specific to the named-branch case would pass unseen, and a start from HEAD there is round 1's M1 again. The behaviour is correct today: a scratch clone with `GOV_DEFAULT_BRANCH=nosuch` was refused and held no build branch. Both cases share one `raise`, so a plain return to the HEAD fallback still fails the plant. Binding grade low.

**Fix (judged SOUND by the skeptic):** in `run_plant_remote`, call `resolve_build_branch` once more in the `headless` clone with `GOV_DEFAULT_BRANCH` set to a missing branch. Assert that the refusal contains `neither refs/remotes/origin/` and that no build branch was made. Remove the variable again after that call, because the later calls and plants read it too.

**Left-shift gate:** that call is the gate, in the `runtime workspace fixtures` leg. Stage the break by making the raise conditional on `not branch`, and watch the plant fail. Disposition `class:observed-by-claim-no-arm-discharges`.

### L4 · Spec 997 says it is last in build order, and unit 998 came after it (id 9)

**Where:** `memory/builds/dWellOiledMachine/spec/2026-12-19-spec-TOOL-dWellOiledMachine-997.md@3a31a90e:30`.

**What is wrong:** the fix for round 1's M2 rests on the sentence "this unit is last in build order, so its header carries `closes TOOL-dWellOiledMachine-62`". Unit 998 shares order 90 and was built later, and its header carries `advances` (`memory/builds/dWellOiledMachine/spec/2026-12-19-spec-TOOL-dWellOiledMachine-998.md@35925cf8:3`). Commit `70737e988` adopted 998 and wrote spec 997's rev-3 together, and left the sentence as it was.

**Consequence:** ask 62's acceptance (`memory/builds/dWellOiledMachine/BACKLOG.md@4eeef63a:5`) wants the last unit's header to carry `closes`, and read literally that is unmet. The ask also derived CLOSED while 998 was still INPROGRESS. The effect is on the records only: every unit is CLOSED now, and the ask reads CLOSED by 997. Binding grade low.

**Fix (judged SOUND by the skeptic):** record the correction in the close's record and leave the CLOSED spec 997 unedited. State that 998 was adopted after 997 was specced as last, that 997's `closes` link carries ask 62, and that 998 went CLOSED at `1304074ed`. If a header edit on a closed spec is admitted, change spec 998's `advances` to `closes` instead, and note that the grep in unit 997's AC4 would then list two specs. Either way, observe the ask with `python tools/memory-tree/gen_build_index.py --asks TOOL-dWellOiledMachine-62 --tsv`.

**Left-shift gate:** a records check that an ask whose acceptance wants the last unit's `closes` is not read CLOSED while a roster unit of the same build is open. Where that is too narrow to build, the class entry is the check at each adoption of a unit. Disposition `class:amendment-leaves-its-other-half-standing`.

## Refuted findings beside a confirmed one

Ids 1, 3 and 4 were refuted as pre-existing. They describe the `runtime selftest` guard, and M1 describes the `runtime bindings fixtures` guard. Those are different rows with different missing kits, so none is a twin of id 5 and no flag is raised.

review-shape kind=diff-review round=2 intensity=full at=synth raw=9 confirmed=6 refuted=3 merged=0 unverified=0 blocker=0 high=0 medium=2 low=4 agents=11 out-tokens=80334 trigger=owed shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=3 count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/govkit/registry.toml@d34824da:2999 | medium | medium | refuted | PRE-EXISTING. The gap is real: selftest.py lines 427, 969, 1906 and 1970 resolve and run or copy the unattended kit, line 1672 copies .githooks/pre-push, and the guard names neither. At the base 710b9f0c0 the row's guard was only ["{prefix}/runtime/", "{prefix}/policy/"], and the base selftest.py holds the same five reads at the same line numbers. So the omission stands unchanged from the base. The range only added six directories to the guard and made nothing newly reachable. Unit 998 S4 scoped itself to the import closure, and py_reads prints on every run that it does not read a module reached through a subprocess. Prior finding H3 covered four other legs, not this one, so this is not an incomplete fix of H3. Fix: the two entries cure this row. The class is a kit reached only through a subprocess or a copy, and it stays invisible to the guard arm for every other leg. | instance | held-suite-guard-misses-a-sibling-kit | - |
| 2 | correctness | tools/memory-tree/door_fixture.py@a9c8ca33:944 | low | low | confirmed | The run-every-case loop is new in this range: the base printed the case names and exited 2 when no --case was given. The loop at tools/memory-tree/door_fixture.py@a9c8ca33:944 catches only OSError, LookupError and subprocess.SubprocessError. ValueError is not a LookupError (issubclass printed False), and check_namespace_coverage (lines 711-713) and the unwired case (line 794) both call str.index, which raises ValueError when a marker is absent. That exception would leave main, skip every later case and never print the count line that the new docstring line and spec 995 promise. The narrow except tuple predates the range, but it could not cut off later cases until the loop existed. The other six fixtures run by the new legs (graph, lifecycle, limits, owner, progress, waits) catch Exception per case. The leg still exits non-zero, so there is no false pass and only diagnostics are lost. Fix: one catch site covers every case, the exception is still counted as missed and named, and check_case already removes its world in a finally block. | sound | - | new:one-raising-case-ends-the-whole-run |
| 3 | seams | tools/govkit/registry.toml@d34824da:2999 | medium | - | refuted | PRE-EXISTING, so out of scope for this fold review. The facts are true: the head guard omits `{prefix}/unattended/`, and tools/runtime/selftest.py resolves that kit at lines 427, 969, 1906 and 1970, running its `unattended.sh`. But at base 710b9f0c0 the same row's guard was only `["{prefix}/runtime/", "{prefix}/policy/"]`, in both tools/govkit/registry.toml@d34824da:2992 and the rendered gate-legs.json. The base selftest.py has the same four `resolve_kit_dir("unattended", ...)` calls at the same lines, and the range's diff of that file is empty. So an edit to tools/unattended/ alone missed this guard at base exactly as it does now. Unit 998 only added six directories; it removed no coverage and made no new path reachable. It is also not a leftover of H3, which named four other legs (bindings, session-binding, workspace, commit-keys). Spec 998 S4 scopes the row to the kits the import closure reaches, and py_reads.py prints that subprocess-reached modules are not read. Fix: adding the entry and re-rendering cures this row. It leaves the class standing: a probe of literal `resolve_kit_dir` homes in each guarded leg's entry file found other legs with an uncovered kit, for example 'runlog selftest' (runtime, unattended) and 'drift-audit selftest' (unattended, workflows). | instance | - | - |
| 4 | verification | tools/govkit/registry.toml@d34824da:2999 | high | - | refuted | PRE-EXISTING, the same defect as id=3. The omission is real at head, but base 710b9f0c0 carried the guard `["{prefix}/runtime/", "{prefix}/policy/"]` with no unattended entry, while its selftest.py already made the same four unattended calls (427, 969, 1906, 1970); the range does not touch selftest.py. The stale skip on an unattended-only edit is therefore unchanged from base, and the diff only widened the guard. The claim that AC5 certified a wrong guard does not hold: AC5 states only that `py_reads.py --guards` prints no RED line for a walked module, and the tool's GUARDS_NOT_READ line says a module reached through a subprocess is not read. H3 named four other legs, not this one. Fix: the guard entry itself is right, but the proposed `derive_guard_gaps` extension would turn the `python reads` leg red as written. Scanning entry files alone, 10 other guarded legs already hold a literal kit home their guard does not cover (among them settings-merge, govkit, history-store, runlog, drift-audit and policy fixtures), and the fix widens none of them. | unsound | - | - |
| 5 | verification | tools/runtime/kit.toml@0aad0ae1:240 | medium | medium | confirmed | Observed at 1304074ed: the 'runtime bindings fixtures' guard holds only {kit}/ files. The comment this diff adds above it says the guard names 'each sibling kit it reaches'. The fixture does reach siblings. run_fixture_shell (tools/runtime/bindings.py@7dd45735:774) sets GOV_DOOR_SCRIPT to memory-tree's gov_record.py, and bindings.sh write_binding runs it as the door. check_bindings -> read_act_commits -> read_commits -> read_key_table opens playbook/edges.toml (tools/runtime/bindings.py@7dd45735:224). The omission itself dates from base, but unit 996 rewrote this row as the fix for H3 and added the false comment, so this is an incomplete fix and not an untouched old defect. The README says what a file executes outside the guard is not keyed, and spec 996 lists 'none' as this leg's siblings, so nothing catches it. The effect is contained: 'runtime selftest --modules' also runs `bindings.py --fixture` (it matches FIXTURE_FLAG_RE), and that leg's guard names memory-tree/, playbook/ and policy/. A sibling edit therefore still runs the same plants there, while this leg can skip or reuse a stale green. The fix is only an instance: the fixture reaches a third sibling the finding misses. bindings.sh resolves the policy kit and runs policy-shim.sh `get trace.identity` on every write_binding (read_binding_identity). The proposed two entries leave that gap, and a check over bindings.py's resolve_kit_dir literals would not see a call made in bindings.sh. | instance | - | class:held-suite-guard-misses-a-sibling-kit |
| 6 | verification | tools/runtime/act_binding.py@cdd3b959:766 | medium | medium | confirmed | Observed at 1304074ed: the only PowerShell refusal probes under tools/ are `git log (Remove-Item x)` and `git log @(iex x)`, at tools/runtime/act_binding.py@cdd3b959:767 and tools/runtime/dispatch.test.sh@c326a51d:132. A grep of tools/ for a brace probe found none. I ran both regexes in node: with `{}` removed from POWERSHELL_COMPOUND_RE (tools/runtime/dispatch.js@51babd27:61), both committed probes are still refused, but `git log {Remove-Item x}` no longer matches and would be allowed by `PowerShell(git log:*)`. So the script-block half of the H1 fix has no regression arm; only spec 994's one-off AC2 command covered it. This is a missing arm, not a tracked item about observing existing arms. The shipped regex is correct today and no preset ships an allowance, so the effect is contained. The fix is sound: the new row fails when `{}` is dropped, the act_binding row runs under the 'runtime selftest --modules' leg, and the string passes unchanged through build_call and through render_payload's %s formatting and the loop's word split. | sound | - | class:prefix-allowance-guard-speaks-one-shell |
| 7 | verification | tools/run-gates/selftest-budgets.txt:149 | medium | low | confirmed | selftest-budgets.txt:149 still reads `83 ... Its six plants run together ... 55.3 s ... x1.5`. workspace.py PLANTS (line 739) now holds eight, because unit 997 added `remote` and `build-sweep` in this range. The 997 ledger admits this as a deviation and measures the two at about 3 s and 6 s, so the expected run is about 64 s and x1.5 gives about 97. Nothing grades the row: check_plant_tokens in run-selftests.sh matches only `loop/<module>.py`. The row carries no MEASUREMENT OWED mark, unlike the seven rows unit 995 added. The stale row is not on the by-design list. The impact is overstated. The serial runner compares `took -gt budget` after the suite finishes and prints OVER BUDGET, so the budget does not cut the suite as a timeout. The pooled bound is max(budget, calibrated reading) plus headroom. The expected 64 s also still passes 83, so the effect is a thinner margin, a possible false cost red on a loaded node, and a wrong note. Fix: sound. 64.3 x 1.5 = 96.5, so 97 follows the file's rule and stays under the leg's 180 s ceiling, and this is the only suite whose plant set grew in the range without its row being re-read. | sound | budget-row-not-remeasured-after-added-arms | class:budget-row-not-remeasured-after-added-arms |
| 8 | verification | tools/runtime/workspace.py@90a892b7:223 | low | low | confirmed | The gap is real. run_plant_remote calls resolve_build_branch on three repositories: a clone with origin/HEAD deleted (branch is ''), a two-remote clone (ladder refusal) and a no-remote repository. run_workspace_fixture pops GOV_DEFAULT_BRANCH first and no plant sets it, so tools/runtime/workspace.py@90a892b7:222-223 (`if branch: why = neither ...`) runs in no fixture. The path is reachable: in a scratch clone with GOV_DEFAULT_BRANCH=nosuch the code refused with `neither refs/remotes/origin/nosuch nor refs/heads/nosuch names a commit` and made no build branch. So the behaviour is correct today and only the check is missing. Unit 997 added this code, and its spec section 4 declares the second <why> row while AC1 covers only the first. The exposure is narrow: both cases share one `if remote and not start` raise, so a plain regression to the HEAD fallback would still fail the `remote` plant, and only a change specific to the named-branch case would pass unseen. Fix: sound. The ladder reads os.environ in-process, so the extra call works in the `headless` clone, which holds no build branch after its first refusal. The variable must be removed again after that call, because the later plants and the `two` and `alone` calls read it too. | sound | - | class:observed-by-claim-no-arm-discharges |
| 9 | intent | memory/builds/dWellOiledMachine/spec/2026-12-19-spec-TOOL-dWellOiledMachine-997.md:30 | low | low | confirmed | Observed at 1304074ed. Spec 997 lines 30-31 read 'this unit is last in build order, so its header carries `closes TOOL-dWellOiledMachine-62`'. Spec 998's header carries `order 90 · advances TOOL-dWellOiledMachine-62`, the same order as 997, so 997 is not uniquely last: the README's order table lists both at step 90. 998 was also built later: f5ea118b4 records 997 converged while 998's header is INPROGRESS, RUN.md dispatches 998 at 12:44Z, and its fix pass converges at 13:23Z. Commit 70737e988 adopted 998 and wrote 997 rev-3 without touching the sentence, so this range introduced the stale claim. Ask 62's acceptance (BACKLOG.md line 5) wants the last unit's header to carry `closes`, and the grep for that over the spec folder at 1304074ed lists spec 997 only. This is a defect in the M2 fix, not a re-raise of M2. The effect is records-only: every unit is now CLOSED, and I ran `gen_build_index.py --asks TOOL-dWellOiledMachine-62 --tsv`, which reads CLOSED by 997. The shared order 90 softens the claim but does not make the sentence true. On the fix: its primary form, a correction in the close's record, cures the only instance of the claim without editing a CLOSED spec, which spec 997's own scope exclusion (P19) bars. The header edit is offered only if admitted, and it states its effect on AC4's grep. | sound | - | class:amendment-leaves-its-other-half-standing |
