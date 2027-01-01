**Serves:** diff-review TOOL-aLeanOrder-1
**Caused-by:** TOOL-aLeanOrder-1

# aLeanOrder — Tier-2 diff review of TOOL-aLeanOrder-1, round 1

*2026-12-27. Subject: the order a `gov-spec-writer` gets over an unfilled scaffold. It now says it is complete, holds the form of a spec, sets a call budget and leaves the checks to its dispatcher. The code is `render_scaffold_texts` in `tools/roles/handoff.py`, the role text, arms 24 and 79, and two help pages. The build's results record was judged against its own tables. Roles: finders gov-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer. Intent: 1 spec document. By design: the caller's byDesign. Checklist: 46 items, acquired by the harness from the diff, each assigned to exactly one lens (security 10, correctness 9, seams 9, verification 9, intent 9).*

**Range reviewed: `ecb1e197e719c705c724a65dfb7630a1c95d0523...8b3387b8b8e3f9d5d24e7461a3c9bfd007b41a13`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER. Two raw findings, both in one item, are HIGH.

Fix H1 first: the order tells a spec writer to sign the owner's decisions as delegated, even while the owner attends.

On the three questions the review was asked to weigh above all:

- **Do the dispatchers run the checks taken off the agent?** No confirmed finding names a dispatcher that skips them. M1 is the gap beside it: a spec stopped at the call budget comes back looking finished, and no dispatcher page says what to do with it.
- **Do the form lines agree with the template and the hygiene checks?** Not in four places: open questions (H1), gates (M2), scope (M3) and the header (L1). Arm 79 cannot see drift in two of the lines (M5).
- **Do the conditions fail safe in an adopter repository?** The conditions never read who may settle a fork, so an adopter whose policy parks or stops on an owner's question gets the same wrong order (H1).

The verdict rests on source reading and small probes. The synthesis ran no gate and no suite.

## Review shape

Intensity full, raw 19, confirmed 18, refuted 0, merged 1, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 5 | 4 | 0 | 1 | 0 | 0 | 1.00 |
| seams | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 5 | 5 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 11 items, 0 BLOCKER, 1 HIGH, 5 MEDIUM, 5 LOW.
Adjudicated tally by raw confirmed finding: 18 findings, 0 BLOCKER, 2 HIGH, 7 MEDIUM, 9 LOW.
Every finding keeps its binding grade.

Run integrity: lenses 5/5 returned, 0 DIED.
Skeptic batches 5/5 returned, 0 DIED.
0 contradictory verdicts were demoted to unverified, 0 orphaned duplicate refutations were demoted to unverified, 1 duplicate refutation was counted as a merged confirmation, 0 spurious verdicts were discarded, and there were 0 duplicates.
Fixes on confirmed findings: 15 judged sound, 1 judged UNSOUND, 2 judged INSTANCE-ONLY (they cure the cited instance and leave its class standing), 0 with none proposed, 0 NOT JUDGED.
Severity on confirmed findings: 0 UNGRADED by the skeptic, 2 RE-GRADED by the skeptic (findings 12 and 13, from medium to low).
Unverified findings: 0 answered UNCERTAIN by a skeptic, 0 with no usable verdict.
Lens notes: none supplied, so every lens ran on the kit's generic brief.

Twins: none, since no finding was refuted. The merged finding is 4, a duplicate of 1 (M1).

## Items

Each address is pinned to the file's blob at the reviewed sha. The results record is `memory/builds/aLeanOrder/build/2026-12-27-build-TOOL-aLeanOrder-1-trial-results.md`, shortened below to `trial-results.md`.

The unit's spec lists every departure of the shipped texts from the tested ones. H1, M1, M2, M3, M4 and L1 each reword one of those texts, so each fix owes that list a line.

### H1 — The order makes the spec writer sign the owner's decisions as delegated

**HIGH** · findings 7 (high), 16 (high) · `tools/roles/handoff.py@dc6f7f49:606`

