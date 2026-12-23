**Serves:** diff-review TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15
**Caused-by:** TOOL-dMendedMail-1

# dMendedMail — Tier-2 closing diff review, round 1

*2026-12-23. Subject: the 14 built units of build dMendedMail, over `tools/loop/`, `tools/runtime/resume-tick.sh`, `tools/run-gates/verdict_flow.py`, `tools/unattended/unattended.sh` and `tools/push-main.test.sh`. Units 1 to 5, 7 and 8 repair the fixtures of the loop kit's held self-test suites. Unit 9 gives the node tick a declared non-session mail sender. Unit 10 makes the act the ninth field of the derived message id. Units 12 to 15 declare a bound for each wait or cycle that seven stale termination-pending rows excused, and unit 6 deletes those rows. Unit 15 also limits repeated contended bar runs in the unattended driver. Unit 11 was retired with no code, so the Serves line leaves it out. Trust model: mail is accepted by key and source, the driver merges and pushes with no owner turn, and a policy value is read at the run's base, so a run cannot raise its own limit. Product code outside `memory/` is the subject, and `memory/` was read for intent. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent came from 16 spec documents supplied as `specs`, read beside the range's commit messages. The checklist had 65 items, acquired by the harness from `--for-diff e0f261ed0881e844cc78e86d48ed93c4bbf94519..HEAD`, each assigned to exactly one of 5 lenses: security 13, correctness 13, seams 13, verification 13, intent 13. By design: the caller's byDesign, plus 1 invariant from the checklist's by-design block.*

**Range reviewed: `e0f261ed0881e844cc78e86d48ed93c4bbf94519...826766e15914a9813249dd7a7bb61f5106fdba13`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or a HIGH.
Seven items are MEDIUM, and every one concerns unit 15 or the limit rule it added.
Two items are wrong behaviour in the new contention-lap limit: M1 leaves some laps uncounted, and M2 keeps a run blocked after the flaky leg is fixed on the default branch.
Neither one lands a wrong result.
One item (M3) is a check that passes on a comment, three (M4 to M6) are missing coverage over code that is correct today, and one (M7) is a help page the change left behind.
M2's fix is not settled: the two skeptics who judged its two findings gave corrected fixes that conflict, so a choice comes before the code.
No held suite, no suite under `tools/unattended/` and no full bar has run on this range, so this verdict rests on source reading and on single probes and fixtures.

## Review shape

Intensity full, raw 9, confirmed 9, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 3 | 3 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 7 items, 0 BLOCKER, 0 HIGH, 7 MEDIUM, 0 LOW.
Adjudicated tally by raw confirmed finding: 9 findings, 0 BLOCKER, 0 HIGH, 9 MEDIUM, 0 LOW.
The tallies differ because M1 holds findings 1 and 7, and M2 holds findings 2 and 8.
Every finding keeps its binding grade.

Run integrity: lenses 5/5 returned, 0 DIED.
Skeptic batches 5/5 returned, 0 DIED.
0 contradictory verdicts were demoted to unverified, 0 orphaned duplicate refutations were demoted to unverified, 0 duplicate refutations were counted as merged confirmations, 0 spurious verdicts were discarded, and 0 duplicates were found.
Fixes on confirmed findings: 6 judged sound, 1 judged UNSOUND, 2 judged INSTANCE-ONLY (curing the cited instance and leaving its class standing), 0 with none proposed, 0 NOT JUDGED.
Severity on confirmed findings: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (finding 3, from high to medium).
Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
Lens notes were supplied for security, correctness, seams, verification and intent.
The harness showed 0 refuted findings and 0 same-address pairs, so no twin is flagged.
No lens or skeptic batch died, so the run is complete, and the zero yield of the security and seams lenses comes from lenses that returned.

## Items

Each address is pinned to the file's blob at the reviewed sha. A *lap* below is unit 15's term: a red merge bar whose only blocking legs either flaked or were waiting for a quiet host.

