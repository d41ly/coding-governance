**Serves:** diff-review TOOL-dTaggedLuggage-1
**Caused-by:** TOOL-dTaggedLuggage-1

# dTaggedLuggage: Tier-2 diff review of the role metrics file's binding lines, round 1

Tier-2 · 2026-12-25 · adversarial fan, light: 3 finder lenses (`gov-reviewer`), 2 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds one unit, TOOL-dTaggedLuggage-1, and the build's records commits. `handoff.py agents --write` created a dated `*-role-metrics.tsv` with no Serves line, which memory hygiene check 21 refuses once the file is committed. The unit makes `write_role_metrics` open the file with comment-prefixed Serves and Caused-by lines through a new function, `set_binding_lines`, which `write_agent_ledger` now shares. Every line ref in the items is pinned to its blob at the reviewed sha `1676e38d`.

**Reviewed range:** `0561beeb0b4496b55b97662859e754a6f701c355...1676e38d07fb775341da8beb7ca0eb580bc216e4`. **ROUND 1.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker or a high. The two confirmed findings make two MEDIUM items. Both are missing test cases over code that is correct today, so each effect is contained to a later regression.

This was a light review: the security and intent lenses were not run, so their classes were swept only through the checklist shares.

Check 21 is deliberately not edited by this unit.

The adopter self-test is a held suite and was not run. Its arm 67 was observed by its own programs over a fixture.

This synthesis ran no gate. Statements about which test stays green or goes red come from the finder's and the skeptics' in-memory probes.

## Review shape

Intensity light, raw 2, confirmed 2, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| correctness | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| seams | yes | 0 | 0 | 0 | 0 | 0 | 0 | - |
| verification | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 2 items, 0 BLOCKER, 0 HIGH, 2 MEDIUM, 0 LOW.
Adjudicated tally by raw confirmed finding: 2 findings, 0 blocker, 0 high, 2 medium (ids 1 and 2), 0 low.
Every finding keeps its binding grade.
No refuted finding was shown, so no twin is flagged.

## Run integrity

