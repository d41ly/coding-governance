**Serves:** diff-review TOOL-aTetheredBrood-41 TOOL-aTetheredBrood-42
**Caused-by:** TOOL-aTetheredBrood-41

# Tier-2 diff review: TOOL-aTetheredBrood-41 and TOOL-aTetheredBrood-42, round 1

This is the adversarial review of TOOL-aTetheredBrood-41 and TOOL-aTetheredBrood-42. Unit 41 changes the Git Bash identity read in tools/process-monitor/owner.py, whose verdicts decide what tether.py ends: a read that exits 256 part-way now resumes after its last whole row, for at most MSYS_STARTS = 6 starts. Unit 42 makes leak_shapes.py's run_pool create its top directory with tempfile.mkdtemp, and adds the check_pool_tops arm. Finders were gov-diff-reviewer, skeptic batches were gov-skeptic, and synthesis was gov-synthesizer.

Range: 3ea48e9aa418c23ac7d2d53f685250dea0baef3d...4da2bddad7d6dac688c2bc6ffff7d99acfe157cf (round 1)

## Verdict: CLEAN WITH FIXES

There is no blocker and no high. Three items hold the three confirmed findings: one medium item (id 3) and two low items (ids 1 and 6). None of them can cause a wrong kill or a wrong verdict, so C1 holds on every path the skeptics confirmed. The medium item is a resume branch that no arm reaches. The low items are a blind line whose two figures count different things, and an "Observed by" claim that no cut has discharged. No confirmed finding touches unit 42.

## Review shape

Intensity full, raw 6, confirmed 3, refuted 3, merged 0, unverified 0 (0 uncertain), precision 0.50.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 0 | 1 | 0 | 0 | 0 | 0.00 |
| verification | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| intent | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |

Adjudicated tally by item: 3 items, 0 blocker, 0 high, 1 medium, 2 low.

Adjudicated tally by raw confirmed finding: 3 findings, 0 blocker, 0 high, 1 medium, 2 low.

Every confirmed finding keeps its binding grade.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 3/3 returned, 0 DIED.
- Demotions: 0 contradictory verdicts and 0 orphaned duplicate refutations demoted to unverified.
- Merges and discards: 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 3 judged sound, 0 judged UNSOUND, 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Intent: 4 spec documents were supplied as `specs`, beside the range's commit messages.
- Checklist: 42 items, acquired by the harness from --for-diff 3ea48e9aa..4da2bddad, each assigned to one lens: security 9, correctness 9, seams 8, verification 8, intent 8.
- By design: the caller's byDesign.
- Refuted findings shown: 3. Same-address pairs shown: 0. Twins flagged: 0.
- Dispositions: unclassed refuse; 42 class slugs handed; 232 leg names read from tools/gate-legs.json.

Every counter above that marks a loss is zero, so this run is complete. The security lens returned zero findings over its 9 checklist items.

## Items

### 1. MEDIUM: the `or after` resume branch is reached by no arm (id 3)

**Where:** tools/process-monitor/owner.py@0a67d949:618, `after = last or after` in read_msys_identities.

**What is wrong:** The `or after` half of this line matters only when a resumed start dies before it prints its first row. Spec §4 requires that case: the resume pid moves to the last row, "keeping the old one when it printed none". No arm reaches it. In test_a_dead_read_resumes_after_its_last_whole_row, the staged rc hangs up only at the third shadowed mapfile (`++k == 3`), so every dying start has already printed rows and `last` is never None. In test_a_shell_read_survives_sighup, the hangup comes at BASH_ENV time on every start or on start 1 only, so `after` is still None whenever `last` is None. No other test calls run_shell or extract_msys_rows. The §4 cut table (noresume, restart, inverted, dropped, unbounded) has no cut on this line, so it was never seen red.

**Consequence:** If the line is cut to `after = last`, every arm still passes. Under that cut, a start that dies before its trap after a resume walks /proc from the top again. parse_msys_identities overwrites the duplicate winpids with the fresher read, and the `kept`-adjusted count check still matches. The verdict stays right, but the resume loses its progress and spends starts with no gate watching. The effect is contained: lost progress, not a wrong verdict.

**Fix (judged SOUND by the skeptic):** Add a `once`-style row whose second start dies before the trap. Its `<when>` is `(( ${#c[@]} == 2 ))`, and it runs `kill -HUP $$` at BASH_ENV time. The row wants start 3 to walk only entries that sort after start 1's died-on row, and it wants 3 starts. Run it over a copy cut from `after = last or after` to `after = last`, and see it fail.