### M1 — MEDIUM — a flake classed ENVIRONMENT or INHERITED is a lap by the rule and is never counted by the driver (findings 1, 7)

**Where:** `tools/unattended/unattended.sh@9c4fa08b:16777`, the only call of `write_gate_laps`. The rule it disagrees with is `derive_lap_legs` in `tools/run-gates/verdict_flow.py@e7ebbdf4:710`.

**What is wrong:** Two pieces of code decide what a lap is, and they differ. `derive_lap_legs` counts any bar whose blocking rows all route `flakes` or `quiet-rerun`, whatever class the red has. The driver calls `write_gate_laps` only when `GR_STATE` is `other`. `read_gates_record` answers `hold` when every red is INHERITED or ENVIRONMENT and at least one blocks, so that bar's lap is never stored. A one-off flake does take this path: green at R, then green in the control run at its own commit, is what `derive_control_verdict` in `run-gates.sh` classes as ENVIRONMENT. A probe confirmed that `derive_route` returns `flakes` for ENVIRONMENT, INHERITED and OWN alike when the row blocks and its same-tree re-run is green.

**Consequence:** The path is reached when `verdict.blocks` reads `every-red`. That is an allowed value, a preset in `tools/policy/presets.toml` sets it, and it is the fallback when the policy read fails. Each resume or close over the flake then starts another full bar, `check_gate_laps` prints `laps  0 of 3` every time, and no `contention laps spent` ask is filed. `tools/unattended/STOPS.template.md` and the `limits` mark on `item.test.flakes` both say such a bar is counted, which is untrue here. The effect is contained: this repository runs `own-mixed-contended`, nothing lands wrongly, and `HOLD_STREAK_LIMIT` of 6 stops the scheduled restarts, although that streak resets when another path changes.

**Fix (judged SOUND by both skeptics):** Call `write_gate_laps` for `hold` as well as `other`, for example `case "$GR_STATE" in other|hold) write_gate_laps "$rel" "$_gr" "$_gdir" ;; esac`. Real holds stay uncounted, because a deterministic inherited red routes `fix-unit` or `probe-repair` and `laps --run` prints `laps  none` for it. Storing the fact there does not break the later `--hold`, since `check_bar_tied` already excludes the run-state file. Add a suite arm with `IH_VERDICT=ENVIRONMENT IH_FLAKE=1` under `every-red` that expects the `gate-laps` fact, and see it red on today's line first. Section 4 of unit 15's spec says the write runs where the state is `other`, so correct it in the same change.

**Left-shift gate:** the new arm should loop over every class the attribution can write (OWN, INHERITED, ENVIRONMENT, CONTENDED) under each `verdict.blocks` value, and assert that the driver stores a lap exactly when `verdict_flow.py laps --run` prints a `laps  fact` line for the same record.

### M2 — MEDIUM — a leg fixed on the default branch and merged in still leaves the run blocked (findings 2, 8)

**Where:** `tools/run-gates/verdict_flow.py@e7ebbdf4:720` (`derive_lap_state`) and the message at `tools/unattended/unattended.sh@9c4fa08b:14213`. The same promise is in `tools/unattended/STOPS.template.md@b402426c:738` and its rendered copy `memory/guides/UNATTENDED-STOPS.md`.

**What is wrong:** Laps are counted per product state, and `derive_lap_state` takes that state from `git rev-list -n1 --no-merges HEAD ^<R>`. Every commit on R, the default branch the run merges, is excluded, and so is every merge. A fix to the flaky leg that lands on R and arrives by merge therefore never moves the state. The spent count stands, `laps` exits 3 and no bar starts on the tree that holds the fix. Running `python tools/run-gates/verdict_flow.py --fixture laps` shows it: after a product commit on the default branch and a re-prepared merge, it prints `laps  4 of 3` and a `spent` line.