**What is wrong.** The Open questions line of `CLOSING_TEXT` allows `none`, or a fork already marked `RESOLVED (agent, <date>, delegated)`. `render_scaffold_texts` (`tools/roles/handoff.py@dc6f7f49:1507`) adds that line without reading whether the owner attends or what the policy says about an owner's question. The role text has a second outcome: a fork is held as `handoff.py owner-question --kind fork` answers. The order removes it, because its opening says the order wins where the two differ, and the form lines say they "are all of it".

In this checkout that command prints `owner · owner-turn queued`, so an unresolved fork is the right form here today. The build method's M3 sends forks to the owner when there is no mandate. `memory/TEMPLATE-SPEC.md` section 8 allows the agent's mark only under one.

**Consequence.** In an attended build, or where the policy parks or stops on an owner's question, a writer that meets an owner's fork records it as settled under a delegation nobody gave. The mark is valid in form, so the plan grades the spec READY instead of FORKED, and the owner is never asked. The spec's listed departures do not cover this. It takes a scaffold order, a fork that belongs to the owner, and an owner attending or such a policy.

**Fix (both judged SOUND).** Choose the line from the answer `resolve_owner_question` gives for a fork in this build.

- For `resolve`, keep today's shape.
- For any other answer, give the unresolved shape, `- **F1** — <question> (a) <option>. (b) <option>. Recommended: (a) — <why>.`, and tell the writer to name the open fork in `summary`.
- Where the reader raises because no policy kit answers, use the unresolved shape and do not refuse the render.

**Left-shift gate.** An arm 79 case (leg `roles adopter self-test`) that renders with the owner attending and requires a text with no `delegated` shape. It is red on today's line.

### M1 — A spec stopped at the call budget comes back as a finished one

**MEDIUM** · findings 1 (medium), 8 (medium) · `tools/roles/handoff.py@dc6f7f49:615`

**What is wrong.** `BUDGET_TEXT` tells the writer at call 30 to return what stands, with `summary` opening `blocked:`. The only return object the order shows (`tools/roles/handoff.py@dc6f7f49:611`) has `"outcome": "done"` and the unit in `authored`. No program looks for `blocked:`, and neither `help/roles.md` nor `tools/roles/README.md` mentions it. `roles_lib.check_return` found no defect in such a return.

**Consequence.** A dispatcher that reads the structured fields takes an unfinished spec as authored. The `blocked:` text may also displace the summary that carries the owed `--run-checks` command. The effect is contained: that command and the commit hook refuse a spec that still holds a `<fill:` slot. A spec with every slot filled but its design unfinished passes both.

**Fix (both judged SOUND).** Have the budget stop return `authored` empty and the unit in `refused` as `<unit> · blocked: <what is missing and what it needs>`. The `done` arm already admits that, and the role text already defines it. State in `help/roles.md` step 5 and `tools/roles/README.md` what the dispatcher does with it.

**Left-shift gate.** An arm 79 assertion that the budget text names the `refused` field, seen red with today's wording.

### M2 — The Gates line has no answer when no leg qualifies

**MEDIUM** · findings 2 (medium), 17 (medium) · `tools/roles/handoff.py@dc6f7f49:604`

**What is wrong.** The line asks for every leg that `--legs-for <file>` prints without the word `broad`. That set can be empty:

- `help/roles.md` and the root `README.md` print `no guarded leg`.
- For `tools/roles/README.md` every leg printed is marked `broad`.
- A unit whose files are all new gets exit 2 and a refusal.

The query never names the legs that carry no guard, which are 163 of 260 (PINNED, 2026-12-27). The tested text named another place to look, and the shipped one dropped it.

**Consequence.** A writer who follows the line for a help-only or docs-only unit leaves the Gates section without a leg, and `check-spec-tokens.py` refuses that. The order also forbids the template and the checker, so the writer cannot learn that one leg is always owed. The cost is a round trip, or a guessed leg.

