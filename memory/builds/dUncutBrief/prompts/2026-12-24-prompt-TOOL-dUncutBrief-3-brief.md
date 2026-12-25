# Brief — TOOL-dUncutBrief-3: the closing review's three items over the return reader

**Serves:** research TOOL-dUncutBrief-3
**Caused-by:** TOOL-dUncutBrief-2

## The prompt

> A build brief's `### Limitations` section never reaches the role agents rendered from it. Fix that in the roles kit. […] A second symptom was noted in the same build and needs reproducing first: a multi-line stop list written in a brief was cut down in the prompt writer's rendered text. […] A new test arm is seen red before the fix and green after it. Merge and push only on the owner's explicit ask.

## The brief

### Goal
Each behaviour TOOL-dUncutBrief-2 gave the return reader is held by a committed plant of the render self-test, and a prompt writer's refusal prints its remedy alone.

### Items
1. M1 of `memory/builds/dUncutBrief/reviews/2026-12-24-review-TOOL-dUncutBrief-1-diff-review-round1.md`: plants in arms 22 and 24 of `tools/roles/render_agents.py` for a `key: value` return holding an `answers:` line, so that each of the three guards the item names reds a plant when it is taken out. One set of plants serves both fixes the item gives, and the spec states which plant each guard's removal reds.
2. M2 of the same report: two plants in arm 24 that hand back a prompt writer's refusal, one plain and one whose `remedy` wraps onto a second line.
3. L1 of the same report: the second read of `read_framing` in `tools/roles/handoff.py` also names `answers` and the refusal arm's optional fields, so no such line joins `remedy`; a plant in arm 24 with `answers` directly after `remedy` holds it.

### Acceptance
1. With the shipped code every new plant passes; with each guard taken out in turn, the plant the spec names for it fails.
2. Over a refusal whose `remedy` line is followed by its `answers` line, the render is refused with `not framed: do x` and nothing after it.

3. Every criterion of the spec names the committed plant that holds it, beside the probe a pass can run. A criterion held only by a scratch probe is the gap the review found.
4. The spec's Files touched lists every path the build pass writes, its records included: the acceptance ledger, the build README's generated blocks, the spec's own records table and `memory/LIVE.md`.

### Gates
roles render selftest · roles catalogue · roles render wiring · spawn-guard self-test · unattended-build self-test · policy fixtures · lexicon naming predicates · docs · spec tokens · writing practice · memory hygiene · the full bar once, at the push boundary.

### Non-goals
The report's class-level left-shift suggestions: a spec-time rule on criteria with no committed arm, and a checklist question. Any change to what a return may hold or how a `text` field is read. The held `tools/roles/adopt-roles.test.sh`. A move of the refusal reads into one helper, unless the three-field fix cannot be written without it.

### Limitations
The spec's order is 3 and its base is 55f16d930810d97f4e5dc883141aadc79b69be99, the reviewed commit. The specs of units 1 and 2 are CLOSED and are not edited here. No held self-test suite runs without the owner's typed `slow suites:`. A shipped kit edit is Tier-2. No merge and no push without the owner's explicit ask. No kit version is minted here: the lander mints it. The remote branch of build dFurnishedOrders rewrites much of this kit, so each edit stays small and additive. A role agent runs no gate and no self-test, so the main loop observes each plant red and green.

### Reuse
`check_return_arm` and `check_framing_arm` in `tools/roles/render_agents.py` hold the plants this unit extends, `write_agent_transcript` and `run_render` among their helpers. `load_refusal_arm` in `tools/roles/roles_lib.py` already gives the arm's `fields` and `optional`. Section 6 of the spec of TOOL-dUncutBrief-2 holds the scratch probe whose cases `answers`, `other-order`, `refused` and `wrapped` these plants make permanent.

## Drawn from the session

> review-shape kind=diff-review round=1 intensity=full at=synth raw=4 confirmed=4 refuted=0 merged=0 unverified=0 blocker=0 high=0 medium=3 low=1
— agent, 2026-12-24, the closing review's own line

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: A build brief's `### Limitations` section never reaches the role agents rendered from it. Fix that in the roles kit. […] Merge and push only on the owner's explicit ask. (the task the owner's starting session handed this session, 2026-12-23; the build method's M4 opens this unit, and the owner was not asked a second time)