**Consequence:** Once the limit is passed, the driver files an ask that calls the leg `outside this build's goal`, so the expected fix is another build's, arriving through R. The same message, and STOPS, list `a commit that fixes the leg, which starts a new count` as a way out, and for that fix it is false. The run is left to abort, to wait for the owner to raise `flow.route-backs`, or to make an unneeded product commit just to restart the count. Keeping the count over a merge that is merely prepared again is deliberate (unit 15's design and STOPS), but no document accepts that a merged fix stays blocked. The effect is contained because the run fails closed and has ways out.

**Fix — two corrected fixes that conflict, so choose one before building:** Both store the R of the last lap in the `gate-laps` fact, and both add a fixture case for a leg fixed on the default branch. They differ on what lets a new bar start.

- Finding 2's fix was judged INSTANCE-ONLY, and this is its skeptic's class-level fix. When the count is past the limit and the R now merged into HEAD differs from the stored R in any path outside the memory root, admit exactly one bar without resetting the count. If that bar is a lap again, store the new R, so the next bar needs another product change on the default branch. A merge prepared again onto the same R, or onto one that moved only in records, still starts no bar. Update the spec's AC6 and the `laps` fixture's merge case to match. DOD_OUT and STOPS then say that a product commit on this branch starts a new count, while a merged product change from the default branch admits one more bar. The finder's own proposal was to release the count when the leg's comparator files changed at R, or to admit one bar when its ask reads CLOSED at R. It cures the cited instance alone.
- Finding 8's fix was REJECTED, and this is its skeptic's corrected fix. When the count is past the limit, restart it only if every spent leg's own grader changed between the stored R and the new R. A leg's grader is its manifest row, its entry script's directory, or the root files that script names, which is the file set the attribution comparator already uses. Any other move of R keeps the count. Keep the existing unrelated-commit fixture case beside the new one. State the rule in DOD_OUT, STOPS.template.md, its rendered copy and the verb's docstring, including that an upstream fix outside those files does not restart the count.

Finding 8's skeptic judged one bar per product change on R unsound, because on a busy default branch R moves constantly while the flake stays, which removes the limit in practice. Finding 2's skeptic judged the grader-file rule too narrow, because a flake fixed in the product code under test stays blocked. So the first option ties the number of bars to the default branch's rate, and the second leaves some real fixes blocked and has to say so.
Both skeptics rejected reading the ask's status at R, because the ask sits in this build's own unlanded `BACKLOG.md`. Both also found a wording-only change insufficient, since it leaves the run blocked.

**Left-shift gate:** the `laps` fixture gains the case of a leg fixed on the default branch beside the unrelated-commit case, and a leg runs that fixture (M5). Each way out that DOD_OUT names gets one fixture case that follows it and expects a bar to start.

### M3 — MEDIUM — the limit rule accepts a script constant that is named only in a comment (finding 3)

**Where:** `tools/loop/termination.py@3ef5980a:299`, in `derive_passed_limits`.

**What is wrong:** A limit written `{prefix}/<file>#<NAME>` resolves when `\bNAME\b` matches anywhere in the file's text, comments included. The one limit of this form in `tools/loop/loop.toml` is `{prefix}/push-main.sh#GOV_PUSH_MAIN_MAX_RETRIES`, on the `stale` route of `item.test.verdict`. `tools/push-main.sh@fab863cb` names that variable at line 7, a header comment, and at line 225, the real bound. With line 225 dropped from the text in process, the real `derive_passed_limits` still returned `({'stale'}, [])`. A limit of `{prefix}/push-main.sh#the` passed as well.

**Consequence:** This range deleted the pending row that excused the cycle from `item.test.merge` through `item.test.select` and `item.test.verdict` back to `item.test.merge`, so this limit is now its only declared bound. The lander could lose its retry bound and `termination.py check` would still report 0 findings. The finder graded this high. The binding grade is medium: the shipped lander holds the bound today, and unit 15's new arm in `tools/push-main.test.sh` runs a landing whose remote moves during every gate, so losing the bound has a separate behavioural check.