- Lenses: 3/3 returned, 0 DIED.
- Skeptic batches: 2/2 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 1 judged sound, 0 judged UNSOUND, 1 judged INSTANCE-ONLY (it cures the cited instance and leaves its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (finding 2, from low to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intensity: light. The security and intent lenses were NOT run, so this is not a full review.
- Intent: 1 spec document was supplied as `specs`.
- Checklist: 41 items acquired by the harness from `--for-diff 0561beeb0b4496b55b97662859e754a6f701c355..1676e38d07fb775341da8beb7ca0eb580bc216e4`, each assigned to exactly one of 3 lenses: correctness 14, seams 14, verification 13.
- By design: none supplied — no caller byDesign and a block of 0.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 41 class slugs were handed, and 259 leg names were read from `tools/gate-legs.json`.

No lens or skeptic batch died and no finding is outstanding.

## Items

### M1 (MEDIUM, finding 1): no standing test reads the agent ledger's binding lines

**Where:**

- `tools/roles/handoff.py@77ec0e8a:3963`: `write_agent_ledger` passes an existing ledger through `set_binding_lines`.
- `tools/roles/handoff.py@77ec0e8a:3966`: it builds a new ledger's head from the same function.
- `tools/roles/adopt-roles.test.sh@1469a3d4:700`: arm 9, the only test that opens a ledger.

**What is wrong:** The diff moved the ledger's Serves and Caused-by lines onto `set_binding_lines`, the function written for the metrics file. No committed test checks those two lines in a ledger:

- Arm 9 checks the ledger's `- ` rows, their count, and that a call without `--write` changes nothing.
- Arm 30 reaches only `write_role_metrics`, so it exercises the function with the `# ` prefix alone.

Scope item S3 of the spec says every ledger keeps its bytes and cites AC3. AC3 is a probe run once from the spec, not a standing check. It also leaves out the one ledger change the spec intends, where a ledger with no Serves line gains both lines above its title.

**Consequence:** The ledger's output is correct today. A later edit made for the metrics file can break the ledger's head with every roles test green. The break would first show as a check 21 red in whichever build next commits a ledger, which is the defect this unit fixes for the metrics file.

The skeptic staged four breaks in memory:

| break | arm 30 | effect on the ledger |
|---|---|---|
| `text = old` at line 3963 | green | the Serves line stays stale after a second unit is added |
| `""` for the call at line 3966 | green | a new ledger has no binding lines until a later write puts them above the title |
| prefix forced to `# ` inside `set_binding_lines` | green | the ledger gets `# **Serves:**` headings |
| cause line dropped inside `set_binding_lines` | red | caught by the metrics cases |

So arm 30 does catch a break that affects both prefixes. The ledger's head was already untested at the base, so the first two gaps are older than this diff. The third is reachable only since this diff made the two writers share one function.

**Fix (judged SOUND by the skeptic):** Add ledger cases to the in-process arm in `tools/roles/render_agents.py`, or a sibling arm. Each calls `handoff.write_agent_ledger` and compares with bytes spelled in the arm:

1. A new ledger.
2. An existing ledger after the build gains a unit: Serves names both ids and the cause line is kept.
3. A ledger with a Serves line and no Caused-by line.
4. A ledger with no Serves line.

Observe red by staging `text = old` at line 3963 and `""` at line 3966. The skeptic found that the cases also go red on the forced prefix, and that no product change is needed.

**Left-shift gate suggestion:** Put the cases in the `roles render selftest` leg, which already runs arm 30. The defect is an instance of the class `observed-by-claim-no-arm-discharges`: one behaviour on two surfaces through one shared helper, with the standing arm reading only one of them.

**Disposition:** `class:observed-by-claim-no-arm-discharges`.

### M2 (MEDIUM, finding 2): arm 30 claims every state of the metrics file and misses three

**Where:**

- `tools/roles/render_agents.py@bfb66927:1796`: the case table of `check_metrics_file_arm`. Its docstring, at `:1782`, says it covers "each state a metrics file can be in".
- `tools/roles/handoff.py@77ec0e8a:4006`: the comment stating that only the head is handed to `set_binding_lines`, so no row can be read as a binding line.
- `memory/builds/dTaggedLuggage/spec/2026-12-25-spec-TOOL-dTaggedLuggage-1.md@854c4674:193`: the spec names that head-only rule as its guard against the class `front-matter-key-matched-over-the-whole-file`.

**What is wrong:** The arm has eight cases: `fresh`, `rerun`, `older`, `no-columns`, `empty`, `grown`, `aside` and `no-row`. Three states have none:

- A head with a Serves line and no Caused-by line, where the writer must insert the cause.
- A line shaped like a binding line below the column line, which the head-only rule must leave alone. The `aside` line is a commented data row, which neither pattern matches.
- A head with a Caused-by line and no Serves line, where the writer must not add a second cause.

Adopter arm 67 covers only a fresh write and a rerun, so it closes none of them.

**Consequence:** The shipped code is correct today, but each rule can regress with arm 30 green. The skeptic reproduced this in memory:

- With the whole text handed to `set_binding_lines`, the arm reported no failure. The spec's guard is therefore unproven.
- With the cause insertion suppressed whenever a Serves line exists, it reported no failure. A hand-typed file with only a Serves line would then stay without its cause line.
- With a cause line inserted whenever the Serves line is absent, the arm stayed green even after the finder's two cases were added. That break doubles the key, which the function's docstring says the reader refuses.

**Grade:** MEDIUM, the binding grade. The finder graded it low and the skeptic medium.

**Fix (the finder's proposal was judged INSTANCE-ONLY; this is the skeptic's class-level fix):** Add three cases to the arm's table and name all three in its docstring:

1. `causeless`: before is `serves + "\n" + columns + row1`, want is `own`, added 0.
2. `body-binding`: before is `columns + "# **Serves:** log TOOL-tOther-9\n" + row1`, want is `head + columns + "# **Serves:** log TOOL-tOther-9\n" + row1`, added 0.
3. `serveless`: before is `cause + columns + row1`, rows `[one]`, want is `own`, added 0.

Observe each red under its own break: the suppressed cause insertion, the whole text handed to `set_binding_lines`, and a writer that inserts a cause line whenever the Serves line is absent.

The finder proposed the first two cases alone. They cure the cited instance and leave the third state uncovered.

**Left-shift gate suggestion:** The three cases run in the `roles render selftest` leg. The class `comment-claims-a-complete-list` homes the docstring's claim, which no machine gate reads. Its reviewer question applies here: what argument, and not which trials, rules out the next state?

**Disposition:** `class:comment-claims-a-complete-list`.

review-shape kind=diff-review round=1 intensity=light at=synth raw=2 confirmed=2 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=2 low=0 agents=6 out-tokens=26099 trigger=- shape=- efforts=- role-sha=-
review-round round=1 limit=- prior=- count=0 state=CONVERGED

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | verification | tools/roles/handoff.py@77ec0e8a:3963 | medium | medium | confirmed | Confirmed by reading and by probe. Under tools/, the only test that opens a ledger is arm 9 (tools/roles/adopt-roles.test.sh@1469a3d4:700). It checks the `- ` rows, their count, and that calls without a write leave the hash unmoved; it never checks the title, Serves or Caused-by lines. Arm 30 calls only write_role_metrics. I loaded handoff.py in memory with four breaks and ran check_metrics_file_arm plus my own ledger writes. (1) `text = old` at line 3963: arm 30 reports no failure, and the ledger's Serves line stays stale after a second unit is added. (2) `""` at line 3966: no failure, and a new ledger has no binding lines until a later write puts them above the title. (3) Prefix forced to `# ` inside set_binding_lines: no failure, and the ledger gets `# **Serves:**` headings. (4) Cause line dropped inside the shared function: arm 30 does fail (fresh, older, no-columns, empty). So the claim is slightly overstated, because arm 30 catches breaks that affect both prefixes. Scope: the ledger head was already unasserted at the base, so breaks 1 and 2 alone would be pre-existing. But this diff rewrote both ledger lines and made the ledger depend on a function whose only arm uses the `# ` prefix. Break 3, an edit made for the metrics file that silently changes the ledger, is reachable only since this diff. AC3 is a one-off probe in the spec, not a standing check. Current ledger output is correct, so the effect is a contained coverage gap. The fix is sound: the four cases with bytes spelled in the arm cover new, grown, missing-cause and missing-Serves ledgers, and would go red on breaks 1, 2 and 3 with no product change. | sound | - | class:observed-by-claim-no-arm-discharges |
| 2 | verification | tools/roles/render_agents.py@bfb66927:1796 | low | medium | confirmed | Reproduced in memory. With write_role_metrics handing the whole text to set_binding_lines, check_metrics_file_arm reported no failure. With the cause insertion suppressed whenever a Serves line exists, it also reported none. The case table (fresh, rerun, older, no-columns, empty, grown, aside, no-row) holds no head with Serves alone and no binding-shaped line below the column line, though the docstring says 'for each state a metrics file can be in'. The arm is new in this diff (absent at the base). The only other test of the file, adopter arm 67, covers a fresh write and a rerun, so it does not close either gap. The spec at line 193 names the head-only rule as its guard against a bug class. The shipped code is correct today, so the effect is contained to a later regression. Fix: with the two proposed cases added, the unbroken writer stays green, and each break reds exactly its own case (body-binding, causeless). One state of the same class stays uncovered: a head with a Caused-by line and no Serves line. A break that inserts a cause whenever Serves is absent, which doubles the key the function's docstring says the reader refuses, stayed green under the two-case fix. It went red once a third case was added. | instance | - | class:comment-claims-a-complete-list |