**Left-shift gate:** Every branch of the resume loop that the spec names gets its own row in the §6 cut table, and the build records each one seen red. The class checklist entry observed-by-claim-no-arm-discharges covers it.

### 2. LOW: the blind line's two figures count different things after a resume (id 1)

**Where:** tools/process-monitor/owner.py@0a67d949:551, the OwnerRefused message in parse_msys_identities. The check it reports is at :550.

**What is wrong:** The check compares `len(rows)` with `int(end.group(1)) + kept`. The message prints only `end.group(1)` beside `len(rows)`, and `len(rows)` includes the kept rows. Base 3ea48e9aa had the same message but no kept term, so this diff introduced the mismatch.

**Consequence:** Take a resumed read that kept 3 rows from dead starts, whose last start printed `end 5` but lost one of its rows. It refuses with "the shell listed 5 rows and printed 7". That reads as 2 surplus rows, but 1 row is actually missing. The read is still refused and stays blind, so behaviour is unaffected. Only the git-bash blind line points its reader the wrong way. (DERIVED, the finder's reading of the staged rows)

**Fix (judged SOUND by the skeptic):** Print the expected total, e.g. `raise OwnerRefused("the shell listed %d rows and printed %d" % (int(end.group(1)) + kept, len(rows)))`. Or name the kept rows separately: "... listed %s rows after %d kept and printed %d".

**Left-shift gate:** Add a selftest row that feeds parse_msys_identities a kept count above 0 and a short last start, and asserts the refusal text names the total the check compares.

### 3. LOW: S3's "Observed by AC1" has no cut behind it (id 6)

**Where:** tools/process-monitor/owner.py@0a67d949:550 (`+ kept` in the end-line check) and tools/process-monitor/owner.py@0a67d949:526 (`refused.text` in run_shell). The claim sits in S3 of spec 2026-11-28-spec-TOOL-aTetheredBrood-41.md.

**What is wrong:** S3 says it is "Observed by AC1", and AC1's red-when names "the end-line check counts only the last start's rows". The five cuts in spec §4 and the AC probe are noresume, restart, inverted, dropped and unbounded. None of them removes `+ kept` or `refused.text`. The seen-red ledger lines added in 4da2bddad name only those five cuts.

**Consequence:** The code shows that the `once` row depends on `+ kept`, so a later edit that drops it would very likely turn that row red. No run has shown it, though. S3's coverage is asserted rather than shown. The behaviour is correct and the arm passes, so only the evidence is missing.

**Fix (judged SOUND by the skeptic):** Add a sixth cut, "uncounted", to the AC probe: `int(end.group(1)) + kept` becomes `int(end.group(1))`. Record that the `once` row then reads a refusal containing "the shell listed" and that the probe exits 1. Optionally, add a seventh cut that removes the `refused.text` line, and expect an AttributeError or a refusal.

**Left-shift gate:** For each S-item, the cut table needs at least one cut on the mechanism that S-item names, and the "Observed by" line is checked against it. This is the class observed-by-claim-no-arm-discharges.

## Refuted findings and twins

The skeptics refuted ids 2, 4 and 5, which are listed in the appendix only. None of them describes the same defect as a confirmed finding, and no same-address pair was shown, so no twin is flagged.

review-shape kind=diff-review round=1 intensity=full at=synth raw=6 confirmed=3 refuted=3 merged=0 unverified=0 blocker=0 high=0 medium=1 low=2 agents=9 out-tokens=68638 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | correctness | tools/process-monitor/owner.py@0a67d949:551 | low | low | confirmed | At owner.py@0a67d949:550-551 the check compares len(rows) with int(end.group(1)) + kept, but the message prints only end.group(1) next to len(rows). Once a resume has kept rows, those two numbers count different things. Base 3ea48e9aa:544 had the same message but no kept term, so this diff introduced the mismatch. Only the text of the blind line is wrong: the read is still refused, so behaviour is unaffected. | sound | - | new:refusal-message-prints-a-figure-its-check-does-not-compare |
| 2 | seams | tools/process-monitor/owner.py@0a67d949:562 | high | - | refuted | The bad sid_alive is computable but no verdict can depend on it. read_identities(rows) gets its process table before it calls read_msys_identities (owner.py@0a67d949:695-746), and listed.get(row['winpid']) is consulted only for winpids already in that table, so only a child C that existed before start 1 gets a verdict. C's sid is L, and L had to be a session leader before C was born (or C called setsid itself, which makes sid = C, and C is in pids). So L existed before start 1's glob. If L was alive and its pid sorts at or before X, start 1 printed it, either as a whole row or as the died-on row kept with its msys pid, so it is in pids. If L sorts after X, start 2 reads it. The glob order and the [[ > ]] test both compare as strings under LC_ALL=C, so they agree. A leader that first appears between the starts cannot be the leader of a child in the table. When L is missing, L really is gone, exactly as in a single start. The finder's probe feeds parse_msys_identities a synthetic join but never shows a reachable winpid in rows with that shape, so the claimed rule-7d LEFTOVER cannot be reached. | unsound | - | - |
| 3 | verification | tools/process-monitor/owner.py@0a67d949:618 | medium | medium | confirmed | I read owner.py@0a67d949:606-621 and both selftest arms. In test_a_dead_read_resumes_after_its_last_whole_row, the rc only hangs up at the third shadowed mapfile (`++k == 3`). So on any start that dies, extract_msys_rows has already kept two whole rows plus the half row, and `last` is never None. In test_a_shell_read_survives_sighup's Unit 21 rows, the hangup comes at BASH_ENV time on every start, or on start 1 only, so `after` is still None whenever `last` is None. The case that tells `last or after` apart from `last`, a resumed start that dies having printed no row, is reached by neither arm. No other test calls run_shell or extract_msys_rows: grep finds them only in owner.py. Spec §4 line 157 requires the behaviour ('keeping the old one when it printed none'), yet the §6 cut table (noresume, restart, inverted, dropped, unbounded) has no cut on this line. With the cut, the next start walks from the top. parse_msys_identities would overwrite the duplicate winpids with the fresher read, and the count check still matches. So the effect is lost progress and extra starts, not a wrong verdict: a contained verification gap. | sound | - | class:observed-by-claim-no-arm-discharges |
| 4 | verification | tools/process-monitor/selftest.py@ebcfe5ed:1940 | medium | - | refuted | Not a reachable defect. extract_msys_rows (owner.py@0a67d949:587-595) completes the died-on row by appending a literal '\x1f0\x1f\x1f\x1f\x1e': count 0 and three empty names, whatever the host. So the want (0, None, None, [], want_pid) does not depend on what that process carries. The only way that row could get real names is to have its environ read, and then its count is non-zero. The finder concedes count == 0 tells the two apart, and the spec's `dropped` cut is the fault that check catches (§6 table: 'the died-on row is walked again and reads its environment'). Kept whole rows are copied as verbatim strings (`r + "\x1e"`) and joined unchanged. No code in this diff parses, merges or rewrites their fields, so the 'fault that mixed the fields of kept rows' is hypothetical and has no instance in the subject. A staged named process would be a stronger test, but its absence lets no wrong owner through on any path this diff created. | sound | - | - |
| 5 | intent | memory/builds/aTetheredBrood/spec/2026-11-28-spec-TOOL-aTetheredBrood-41.md:3 | medium | - | refuted | The build method makes this order the convention, so it is not a defect of this diff. M6 (memory/guides/BUILD-METHOD.md:186-187) counts 'a unit built' and 'the closing diff review' as two separate passes. Unit 21 did the same: its build commit d4c165833 moved its spec from INPROGRESS to CLOSED, and its diff review (527e42742) landed afterwards. That is the same shape the finding objects to here. The claimed impact does not hold either: BUILD-METHOD:144 says every confirmed diff-review finding is promoted to a new unit, never folded back into the reviewed spec. So a CLOSED spec costs this review nothing. The run is also still on its branch and has not landed, so this review does come before the landing bar. | unsound | - | - |
| 6 | intent | tools/process-monitor/owner.py@0a67d949:550 | low | low | confirmed | The cut table in spec §4 (lines 218-226) lists exactly five cuts: noresume, restart, inverted, dropped and unbounded. None of them removes `+ kept` at owner.py@0a67d949:550 or `refused.text` at :526, though S3 (spec line 38) says it is 'Observed by AC1'. The ledger lines added in 4da2bddad name only those five cuts. The code shows the `once` row does depend on `+ kept`: read_msys_identities passes len(kept), and parse_msys_identities checks it against an end line that counts only the last start's rows. So dropping it would very likely turn that row red, but no run has shown it. The effect is contained: the behaviour is correct and the arm passes, so only the evidence for the 'Observed by' claim is missing. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