**Fix (judged SOUND by the skeptic):** Match a use in code, not a mention. Drop lines whose first non-blank character is `#` before searching, and require an assignment or expansion form such as `NAME=`, `$NAME` or `${NAME`. That rejects line 7 and accepts line 225. No other limit in `loop.toml` uses this form, so nothing else breaks.

**Left-shift gate:** the `loop termination` leg, which already runs `termination.py check --selftest`. Add a plant whose target file holds the name in a comment only, owing the `limit` and `counted` findings, and see it red against today's regex.

### M4 — MEDIUM — no assertion covers the in-place call of `check_gate_laps`, the one this repository uses (finding 4)

**Where:** `tools/unattended/unattended.sh@9c4fa08b:16590`. The assertions that miss it are at `tools/unattended/unattended.test.sh@29423eb5:17107`.

**What is wrong:** The driver asks the lap limit in two places: line 16590 for `LANDER_MODE=in-place`, behind its own `_gdec != covered` guard, and line 16604 for `primary`. The new block closes only through the `run_ih` fixture, whose conf reads `LANDER_MODE="primary"`. Its other assertions slice the function out and call it directly. No in-place fixture mentions laps.

**Consequence:** `.unattended.conf` line 23 declares `in-place`, so this repository's own runs use the untested call. Deleting line 16590 or inverting its guard leaves every new assertion green, and contended bars would again repeat with no lap limit. The block's comment, which says it is red with the `check_gate_laps` calls removed, holds for the primary call only. The shipped line is correct, so this is a coverage gap with no live fault.

**Fix (judged SOUND by the skeptic):** Add an in-place arm beside the `init_declared_merge` fixtures (`unattended.test.sh`, about line 15142), which already drive an in-place close with a stub bar and a stubbed `--decide`. Seed RUN.md with `gate-laps: <state> 4 ...`, run `--close`, and assert that the stub bar did not run and that the output names `laps  4 of 3`. Add a second case where `pre-push --decide` answers `covered`, and assert that the count is not asked. See the first case red with line 16590 alone removed.

**Left-shift gate:** the self-test should count the driver's call sites of `check_gate_laps` and require one staged-close arm per site, so a third call site, or a removed one, turns the suite red.

### M5 — MEDIUM — no leg and no suite runs the fixture that proves the lap counting rules (finding 5)

**Where:** `tools/run-gates/verdict_flow.py@e7ebbdf4:2175`, `run_fixture_laps`.

**What is wrong:** `grep -c verdict_flow` prints 0 for `tools/gate-legs.json` and for all nine `tools/run-gates/*.test.sh` suites, and nothing in the tree calls `verdict_flow.py --fixture`. The sibling fixtures were already unrun at the base. The gap for the `laps` verb is new in this range.

**Consequence:** The driver's suite reaches the real verb on three paths only: a first flake lap, a hand-seeded count of 4, and a restart at a product commit. These rules can regress with every gate green:

- the limit boundary, where a count of 3 of 3 is allowed and 4 is refused;
- the count rising past 1;
- `rerun ok` and `rerun owner` counting, while `rerun waiting` does not;
- an own red beside a flake being no lap;
- a merge prepared again keeping the count;
- the refusal of a malformed fact.

The fixture passes when run by hand, in about 1.5 s, so there is no live fault.

**Fix (judged SOUND by the skeptic):** Run `python tools/run-gates/verdict_flow.py --fixture laps` from a manifest leg or an existing run-gates suite, preferably looping over all of `FIXTURES` so the sibling cases are gated too, and declare its budget row. See the leg red with `n <= int(value)` changed to `n < int(value)`.

**Left-shift gate:** the leg above is the gate for this instance. For the class, a check joins every module under `tools/` that offers a `--fixture` mode to a leg or suite that runs it, and reds on one that nothing runs.

### M6 — MEDIUM — most refusals of the new limit rule have no plant (finding 6)