**Fix (finding 2's judged SOUND; finding 17's REJECTED, and the skeptic's correction stands here in its place).** Add the empty case to the line. Where the command prints no leg without `broad`, or refuses because every path is new, the writer names at least one leg that grades the touched files, copied from a `name` in the gate-leg manifest the checker reads. Render that manifest's path into the text, `tools/gate-legs.json` here. Say that a leg with no guard is fine and that the line is never empty.

**Left-shift gate.** An arm 79 case whose touched file has no guarded leg. Today the arm types `real leg` into the slot and never runs the command.

### M3 — The Scope line leaves out the readers clause that check 25 demands

**MEDIUM** · finding 3 (medium) · `tools/roles/handoff.py@dc6f7f49:597`, the Scope line at 600

**What is wrong.** The order says to read no template and that its form lines "are all of it". Hygiene check 25 asks one thing more: a scope item that retires, removes or replaces a backticked name must carry a `**Readers:**` clause with a by-name and a by-value half. `memory/TEMPLATE-SPEC.md` section 2 states the rule. Neither the order nor the role text does.

**Consequence.** A writer whose unit retires a name follows the order exactly and returns a spec the check refuses. Such units are common, and neither the replayed tasks nor the fixture holds one. The effect is contained, because the refusal prints its remedy and the same agent can apply it.

**Fix (judged SOUND).** Extend the Scope line: an item that retires, removes or replaces a backticked name adds `**Readers:** by name: <readers that spell it, or READER NOT IN TREE and why> by value: <readers of its value, or NO VALUE READERS and why>`.

**Left-shift gate.** Add a retiring scope item to arm 79's fill and grade it with `check-memory-hygiene.sh --only 25 --spec`.

### M4 — The return object fixes `establishes` as an empty list

**MEDIUM** · finding 9 (medium) · `tools/roles/handoff.py@dc6f7f49:611`

**What is wrong.** The return object to copy holds `"establishes": []` as a literal. The role asks for rows there, among them a `repair` row for a false handed fact the writer corrected and went on from. The order wins where the two differ.

**Consequence.** A writer that copies the object drops its rows. `handoff.read_return_repairs` reads repairs from those rows or from a `contradicted` return, so the correction never reaches the next order. An empty list is valid, so nothing reports the loss. The return schema printed after the form lines still shows the row pattern and the other outcomes, which limits the effect.

**Fix (judged SOUND).** Make the list a slot, for example `"establishes": [<rows by the schema below, or none>]`. Add one sentence: a false handed fact is still returned as a `repair` row or a `contradicted` return.

**Left-shift gate.** An arm 79 assertion that the text does not fix the list as empty.

### M5 — Arm 79 never reads two of the form lines it claims to hold

**MEDIUM** · finding 11 (medium) · `tools/roles/adopt-roles.test.sh@565658cc:6661`

**What is wrong.** The arm's `fill` takes only the Header, Scope, Acceptance and Open questions lines from the order. It fills the Gates and Files touched slots with hard-coded values. The spec's S5 says the lines cannot drift from the template unseen, and the arm's comment names a form line cut from `CLOSING_TEXT` as a failing case. The arm's list of what it does not check omits the gap.

**Consequence.** The Gates line can be deleted, or its `--legs-for` misspelled, and the arm stays green. That line holds the one command the agent is told to run. Only test coverage is affected today, since the shipped line names a real flag.

**Fix (judged SOUND).** Build the Gates section from the Gates line. Run its printed `--legs-for` command over a tracked fixture path and require exit 0, then place the `New arm:` shape with `AC1` as its id. Take the Files touched bullet from its line too, and fail when any expected form name is absent. The other way is to narrow the claims in S5, section 7 and the comment, and list both lines as unchecked.

**Left-shift gate.** The repaired arm is the gate. See it red with the Gates line cut, and red with `--legs-for` misspelled.

### L1 — The Header line keeps a stale date

**LOW** · finding 10 (low) · `tools/roles/handoff.py@dc6f7f49:599`

**What is wrong.** The line says OPEN becomes SPECCED "and nothing else on that line changes". `memory/TEMPLATE-SPEC.md` says the date is the last-change date and that a pure status flip moves it.

**Consequence.** A scaffold filled on a later day keeps the scaffold's date, and the units table shows it under `Last change`. No check refuses it. Only a displayed date is wrong.

**Fix (judged SOUND).** Say: the status OPEN becomes SPECCED and the date becomes today's; nothing else on that line changes.

**Left-shift gate.** Have arm 79 fill a scaffold dated before the fill and check that the date moved.

### L2 — Nothing guards the role sentences that let the order win

**LOW** · finding 12 (low; its finder said medium) · `tools/roles/agents/gov-spec-writer.agent.md@af51ca45:32`, the second sentence at 50

**What is wrong.** Two sentences of the role text hand its duties over to an order that says it is complete. By the spec's own reasoning, without them the role outranks the order. No suite, checker or arm reads them, and AC6 was a one-time grep. The replayed agents did not have them in front of them either.

**Consequence.** A later edit can drop either sentence with every check green. The writer would then be told both to run its four gates and to run no checker. Nothing is wrong in the shipped text.

**Fix (judged SOUND).** Assert that the shipped `gov-spec-writer` body carries both sentences while `handoff.COMPLETE_TEXT` exists. Keep the key phrase in one constant that both sides are compared with.

**Left-shift gate.** That assertion, in arm 79 or a role check, seen red with either sentence removed.

### L3 — One condition of the helper has no case, though the comment and the ledger say each has

**LOW** · finding 15 (low) · `tools/roles/adopt-roles.test.sh@565658cc:6574`

**What is wrong.** The comment says "Six cases, one per condition of `render_scaffold_texts`". The condition that an order names one unit, `not unit`, has none. The ledger's AC5 row says each condition was dropped alone and each turned its own case red.

**Consequence.** Dropping `not unit` turns nothing red. Behaviour is unaffected, because `resolve_unit_spec` finds no spec for a missing unit anyway. The claims are overstated.

**Fix (judged SOUND).** Remove the redundant clause. Otherwise add a `no-unit` case, and correct the comment and the ledger row to say the clause is redundant with `resolve_unit_spec`.

**Left-shift gate.** The `no-unit` case guards the behaviour if `resolve_unit_spec` changes. It stays green with the clause dropped, so it does not guard the clause.

### L4 — The record counts six lean runs of s3 where its tables hold four

**LOW** · findings 5 (low), 13 (low; its finder said medium), 19 (low) · `trial-results.md@42949a9c:206`

**What is wrong.** The record says "none of the six lean runs" found s3's hidden hole. Its tables hold four such runs: two under `s3 lean` in round 3 and two under `s3 shipped` in round 4. The next bullet's "Eight runs do not settle it" has the same fault, since the tables give ten.

**Consequence.** The evidence on whether a shorter order misses deep defects looks half as large again as it is. Every lean run still missed the hole.

**Fix (finding 13's judged INSTANCE-ONLY, and the skeptic's class-level fix is this one; findings 5 and 19 judged SOUND).** Change `six` to `four`, and `Eight runs` to `Ten runs`. The finder's proposal in 13, to change `six` alone or add the missing rows, cures the cited instance only.

**Left-shift gate.** None fits prose over a table. Name the rows counted beside the count, so a reader can check it.

### L5 — Five means in the record do not follow from its own rows

**LOW** · findings 6 (low), 14 (low), 18 (low) · `trial-results.md@42949a9c:48`, rows 48 to 50

**What is wrong.** The table "What each role needs" names round 1 as its source. Five of its means do not come out of the rows of round one:

| Mean | Printed | From the rows |
|---|---|---|
| Builder calls with the paperwork | 40.9 | 40.0 |
| Builder calls with the long order | 35.9 | 35.6 |
| Builder calls with "This order is complete" | 27.1 | 28.0 |
| Spec writer, off-job calls with the paperwork | 18.8 | 18.9 |
| Spec writer, off-job calls without it | 13.3 | 13.5 |

**Consequence.** The gain that "This order is complete" gives a builder is 4.1 calls and not 5.0. No conclusion changes direction. A later unit on the builder's order would quote the wrong figures.

**Fix (finding 6's judged INSTANCE-ONLY, and the skeptic's class-level fix is this one; findings 14 and 18 judged SOUND).** Recompute every mean of the table from its rows and correct all five. If a re-run replaced a row after the means were taken, correct the row instead. The finder's proposal in 6, to correct the three builder figures, cures the cited instance only.

**Left-shift gate.** None fits a hand-written table. Print the summary with one script from the per-run rows, and keep the script with the trial's instruments.

review-shape kind=diff-review round=1 intensity=full at=synth raw=19 confirmed=18 refuted=0 merged=1 unverified=0 blocker=0 high=2 medium=7 low=9 agents=11 out-tokens=83814 trigger=owed shape=- efforts=- role-sha=-
review-round round=1 limit=3 prior=- count=2 state=CONVERGING

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/roles/handoff.py@dc6f7f49:615 | medium | medium | confirmed | Read handoff.py BUDGET_TEXT and CLOSING_TEXT. The only return object the order shows is outcome done with the unit in `authored`, and the budget stop changes only `summary`. The printed return schema's done arm leaves `summary` as a free string, so that return validates. My grep for `blocked:` over tools/roles, tools/hooks, tools/workflows, help/roles.md and skills matches only line 615, and neither changed dispatcher page (help/roles.md step 5, tools/roles/README.md) says what to do with it. The effect is contained: the owed --run-checks and the commit hook refuse a spec that still holds `<fill:` slots, so only a spec that is filled but unfinished in substance passes. Neither the spec's section 3 nor its section 4 discloses this. The fix uses `refused`, which the role text already defines as a unit with its reason, so it breaks no caller. | sound | one-value-field-records-a-mixed-outcome | class:one-value-field-records-a-mixed-outcome |
| 2 | correctness | tools/roles/handoff.py@dc6f7f49:604 | medium | medium | confirmed | Re-ran the query. `--legs-for help/roles.md` prints `no guarded leg`; for tools/roles/README.md every leg is marked broad; an all-new path exits 2 with REFUSING; and the tool says 163 of 260 legs carry no guard. check-spec-tokens.py then reds `legline` when section 7 contributes no leg name, and the conf arms that cutoff at 2026-09-08. The Gates form line gives no answer for the empty case. The tested text pointed at `--list` for doubt and the shipped one dropped it. Arm 79 fills the slot with the typed `real leg`, so it cannot see the gap. The effect is contained to a red at the owed check and a send-back, or an ill-chosen leg. The fix states the empty and refused cases and adds an arm for them. | sound | - | class:procedure-omits-a-step-its-gate-demands |
| 3 | correctness | tools/roles/handoff.py@dc6f7f49:597 | medium | medium | confirmed | TEMPLATE-SPEC.md section 2 (line 462) requires `**Readers:**` with by-name and by-value halves on any item that retires a name. Check 25 in check-memory-hygiene.sh grades it on every live spec, with no cutoff of its own. The Scope form line omits it, the text says `These lines are all of it` and forbids reading the template, and a grep for Readers in .claude/agents/gov-spec-writer.md finds nothing. A unit that retires, removes or replaces a backticked name is common, so the case is reachable. The effect is contained because the refusal message prints the remedy and the same agent can fix it. The fix states the clause, and `--only 25 --spec` is an admitted form of the checker. | sound | - | class:procedure-omits-a-step-its-gate-demands |
| 4 | correctness | tools/roles/handoff.py@dc6f7f49:615 | medium | - | refuted | duplicate of id=1. It reports the same contradiction at the same line: the budget stop in BUDGET_TEXT against the fixed `done`/`authored` return in CLOSING_TEXT, with the same consequence and the same remedy through `refused`. The claim itself holds. Its added point is that the `blocked:` summary may displace the owed command, which is part of the same conflict. | sound | - | - |
| 5 | correctness | memory/builds/aLeanOrder/build/2026-12-27-build-TOOL-aLeanOrder-1-trial-results.md@42949a9c:206 | low | low | confirmed | I read every table in the record. The only s3 lean-order rows are 's3 lean' (34, 33) in Round 3 and 's3 shipped' (26, 24) in Round 4, which is four runs. The medium-effort table has no s3 row, and none of the runs listed as not counted is said to be an s3 run. Line 206 says six. The first proposed wording matches the tables. | sound | rate-quoted-without-its-denominator | class:hand-typed-count-of-an-enumerated-population |
| 6 | correctness | memory/builds/aLeanOrder/build/2026-12-27-build-TOOL-aLeanOrder-1-trial-results.md@42949a9c:48 | low | low | confirmed | I recomputed from the 16 builder rows of Round 1. Own close is 320/8 = 40.0 (the record says 40.9), long order is 285/8 = 35.6 (35.9), and with 'complete' is 224/8 = 28.0 (27.1). The opposite sides reproduce: 20.1, 24.5 and 32.1. No other population is stated for these cells, and no ranking changes. The fix leaves two figures of the same class in the same table: the spec writer's off-job means, printed as 18.8 and 13.3, compute to 151/8 = 18.9 and 108/8 = 13.5. | instance | rate-quoted-without-its-denominator | class:hand-typed-count-of-an-enumerated-population |
| 7 | seams | tools/roles/handoff.py@dc6f7f49:606 | high | high | confirmed | CLOSING_TEXT allows only `none` or a fork marked `RESOLVED (agent, <date>, delegated)`. render_scaffold_texts tests role, unit, item, checker and scaffold marker, and never attendance or the policy answer. In this checkout `handoff.py owner-question --kind fork` prints `owner · owner-turn queued`. TEMPLATE-SPEC section 8 allows the agent mark only under a mandate, `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority` sends forks to the owner without one, and SKILL.template.md sends an attended run's fork to the owner. The role text still says to hold a fork as owner-question answers, but COMPLETE_TEXT says the order wins where they differ and CLOSING_TEXT says 'These lines are all of it'. The mark satisfies both section 8 readers, so an owner's decision can be signed as delegated and the spec grade READY. The spec's listed departures do not cover the attended case. The fix uses the existing readers derive_attended and resolve_owner_question. Keeping the RESOLVED shape only for `resolve` also covers the park and stop values; a reader that raises must take the unresolved shape too. | sound | - | class:restated-rule-drops-its-other-arms |
| 8 | seams | tools/roles/handoff.py@dc6f7f49:615 | medium | medium | confirmed | BUDGET_TEXT orders a stop at call 30 with `summary` opening `blocked:`, while the only return object given is `outcome: done` with the unit in `authored`. I ran roles_lib.check_return for gov-spec-writer over that object with summary 'blocked: no x' and it returned [], no defect. A grep for `blocked:` over tools/roles, tools/loop, tools/runtime, tools/workflows and help finds no consumer, only this text and an unrelated comment in gate-guard.js. The README and help additions do not mention the form. The effect is contained: a dispatcher that reads the summary sees it, and check 12 catches unfilled slots. For the fix, the same object with an empty `authored` and the unit in `refused` with its reason also returned [], and the role text already defines `refused` for a unit that was not authored. | sound | - | class:one-value-field-records-a-mixed-outcome |
| 9 | seams | tools/roles/handoff.py@dc6f7f49:611 | medium | medium | confirmed | CLOSING_TEXT in tools/roles/handoff.py ends 'Return one JSON object, and nothing after it' with a literal "establishes": []. COMPLETE_TEXT says 'where the two differ this order wins', and the role file adds that the order decides 'what you return'. The role's Return section wants establishes rows, repair rows included, and handoff.read_return_repairs collects repairs only from a contradicted return or those rows. check_return accepts an empty list, so a dropped repair is silent. Two parts are overstated: alreadyPresent and refused are literals too, and the `### return-schema` block that follows still shows the row pattern and the refused, probe and contradicted arms. The schema accepts [], so the conflict stands. The literal came from the tested text, but no by-design entry covers its effect. The fix opens the list and restates the repair and contradicted routes; the schema block already carries the other arms. | sound | - | class:two-answers-to-one-question |
| 10 | seams | tools/roles/handoff.py@dc6f7f49:599 | low | low | confirmed | The Header line in CLOSING_TEXT reads 'the status OPEN becomes SPECCED, and nothing else on that line changes'. memory/TEMPLATE-SPEC.md@d04d3333:67-70 says to update the header in place on every state change, that the date is the last-change date, and that a pure status flip moves the date. A scaffold filled on a later day therefore keeps a stale date, and gen_build_index.py renders a 'Last change' column. Arm 79 scaffolds and fills in one run, and its fill only swaps the status word, so it cannot see this. The spec's section 4 lists the Header line as a departure from the tested text but does not address the conflict. Only a displayed date is wrong. The proposed wording matches the template and still fits the arm's 'status X becomes Y' regex. | sound | - | class:restated-rule-drops-its-other-arms |
| 11 | verification | tools/roles/adopt-roles.test.sh@565658cc:6661 | medium | medium | confirmed | I ran the arm's two regexes over handoff.CLOSING_TEXT. The shape regex returns [] for Files touched and Gates, and fill() asks only for Header, Scope, Acceptance and Open questions. fill() fills the gates and files slots from hard-coded 'real leg' and gate-legs.json, so cutting the Gates line or misspelling --legs-for changes nothing the arm grades. The spec's S5 says the lines 'cannot drift ... unseen', section 7 says the arm takes the shape 'from each form line', and the arm's comment names 'a form line cut from CLOSING_TEXT' as a failing case. The 'WHAT IT DOES NOT CHECK' list omits the gap. The effect is contained to test coverage, since today's Gates line names a real flag. The fix is workable: print_legs_for exits 0 for a tracked path with a parseable manifest and 2 when no path is tracked, and failing on any absent form name covers the class. | sound | observed-by-claim-no-arm-discharges | class:observed-by-claim-no-arm-discharges |
| 12 | verification | tools/roles/agents/gov-spec-writer.agent.md@af51ca45:32 | medium | low | confirmed | git grep over tools, .claude, help and skills finds the sentence only in the role source (lines 32 and 50) and its rendered copy (315 and 333). No suite, checker or arm reads it. Arms 24 and 79 read the handoff constants, never the role body, and AC6 is a one-time grep. The results record (lines 194-195) confirms the replayed agents did not have the sentence in front of them. The spec states that without it the level-5 role wins over the level-6 order. Nothing is wrong in the shipped text: this is a missing regression guard, and the order itself still says 'where the two differ this order wins'. An assertion that both sentences stand in the shipped role body, seen red with either removed, closes it. | sound | - | class:rule-stated-with-no-check-that-fails |
| 13 | verification | memory/builds/aLeanOrder/build/2026-12-27-build-TOOL-aLeanOrder-1-trial-results.md@42949a9c:206 | medium | low | confirmed | I read every table of the results record. s3 lean has two runs (34, 33) and s3 shipped has two (26, 24). No other lean s3 row exists, and none of the listed excluded runs is counted there. So `none of the six lean runs did, the shipped ones among them` should say four. It is an error in a record with no effect on behaviour, and the hole was still missed by every lean run. The nearby tally `Eight runs do not settle it` has the same fault: s1 gives 2 today + 2 lean and s3 gives 2 today + 2 lean + 2 shipped, which is ten. | instance | an-attested-count-must-count-what-the-grader-counts | class:hand-typed-count-of-an-enumerated-population |
| 14 | verification | memory/builds/aLeanOrder/build/2026-12-27-build-TOOL-aLeanOrder-1-trial-results.md@42949a9c:48 | low | low | confirmed | I recomputed the means from the 32 round 1 rows. Builder own close: 320/8 = 40.0 (record 40.9). Builder long order: 285/8 = 35.6 (35.9). Builder complete: 224/8 = 28.0 (27.1). Spec writer off-job, own close: 151/8 = 18.9 (18.8). Spec writer off-job, harness: 108/8 = 13.5 (13.3). The section says these come from round 1. The builder means 20.1, 24.5 and 32.1 do reproduce. No conclusion changes direction. | sound | an-attested-count-must-count-what-the-grader-counts | class:hand-typed-count-of-an-enumerated-population |
| 15 | verification | tools/roles/adopt-roles.test.sh@565658cc:6574 | low | low | confirmed | The arm's `render` always passes `TOOL-tFix-1`, and its cases are finished, fenced, item, builder, two-specs and no-checker. None exercises the `not unit` clause at tools/roles/handoff.py@dc6f7f49:1507. With the clause dropped, `resolve_unit_spec` with None looks for `# None — `, finds nothing and the helper returns `("", [])`, so nothing turns red. The comment `one per condition` and the ledger's AC5 line `dropped each condition of the helper alone, and each turned its own case red` are therefore overstated. Behaviour is unaffected because the clause is redundant. | sound | - | class:comment-claims-a-check-the-case-does-not-run |
| 16 | intent | tools/roles/handoff.py@dc6f7f49:606 | high | high | confirmed | CLOSING_TEXT allows `none` or `the one shape below`, which carries `RESOLVED (agent, <date>, delegated)`, and says `These lines are all of it`. COMPLETE_TEXT says the order wins where it differs from the role. The role's own bullet also allows a fork `held as handoff.py owner-question --kind fork answers`, so that outcome is overridden. `render_scaffold_texts` reads neither attendance nor the policy key. I ran `owner-question --kind fork --build aLeanOrder` and it printed `owner · owner-turn queued`. `resolve_owner_question` returns `owner` whenever the owner attends, and may return park-item, park-build or stop-run when away. `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority` says that with no mandate forks go to the owner, TEMPLATE-SPEC reserves the delegated mark for a standing mandate, and SKILL.template.md:92 sends an attended fork to AskUserQuestion. A fork written in the prescribed shape carries a valid mark and record, so the FORKED grader reads it READY and the hold is bypassed. The spec's listed departures and non-goals do not cover this. The path needs a scaffold order that meets an owner's fork while the owner attends or a park policy is set. The fix cures it for both cases; since `resolve_owner_question` raises where no policy kit answers, the helper should treat that as the unresolved shape and not refuse the render. | sound | - | class:restated-rule-drops-its-other-arms |
| 17 | intent | tools/roles/handoff.py@dc6f7f49:604 | medium | medium | confirmed | CLOSING_TEXT's Gates line in tools/roles/handoff.py names one source of legs: those `--legs-for` prints without `broad`. I ran it for help/roles.md and README.md and both print `no guarded leg`, so the set is empty for a docs-only or help-only unit. The same text forbids reading a template and running a checker. In check-spec-tokens.py, a Gates section with `not contributed` raises a `legline` hit at or after SPEC_LEGLINE_CUTOFF, which is 2026-09-08 here. The order's literal instruction therefore yields a spec the owed `--run-checks` reds. Arm 79 supplies a fixture `real leg`, so it does not see this. The effect is contained to a round trip or a guessed leg. The proposed fix does not work as written: I ran `--list` and it prints NEAR and WAIVED rows and join counts, not the manifest's leg names, so a writer cannot pick a leg from it. | unsound | - | class:procedure-omits-a-step-its-gate-demands |
| 18 | intent | memory/builds/aLeanOrder/build/2026-12-27-build-TOOL-aLeanOrder-1-trial-results.md@42949a9c:48 | low | low | confirmed | I recomputed from the sixteen b1/b2 rows of the Round 1 table. Own close is 320/8 = 40.0 (the record says 40.9), long order is 285/8 = 35.6 (says 35.9), and complete is 224/8 = 28.0 (says 27.1). The other sides match: harness 161/8 = 20.1, card 196/8 = 24.5, not complete 257/8 = 32.1. The section names round 1 as its source and gives no extra runs for these cells. Every direction stands, so only record figures are wrong. | sound | - | class:hand-typed-count-of-an-enumerated-population |
| 19 | intent | memory/builds/aLeanOrder/build/2026-12-27-build-TOOL-aLeanOrder-1-trial-results.md@42949a9c:206 | low | low | confirmed | The record's tables hold four lean-form s3 runs: `s3 lean` 34 and 33 in Round 3, and `s3 shipped` 26 and 24 in Round 4. The Medium effort table has no s3 row, and the list of discarded runs names no s3 run. The protocol gives s3 two runs under today and two under the winner. `None of the six lean runs` is therefore not supported by the record. The next bullet's `Eight runs` matches two today and two lean on each of s1 and s3 only if the shipped runs are left out; with them it is ten, which the fix asks to check. | sound | - | class:hand-typed-count-of-an-enumerated-population |
