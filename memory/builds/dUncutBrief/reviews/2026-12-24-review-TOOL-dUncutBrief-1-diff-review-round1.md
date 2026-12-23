**Serves:** diff-review TOOL-dUncutBrief-1 TOOL-dUncutBrief-2
**Caused-by:** TOOL-dUncutBrief-1

# dUncutBrief: Tier-2 diff review of the cumulative diff landing on main, round 1

Tier-2 · 2026-12-24 · adversarial fan: 5 finder lenses (`gov-reviewer`), 4 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds the build's two units: TOOL-dUncutBrief-1 (every role that reads a brief is handed its limitations) and TOOL-dUncutBrief-2 (a text field of a `key: value` return keeps every line it was written with). It also holds the build's records commits. Every line ref in the items is pinned to its blob at the reviewed sha `55f16d93`.

**Reviewed range:** `de682d1fd09700229b22b59c4d6bcc3cd567607b...55f16d930810d97f4e5dc883141aadc79b69be99`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or a high. Four confirmed findings make three items: two MEDIUM and one LOW. Both MEDIUM items are missing regression tests over code that is correct today. The LOW item is a wrong refusal message that this diff introduced. All three concern TOOL-dUncutBrief-2.

Neither `specs` nor `context` was supplied, so the lenses had only the range's commit messages for intent.

This synthesis ran no gate. Statements about which test would go red come from the skeptics' in-memory probes or from reading the source, as each item says.

## Review shape

Intensity full, raw 4, confirmed 4, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |

Adjudicated tally by item: 3 items, 0 BLOCKER, 0 HIGH, 2 MEDIUM, 1 LOW.
Adjudicated tally by raw confirmed finding: 4 findings, 0 blocker, 0 high, 3 medium (ids 1, 3, 4), 1 low (id 2).
The tallies differ because item M1 holds findings 1 and 3, which two lenses raised on one defect.
Every finding keeps its binding grade.
No refuted finding was shown, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 3 judged sound, 0 judged UNSOUND, 1 judged INSTANCE-ONLY (it cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 0 RE-GRADED by the skeptic.
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: neither `specs` nor `context` was supplied, so the lenses had only the range's commit messages.
- Checklist: 36 items acquired by the harness from `--for-diff de682d1fd09700229b22b59c4d6bcc3cd567607b..55f16d930810d97f4e5dc883141aadc79b69be99`, each assigned to exactly one of 5 lenses: security 8, correctness 7, seams 7, verification 7, intent 7.
- By design: none supplied — no caller byDesign and a block of 0.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 36 class slugs were handed, and 258 leg names were read from `tools/gate-legs.json`.

No lens or skeptic batch died and no finding is outstanding, so this run is complete.

## Items

### M1 (MEDIUM, findings 1 and 3): no committed roles test covers an `answers:` line in a `key: value` return

**Where:** three guards, and the test arm that misses them.

- `tools/roles/roles_lib.py@f46cad38:1990`: `check_return` adds `answers` to the fields of its first read.
- `tools/roles/roles_lib.py@f46cad38:1892`: `name != "answers"` in `extract_return_object` holds `answers` to one line.
- `tools/roles/handoff.py@8e38db26:1174`: `read_framing` adds `answers` to the prompt writer's template.
- `tools/roles/render_agents.py@409fa834:985`: the `opening` that arm 24's four new lines-form plants share, which carries no `answers:` line.

**What is wrong:** A return written as `key: value` lines ends a text field at the next line that names a known field. The three guards make `answers:` such a field and keep it to one line. No plant in the roles kit's tests hands back that shape:

- Arm 22's only `answers` plant, `return-answers-mismatch`, is fenced JSON.
- Arm 22's new `return-one-line` case has no `answers` field.
- The returns in adopter arm 43 are JSON too.

The spec's `New arm:` lines cover AC1 to AC3 only. AC4, the criterion for this behaviour, was observed once by `probe.py`, a scratch script that was never committed.

**Consequence:** The shipped code is correct today, but these guards can regress while the roles self-test stays green. The skeptics removed each guard in memory:

- Without the entry at `tools/roles/roles_lib.py@f46cad38:1990`, a lines-form return that names another work order is accepted.
- Without the entry at `tools/roles/handoff.py@8e38db26:1174`, the `answers:` line joins the framing's `nostop` value and would land in `### framing:no-stop` of the hashed task.
- Without `name != "answers"`, an `answers:` line followed by prose above `rule:` gives a false `answers` defect.

The work order itself asks for an `answers:` line, so the shape is ordinary.

The third guard is partly held elsewhere. Both skeptics found that `tools/loop/placement.py` places a refusal with an `answers:` line, so the `loop placement fixtures` leg should go red without that guard. One based this on a probe of its `return-refused` case, the other on reading its `refusals` case. Nothing found in either kit holds the other two guards.

**Fix, finding 3 (judged SOUND by the skeptic):**

1. In arm 22 of `render_agents.py`, add three lines-form plants run through `check_return('gov-prompt-writer', text, root, order)`. A matching `answers:` line gives no defect. A mismatched sha gives one defect starting `answers — `. A refusal with `answers:` and then a prose line above `rule:` gives none.
2. In arm 24, add a framing whose last line is a matching `answers:` line, and assert that the no-stop block is exactly `Stop.`.
3. See each red by removing, in turn, the entry at `tools/roles/roles_lib.py@f46cad38:1990`, the condition at `:1892` and the entry at `tools/roles/handoff.py@8e38db26:1174`.

**Fix, finding 1 (finder's proposal judged INSTANCE-ONLY; this is the skeptic's class-level fix):**

1. Keep the finder's two arm 24 plants. A framing ending in its own `answers:` line renders `### framing:no-stop` as exactly `Stop.`. One naming another task-sha exits 1 naming `the work order this agent was handed`.
2. Keep the finder's arm 22 plant for a refusal whose `remedy` wraps.
3. Add an arm 22 plant for the one-line rule. Call `extract_return_object` on `outcome: refused\nanswers: <path> task-sha=<12 hex>\nrule: r\nremedy: do x\nactor: driver`, under the prompt writer's template plus `("answers", "text", True)`. That shape names no `rule`. Expect `answers` to equal `<path> task-sha=<12 hex>` alone.
4. Stage dropping `and name != "answers"` against the plant in step 3, and the two dropped `answers` reads against the arm 24 plants.

The finder's proposal, steps 1 and 2 alone, cures the cited instance only. None of its three plants goes red when `name != "answers"` is dropped.

The two fixes overlap. One set of plants can serve both, provided each of the three guards is seen red by a roles plant.

**Left-shift gate suggestion:** The plants belong in the existing `roles render selftest` leg. For the class, `observed-by-claim-no-arm-discharges` should ask at spec time that every acceptance criterion name a committed arm. A criterion observed only by a scratch script should be recorded as having no standing check.

### M2 (MEDIUM, finding 4): no test exercises a prompt writer's refusal through `read_framing`

**Where:** `tools/roles/handoff.py@8e38db26:1175`, the branch through line 1182 for a return whose outcome is not `framed`.

**What is wrong:** This diff split one read into two. The first read now uses the template plus `answers`, so on a refusal it finds only `outcome`. A second read, under the refusal arm's fields, recovers `remedy` for the message. Every arm 24 plant (`pw1` to `pw14`, `rs1`) carries `outcome: framed`, so no test reaches this branch. The diff also makes `check_return` refuse a lines-form refusal whose `remedy` wraps onto a second line. No committed test holds that change either, because adopter arm 43 builds its refusals as JSON.

**Consequence:** The shipped code is correct for a plain refusal. If the second read were dropped or given the wrong fields, the driver would see `it gave no remedy` in place of the one line that says what to do. If a wrapped `rule` or `remedy` went back to losing its tail silently, nothing would report it. Every self-test would stay green in both cases.

**Fix (judged SOUND by the skeptic):** Add two plants to arm 24.

1. Hand back `outcome: refused\nrule: r\nremedy: do x\nactor: driver`, and assert exit 1 with `not framed: do x`. See it red by deleting the second `extract_return_object` read.
2. Hand back the same refusal with `remedy` wrapped onto a next line, and assert exit 1 naming `remedy — `. See it red with `roles_lib.py` put back to `0696757dd3`.

**Left-shift gate suggestion:** Hold both plants in the `roles render selftest` leg. A checklist question covers the class: when a diff changes how a return is read, does a plant hand back each outcome the role may return, in each form the reader accepts?

### L1 (LOW, finding 2): a refusal message can show the `answers:` line as part of the remedy

**Where:** `tools/roles/handoff.py@8e38db26:1179`, the second read in `read_framing`.

**What is wrong:** The second read's fields are the template's plus `rule`, `remedy` and `actor`, without `answers`. Under this diff's new continuation rule, a line that names no known field joins the text field above it. An `answers:` line directly after `remedy:` therefore becomes part of `remedy`. The skeptic reproduced it: the read gave `do x\nanswers: memory/builds/fxFix/prompts/p.md task-sha=bbbbbbbbbbbb`, where the code before this diff gave `do x`. The first read of the same reply, five lines above, does know `answers`, so the two reads disagree.

**Consequence:** The driver sees `not framed: do x` followed by the work-order line, as if that line were part of the remedy. The render still refuses correctly, and only the message text is wrong.

**Fix (judged SOUND by the skeptic):** Add `("answers", "text", True)` and `arm["optional"]` to the second read's fields, so that no arm line can join `remedy`. Cover it with an arm 24 plant that has `remedy` immediately before `answers`. The skeptic's probe of this fix gave `do x`, also with a `breaker` or `count` line between the two. The other reads that can meet a refusal already name these fields, so no other instance is left.

**Left-shift gate suggestion:** The arm 24 plant holds the instance in the `roles render selftest` leg. For the class, build the refusal's field list in one helper that every refusal read calls, so that one read cannot omit a field the others know.

review-shape kind=diff-review round=1 intensity=full at=synth raw=4 confirmed=4 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=3 low=1 agents=10 out-tokens=58437 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | seams | tools/roles/render_agents.py@409fa834:985 | medium | medium | confirmed | True for two of the three reverts; the third is overstated. I read arms 22 and 24 of render_agents.py at the head. No lines-form plant carries an `answers:` line, and the only `answers` plant, `return-answers-mismatch`, is fenced JSON. The spec's two `New arm` lines cover AC1, AC2 and AC3, so AC4 rests on the scratch probe.py. I loaded roles_lib.py in memory with reverts applied. (1) With `+ [("answers", "text", True)]` dropped in check_return, a framed lines return naming another task-sha gives no defect, where the head names the mismatch. (2) Reading under the template alone, as tools/roles/handoff.py@8e38db26:1174 would after its revert, gives nostop = `Stop.\nanswers: <path> task-sha=...`, which would land in `### framing:no-stop`. I found no plant elsewhere under tools/ that exercises a prompt writer's lines return with `answers`, so both reverts stay green. (3) Dropping `and name != "answers"` does leave arms 22 and 24 green, but it does not ship under a green bar. The loop leg `loop placement fixtures`, case `return-refused`, shape `lines`, places a refusal with `answers` above `rule` through check-return-file. Under that revert I saw the value swallow the rule, remedy and actor lines and be refused as malformed, so that case would red. That revert also causes neither consequence the finding names. Grade: a missing regression plant over code that is correct today. Fix: its two arm 24 plants red reverts 1 and 2. None of its three plants reds revert 3: in all of them the line after `answers` is absent or names a field of the shape read, and my probe gave the same results at the head and under that revert. So its statement that each revert would be seen red is wrong, and the roles kit's own arms stay blind to the `answers` one-line rule. | instance | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 2 | seams | tools/roles/handoff.py@8e38db26:1179 | low | low | confirmed | Reproduced against the code. The refusal re-read at tools/roles/handoff.py@8e38db26:1179 passes the template plus rule/remedy/actor, without `answers`. For `outcome: refused / rule: r / actor: driver / remedy: do x / answers: <path> task-sha=...`, check_return with that work order returned [], so the read is reached. The re-read's shape then gave remedy = 'do x\nanswers: memory/builds/fxFix/prompts/p.md task-sha=bbbbbbbbbbbb', which goes into the `not framed:` message. The base read used the same shape, but its extract_return_object took one line per field, so this diff's continuation rule introduced the defect. The render refuses either way and only the message text is wrong, so it is low. Fix: adding `answers` and arm['optional'] to this shape gave remedy 'do x' in my probe, for `answers` directly after remedy and for a `breaker` or `count` line between them. The other reads that can meet a refusal (check_return's refusal read, print_refusal_route) already name `answers` and the optional fields, so no other instance is left. | sound | - | class:invariant-held-on-one-admission-path |
| 3 | verification | tools/roles/roles_lib.py@f46cad38:1990 | medium | medium | confirmed | Confirmed for two of the three guards; the third is covered incidentally in another kit. I replayed in-memory mutants of roles_lib.py. (1) Without the `answers` addition at :1990, a lines-form prompt-writer return naming another task-sha goes from one `answers` defect to `[]`. (2) Without `name != "answers"` at :1892, a refusal with `answers:` then prose above `rule:` gains a false `answers` defect. (3) Reading a framing under the template alone (tools/roles/handoff.py@8e38db26:1174 without its entry) gives nostop `Stop.\nanswers: memory/p.md task-sha=bbbbbbbbbbbb`. Shortened versions of the four committed framed-lines plants give identical results at head and under both roles_lib mutants, with and without the `answers` entry. None of them, nor return-one-line, carries an `answers` line. Arm 22's return-answers-mismatch is JSON, and so are adopter arm 43's returns. The spec's `New arm:` lines cover AC1 to AC3; AC4 rests only on the uncommitted probe.py. The behaviour comes from this diff: the ledger records `other-order` and `wrapped` as MISS before the edit. ANSWERS_LINE asks agents for the line, so the shape is ordinary. One overstatement: the :1892 guard is not wholly unheld. The `refusals` case in tools/loop/placement.py (:1612) writes an `answers:` line followed by `a sentence with no key` and expects `is no key: value`. Under that mutant the value stops matching ANSWERS_VALUE_RE, so by reading the code that case would go red in the loop kit's leg. The roles self-test still would not, and nothing I found covers :1990 or tools/roles/handoff.py@8e38db26:1174: check_return_file derives the work order from the return's own `answers`, so it cannot see a mismatch. Medium because the shipped behaviour is correct and only its regression protection is missing. The fix holds: the replay shows each proposed roles_lib plant passing at head, with the mismatch and refusal plants changing under their mutants, and the arm 24 assertion separates the read with the `answers` entry from the read without it. Together they cover all three guards and change only tests. | sound | - | class:observed-by-claim-no-arm-discharges |
| 4 | verification | tools/roles/handoff.py@8e38db26:1175 | medium | medium | confirmed | Observed at 55f16d9308. The diff rewrote read_framing so the first read uses the template plus `answers`, and only a second extract_return_object call under the arm's fields recovers `remedy`. At the base a single read did both, so the new way to lose `remedy` comes from this diff. `git grep 'not framed'` over tools finds only the raise site and an unrelated runlog line. In render_agents.py arm 24, every plant (pw1 to pw14, rs1) carries `outcome: framed`; arm 22's new return-one-line cases hold no refusal; adopter arm 43 builds every refusal with json.dumps. Only the spec's scratch probe.py has `refused` and `wrapped` cases, and it is not a committed leg. I ran the committed functions on a refusal in lines: the first read returns only {'outcome': 'refused'}, with lines 2, 3 and 4 left out. Dropping the second read would therefore print `it gave no remedy`. With a wrapped remedy, check_return now reports `remedy — ...`, while roles_lib.py at 0696757dd3 returns no defect; no committed test holds that change. The shipped code is correct today, so the effect is contained to an unguarded regression. Fix: the first plant passes check_return and reaches the raise, and it reds if the second read is deleted. The second plant reds with the old roles_lib.py, because the old reader accepts the refusal and the message then reads `not framed: do x`, without `remedy — `. `rule` and `remedy` share one reader and one check_refusal_arm branch, so the pair covers both named behaviours. | sound | - | gate:roles render selftest |