**Where:** `tools/loop/termination.py@3ef5980a:697`, the owed table for `limit-declared` and `limit-unread`. The branches are in `derive_passed_limits`, from line 274.

**What is wrong:** The two plants cover a policy key that resolves and one that is missing, both with a valid `on-limit`. No plant reaches the other refusals: a constant whose file or name is missing, an `on-limit` that is absent or sits inside `limits` or `waits`, a `limits` key that is no outcome, and a policy key of the wrong type. None covers the `gov` switch either, which skips the file lookup for a build's own check.

**Consequence:** The self-test cannot fail on those branches. A skeptic replaced the function with one that passes every script constant and never checks `on-limit`. `limit-declared`, `limit-unread` and both `stage-self-loop` plants still printed held, and no other plant concerns limits. The script-constant branch bounds a real cycle, the `stale` route at `tools/loop/loop.toml@5cf661ae:1988`. In-process probes show that the function refuses these cases today, so this is missing coverage and not a live fault.

**Fix (the skeptic's class-level fix; the finder's was judged INSTANCE-ONLY):** Plant every refusal branch on the limit stage, each owing `counted` and `limit`:

- an unknown constant name;
- a missing file;
- `on-limit` absent;
- `on-limit` inside `limits`;
- `on-limit` inside `waits`;
- a `limits` key that is no outcome of the set, with the retry route left unlimited;
- a policy key that exists but is of no loop bound type (`policy.flow.wait-ceiling`).

Add one plant over a build's composition, with `gov` unset and a missing file, that owes no finding. Update `plants=` in the `loop termination` row of `tools/run-gates/selftest-budgets.txt` and the plant list in `help/loop.md`. The finder's proposal cures the cited instance alone: it plants the constant, file, `on-limit` and `gov` cases and leaves out the unknown outcome, the wrong key type and an `on-limit` inside `waits`.

**Left-shift gate:** the `loop termination` leg's self-test. It should require at least one plant per fault message in `derive_passed_limits`, so a new refusal without a plant turns the leg red. Fold M3's comment-only plant in the same change.

### M7 — MEDIUM — the help page does not say that `flow.route-backs` now also stops contended bars (finding 9)

**Where:** `help/loop.md@cdf97f9e:2352`.

**What is wrong:** The paragraph says contention is re-run in its turn and that `flow.route-backs` `counts one item's draws`. Unit 15 made the same key the limit on repeated contended bars in an unattended close. No page under `help/` mentions `gate-laps`, contention laps or the message `no bar was started`. Unit 15's edits to this page add only the generic `limits` and `on-limit` fields and the termination rule.

**Consequence:** An owner who tunes the key from this page learns only its effect on rework draws. They would not learn that lowering it also stops the unattended close from starting a bar, so that `0` allows a single contended red per product state. The charter requires a user-facing change's help page to be current. It is an omission rather than a contradiction, because the paragraph's contention list covers peer landings, merge conflicts, leases and an unreachable remote. The effect is contained: the runtime message names the key and the ways out, and STOPS documents the stop.

