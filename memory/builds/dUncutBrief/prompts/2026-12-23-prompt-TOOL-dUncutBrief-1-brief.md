# Brief — dUncutBrief: a brief's limitations and a framing's stop list reach the role whole

**Serves:** research TOOL-dUncutBrief-1 TOOL-dUncutBrief-2
**Caused-by:** TOOL-dUncutBrief-1

## The prompt

> A build brief's `### Limitations` section never reaches the role agents rendered from it. Fix that in the roles kit. […] A second symptom was noted in the same build and needs reproducing first: a multi-line stop list written in a brief was cut down in the prompt writer's rendered text. […] Reproduce both symptoms against the current default branch. If one does not reproduce, say so and drop it. […] Done: a render for the spec writer, and for each other role that needs it, carries the brief's Limitations verbatim. A brief without the section still renders. A new test arm is seen red before the fix and green after it. Merge and push only on the owner's explicit ask.

## The brief

### Goal
A role agent rendered from a build's brief is handed the brief's `### Limitations` verbatim, and a prompt writer's multi-line framing field reaches the role it frames for with every line it was written with.

### Items
1. `brief:limitations` joins the `brief` family of `READ_FAMILIES` in `tools/roles/roles_lib.py`, and each role file whose `reads:` names a `field.brief.` key gains `field.brief.limitations?`, optional: gov-spec-writer, gov-builder, gov-reviewer, gov-architect, gov-planner and gov-researcher. The README's `reads` rows, the generated agent types and role index, and the `readers` list of the brief's row in `tools/memory-tree/record-kinds.toml` agree (TOOL-dUncutBrief-1).
2. `extract_return_object` in `tools/roles/roles_lib.py`, on its `key: value` path, keeps the lines that follow a `text` field's opening line up to the next line naming a field, so `### framing:no-stop` carries the whole list. The JSON paths and the one-line fields read as today (TOOL-dUncutBrief-2).

### Acceptance
1. A render for each of the six roles over a brief holding all seven sub-heads carries a `### brief:limitations` block with the section's bytes; over a brief without the section it exits 0 and names `brief:limitations` on its `Not supplied, optional:` line. A new arm of `tools/roles/adopt-roles.test.sh` shows both, red at the base and green at the unit.
2. A return written as `key: value` lines whose `nostop` opens a five-item list renders all five items under `### framing:no-stop`; a new arm shows it, red at the base and green at the unit. A one-line return reads to the same object before and after.

### Gates
roles catalogue · roles render wiring · roles render selftest · spec tokens · writing practice · memory hygiene · lexicon naming predicates · the full bar at the push boundary; the roles adopter self-test only on the owner's typed `slow suites:`, else named owed.

### Non-goals
Any other sub-head of the brief, `### Reuse` included: the reuse slot already hands it through `task:reuse`. A check that a brief's sub-heads and the `reads` vocabulary agree. The kickoff kit, its brief skeleton and the workflows' harness prompts. The open asks TOOL-dReboundCard-2, TOOL-dReboundCard-3 and TOOL-dReboundCard-5. Build dSteadyHold's files and branch.

### Limitations
No held self-test suite runs without the owner's typed `slow suites:`; an arm is observed as a slice, the suite's prologue plus that one arm, which its header says runs alone. A shipped kit edit is Tier-2. No merge and no push without the owner's explicit ask. No kit version is minted here: the lander mints it. The remote branch of build dFurnishedOrders rewrites much of this kit, so each edit stays small and additive.

### Reuse
The seam is the closed vocabulary `READ_FAMILIES` and the renderer that reads it: `extract_brief_section` in `tools/roles/handoff.py` already takes any sub-head by name, so no renderer code is missing for item 1. Item 2 extends `extract_return_object`, the one reader of a return, and `read_unfenced_lines` beside it. The arms follow arm 22, the brief family's own arm, and the `--selftest` framing plants of `tools/roles/render_agents.py`. No open ask or spec owns either gap: `gen_build_index.py --asks --path` over the two files lists seven asks and none names it, and no file under a build's `spec/` names `brief:limitations`. Prior records: KICK-aRoutedQuill-1 section 8 F2 (the owner gave limitations a sub-head of their own, 2026-10-09), TOOL-aOrientedCast-1 (the vocabulary, two days later, without it), TOOL-dPavedRoad-3 (`brief:prompt` added the same way), TOOL-dBoundRoles-5 and TOOL-dBoundRoles-89 (the return reader). Recall terms: brief limitations reads handoff render role spec-writer builder non-goals parse_read_key prompt-writer sub-head.

## Drawn from the session

> At de682d1f the prompt writer's return in transcript `agent-a2590f7ad9794c20d` holds `nostop: Stop once all of these hold:` and five list items; `roles_lib.extract_return_object` over it returns `"nostop": "Stop once all of these hold:"`. The rendered spec-writer handoff of build dSteadyHold, unit 1, carries that same single line.
— agent, 2026-12-23, `repro2.py` over the transcript

> Over this node's 250 prompt-writer transcripts, 101 returned as `key: value` lines and two of those lost lines of a framing field: `agent-a2590f7ad9794c20d` its stop list, `agent-ac5a7732f9412dd84` eight lines of its details.
— agent, 2026-12-23, the same reader over every `gov-prompt-writer` transcript

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: A build brief's `### Limitations` section never reaches the role agents rendered from it. Fix that in the roles kit. […] a spec by gov-spec-writer and the build by gov-builder. […] Merge and push only on the owner's explicit ask. (the task the owner's starting session handed this session, 2026-12-23; the owner was not asked a second time, and was not asked about a spec audit)