**Fix (judged SOUND by the skeptic):** In this paragraph, say that an unattended close also counts bars blocked only by flaked or contended legs, per product state, against `flow.route-backs`. Say that past the limit it starts no bar and files one ask per leg, and list the ways out in the wording M2 settles on. State the key's second effect beside `counts one item's draws`.

**Left-shift gate:** unit 15's AC8 greps `help/loop.md` for `on-limit` only, which is why it passed. Extend that criterion to the lap stop. For the class, the `docs` leg could require that each policy key a kit reads is described in `help/` with every kit that reads it.

## Fold order

M2 changes the `laps` fixture and M5 puts that fixture under a leg, so fold them together.
M3 and M6 both add plants to `termination.py`, so fold them together and raise the plant count once.
M7 quotes the ways out, so write it after M2's rule is chosen.
See each new arm or plant red on its staged break before landing.

review-shape kind=diff-review round=1 intensity=full at=synth raw=9 confirmed=9 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=9 low=0 agents=11 out-tokens=106444 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/unattended/unattended.sh@9c4fa08b:16777 | medium | medium | confirmed | Confirmed from source and probe. derive_route returned `flakes` for ENVIRONMENT, INHERITED and OWN with blocks=block and rerun=ok, and derive_lap_legs never reads the class, so such a bar is a lap. read_gates_record sets GR_STATE=hold when every red is INHERITED or ENVIRONMENT and at least one blocks. tools/unattended/unattended.sh@9c4fa08b:16777 calls write_gate_laps only for `other`, so the lap is dropped and check_gate_laps keeps reading the old count. This is reachable under every-red, which is an allowed value, is set by a preset in presets.toml, and is the fallback when the policy read fails. derive_control_verdict classes a leg green at R and green at its own commit as ENVIRONMENT, which a flake can produce. Spec 15 does say the write runs where the state is `other`, but the same section and STOPS.template.md define a lap as any bar blocked only by flakes or contention, so the wiring contradicts the stated rule. The new suite arm plants only IH_VERDICT=OWN. The effect is contained: it needs every-red, nothing lands wrongly, and HOLD_STREAK_LIMIT=6 still stops the scheduled restarts. The fix is sound: a deterministic inherited red routes fix-unit or probe-repair and prints `laps  none`, and check_bar_tied already excludes the run-state file, so staging the fact there does not break the later --hold. | sound | - | class:two-answers-to-one-question |
| 2 | correctness | tools/run-gates/verdict_flow.py@e7ebbdf4:720 | medium | medium | confirmed | Confirmed. derive_lap_state runs `rev-list -n1 --no-merges HEAD ^<rev>`, so a fix that lands on R and arrives by merge never moves the state. I ran `--fixture laps`: after product file other.txt was committed on the default branch and merged, it printed `laps  4 of 3` and a `spent` line. check_gate_laps then returns 1 before any bar starts, even if the merged commit fixed the leg. Keeping the count over a re-prepared merge is deliberate (spec 15, AC6, STOPS), but no document accepts that a merged fix stays blocked, and it is not in the known list. The driver's own ask says the leg is `outside this build's goal`, so a fix from another build is the expected one, while DOD_OUT offers `a commit that fixes the leg, which starts a new count` without saying it must be a non-merge commit on this branch. The effect is contained: it fails closed, and raising the limit, a product commit on the branch or an abort all get out. On the fix: the comparator option releases only a fix in the leg's own grader directory or the root files it names, so a flake fixed in the product code under test stays blocked. The option of reading the ask CLOSED at R does not work, because write_leg_ask files the ask in this build's BACKLOG.md on the unlanded branch, so R does not hold it. The text-only option leaves the behaviour as it is. | instance | - | class:remedy-offered-before-the-check-that-refuses-it |
| 3 | verification | tools/loop/termination.py@3ef5980a:299 | high | medium | confirmed | derive_passed_limits (tools/loop/termination.py@3ef5980a:299-301) accepts any `\bNAME\b` match over the whole file text, comments included. tools/push-main.sh holds the name only at line 7 (header comment) and line 225 (`max=${GOV_PUSH_MAIN_MAX_RETRIES:-3}`). I re-ran the probe with line 225 dropped from the read text and the real derive_passed_limits returned `({'stale'}, [])`, so the limit passes on the comment alone. The rule is new in this range. The spec does define resolution as holding the name as a whole word, and it says the rule does not check that the code counts the right thing. It also says the rule checks that the limit exists, and a comment mention is not that. Graded medium, not high: the shipped lander does hold the bound today, line 225 feeds both attempt loops, and spec AC5 adds a push-main suite arm for a remote that moves during every gate, so losing the bound has a separate behavioural check. The fix is sound: dropping comment lines and requiring an assignment or expansion form rejects line 7 and accepts line 225. This is the only `{prefix}/<file>#<NAME>` limit in loop.toml, so no other use breaks. | sound | - | gate:loop termination |
| 4 | verification | tools/unattended/unattended.sh@9c4fa08b:16590 | medium | medium | confirmed | The driver has exactly two call sites: tools/unattended/unattended.sh@9c4fa08b:16590 (in-place, guarded by `_gdec != covered`) and 16604 (primary). Every gate-laps or check_gate_laps assertion in the tree is in tools/unattended/unattended.test.sh@29423eb5:17107-17150. Its closes go through run_ih, whose fixture conf at line 16982 reads LANDER_MODE="primary", and the rest call the sliced function directly. No in-place fixture mentions laps, so removing line 16590 or inverting its guard turns no assertion red. .unattended.conf:23 declares in-place, so this repository's own runs use the untested site. The current code at 16590 is correct, so this is a contained coverage gap. The fix is sound: init_declared_merge (line 15142) already drives an in-place close with a stub bar writing barenv.txt and a stubbed --decide that can answer `covered`. The kit resolver falls back to the driver's own checkout, so no kit copy is needed. I ran `verdict_flow.py laps` in a bare scratch repository with a held count of 4 and it printed `laps  4 of 3  -` and exited 3. | sound | - | class:refusal-branch-with-no-arm |
| 5 | verification | tools/run-gates/verdict_flow.py@e7ebbdf4:2175 | medium | medium | confirmed | Re-ran the evidence: `grep -c verdict_flow` prints 0 for tools/gate-legs.json and for all nine tools/run-gates/*.test.sh. A tree-wide grep finds no caller of `verdict_flow.py --fixture`; the --fixture calls in run-gates.gov.test.sh drive verdict_backends.py. The diff adds run_fixture_laps and the `laps` verb, so the gap for this behaviour is new even though the sibling fixtures were already unrun at the base. The new block in unattended.test.sh reaches the real verb only for a first flake lap, a count seeded to 4 and a product-commit restart; its sliced cases stub verdict_flow.py. The 3-of-3 boundary, the increment past 1, `rerun waiting` against `ok`/`owner`, an own red beside a flake, a re-prepared merge and a malformed fact are therefore never checked automatically. `--fixture laps` passes by hand in about 1.5s. This is missing coverage with no live fault, so the effect is contained. The fix is sound: the fixture asserts exit 0 after lap 3, so `n < int(value)` would red it, and looping over FIXTURES also covers the siblings. | sound | - | new:fixture-mode-no-leg-runs |
| 6 | verification | tools/loop/termination.py@3ef5980a:697 | medium | medium | confirmed | PLANTS in termination.py holds only `limit-declared` and `limit-unread` for the new limit rule, and both use a `policy.` key with a valid on-limit. In process I replaced derive_passed_limits with a mutant that passes every `{prefix}/<file>#<NAME>` entry and never checks on-limit. limit-declared, limit-unread, stage-self-loop and stage-self-loop-drawn all still printed held, and no other plant concerns limits. The unproven branches carry real rows: tools/loop/loop.toml@5cf661ae:1988 bounds `stale` by push-main.sh#GOV_PUSH_MAIN_MAX_RETRIES. The real function refuses each case today: unknown name, missing file, on-limit equal to the limited outcome or absent, a non-outcome key, and policy.flow.wait-ceiling. It is a coverage gap with no live fault. The proposed plants cover the constant, file, on-limit and gov branches, but leave three cases the claim itself names unplanted: a limits key that is no outcome, a policy key of the wrong type, and an on-limit inside `waits`. | instance | - | class:refusal-branch-with-no-arm |
| 7 | intent | tools/unattended/unattended.sh@9c4fa08b:16777 | medium | medium | confirmed | The code does what the finding says. tools/unattended/unattended.sh@9c4fa08b:16777 calls write_gate_laps only when GR_STATE is `other`. read_gates_record (14285-14286) answers `hold` when every red is INHERITED or ENVIRONMENT and at least one blocks. The driver always passes GATE_RERUN=1 and GATE_ATTRIBUTE (16506-16507). In run-gates.sh, derive_control_verdict sets ENVIRONMENT when a leg green at R is green again at its own commit, so a one-off flake lands there. Under every-red that class blocks. verdict_flow.py derive_route returns `flakes` first whenever the same-tree re-run is ok, so derive_lap_legs would call this bar a lap. The driver never asks it, no gate-laps fact is written, and the next close reads 0 laps. STOPS says without exception that a bar blocked only by flaked legs is a lap. Spec section 4 does say the function runs on `other`, but neither the spec nor STOPS states that this excludes contention-only bars, and it contradicts the spec's own definition of a lap. The effect is contained. It needs every-red (a declared value, or the fallback for an unreadable policy), gov itself runs own-mixed-contended, and the hold-streak limit of 6 stops automatic restarts, although that streak resets when any other path changes. The fix works: `laps --run` already prints `laps  none` for a true INHERITED red routed fix-unit, and write_gate_laps only stores and stages a fact, before the hold's commit step. | sound | - | class:two-answers-to-one-question |
| 8 | intent | tools/unattended/unattended.sh@9c4fa08b:14213 | medium | medium | confirmed | derive_lap_state runs `rev-list -n1 --no-merges HEAD ^<rev>`, so commits on R and merges never move the state. I ran `verdict_flow.py --fixture laps`. After R moved with a product commit and the merge was prepared again, it printed `laps  4 of 3` on the same state plus the `spent` line. check_gate_laps then returns 1 and no bar starts. The message at 14213 and STOPS both offer `a commit that fixes the leg, which starts a new count`. The ask filed at the same moment says the work is outside this build's goal, so the fix would normally arrive through the default branch, where it does not restart the count. STOPS does say a re-prepared merge starts no new count, and the spec intends that for plain re-preparation. Neither says that an upstream fix leaves the run blocked. The run fails safe: it stays unmet, and a product commit, an owner policy raise or an abort still gets it out. The proposed fix is unsound. One bar per new R with product changes removes the limit on a busy default branch, because R moves constantly while the flake stays. The ask's status at R cannot release the count, because the ask is filed in this unlanded build's own BACKLOG.md and is not at R. The wording-only fallback leaves the run blocked. | unsound | - | class:remedy-offered-before-the-check-that-refuses-it |
| 9 | intent | help/loop.md:2352 | medium | medium | confirmed | Checked against the code and the help tree. tools/unattended/unattended.sh@9c4fa08b:14186-14214 (check_gate_laps) now starts no bar once `verdict_flow.py laps` exits 3. cmd_laps does that when the stored lap count exceeds `flow.route-backs`, so under a value of 0 one lap on a product state blocks the next bar, as the finding says. help/loop.md:2350-2353 is unchanged from the base (2340-2342 there). It still describes the key only as counting one item's draws and says contention is re-run in turn. That was complete at the base; this diff made it incomplete. A grep of help/ for gate-laps, contention lap, `no bar was started` and verdict_flow's laps finds no mention. The diff's help/loop.md hunks add only the generic `limits`/`on-limit` fields and the termination rule, with `policy.flow.route-backs` as an example value, and never the unattended close's stop. Spec S6 names help/loop.md among the files that state the mark, the verb and the stop, and AGENTS.md:112 requires the help page to be current. One part is overstated: the paragraph's contention list covers peer landings, merge conflicts, leases and an unreachable remote, not flaky or contended bars, and `spend none of this build's budget` stays true. So it is an omission, not a flat contradiction. No known-and-tracked item covers it. The effect is contained: the runtime message names the key and the ways out, and STOPS.template.md documents the stop. The fix matches the code: per product state, against the same key, one ask per leg, the ways out. It covers the only help passage that defines what the key counts for a build, so it cures the class. | sound | - | class:amendment-leaves-its-other-half-standing |
