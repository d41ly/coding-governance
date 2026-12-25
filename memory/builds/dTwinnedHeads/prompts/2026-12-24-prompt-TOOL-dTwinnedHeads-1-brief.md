# Brief — dTwinnedHeads: a brief's sub-heads and the roles kit's read keys are held together

**Serves:** research TOOL-dTwinnedHeads-1
**Caused-by:** TOOL-dTwinnedHeads-1

## The prompt

> Add a check that the sub-heads of a build brief and the roles kit's `brief` read family agree, so a brief section can no longer be left out of every role handoff without anyone noticing. […] Decide where the check belongs (the `roles catalogue` leg is the likely seam) and how a sub-head that is deliberately not handed to roles, such as `### Reuse`, is declared with its reason. The kits are copied into other projects, so handle an install where the kickoff kit is absent. Done: a sub-head on one side only, and not declared, turns the check red and names it; the shipped tree is green; the failing case is seen red. It is a shipped kit edit, so Tier-2: spec by gov-spec-writer, build by gov-builder. Held self-test suites run only on the owner's typed `slow suites:`. Merge and push only on the owner's explicit ask.

## The brief

### Goal
The `roles catalogue` leg reds, naming the sub-head, when the kickoff kit's brief skeleton and the roles kit's `brief` read family disagree and the difference is not declared.

### Items
1. A new rule in `tools/roles/check_roles.py`, the next free rule id, reads the sub-heads under `## The brief` from what `manifest-check.sh --brief-skeleton` prints, running the checker as the kit already runs it for `--task-skeleton`. It joins them, by the same lowercase match `extract_brief_section` uses, with `READ_FAMILIES["brief"]`. A sub-head with no key and no declaration is a defect naming the sub-head. A key with no sub-head is a defect naming the key. `prompt` is the one key read from a `## ` section, `## The prompt`, and is joined with that section.
2. A sub-head no role is handed on purpose is declared once, beside `READ_FAMILIES` in `tools/roles/roles_lib.py`, as the sub-head and its reason. `### Reuse` is the one entry today: the reuse slot hands the same matter through `task:reuse`. A declaration with an empty reason, one naming a sub-head the skeleton does not write, and one naming a key the family holds are each a defect.
3. A `brief` key that no role file gov ships reads, in its `reads`, is a defect naming the key: such a section is in the vocabulary and still reaches no role.
4. Where no kickoff checker resolves, or no bash to run it, one `roles: note:` line calls the rule unarmed and nothing is graded. Where the checker resolves and exits non-zero, does not answer in its bound, or prints no sub-head, that is a defect, since a check that read nothing is no pass. The summary line counts what the rule graded.
5. The spec settles, each against the code: how item 3 reads the roles gov ships where an adopter's overlay excludes one; what the rule does over an adopter's tree whose kickoff checker is a copy under its tool root; which file a defect line names on each side; and whether a scoped bar, a reused leg or the pass-leg selection would skip the `roles catalogue` leg on a diff that touches the kickoff kit alone. Every bar that can land a change must run it. The pass legs land nothing and give no verdict, so they may leave it to the bar.

### Acceptance
1. With `### Deadline` added to `BRIEF_SKELETON`, `python tools/roles/check_roles.py` exits 1 and names `Deadline`; with `### Limitations` removed from it, it exits 1 and names `limitations`.
2. With the `### Reuse` declaration removed the leg names `Reuse`; with its reason emptied, with a declaration of a sub-head the skeleton lacks, and with a declaration of `goal`, it names each.
3. With `limitations` taken out of every role's `reads`, the leg names the key.
4. With no `manifest-check.sh` in the tree the leg prints the unarmed note and exits as it would without the rule; with a checker that exits 1 on the verb, or prints nothing, it exits 1.
5. The shipped tree exits 0, its summary counting seven sub-heads, seven keys and one declared.
6. The cases of 1 to 4 are committed as plants a later edit reds, over the real skeleton text wherever a case does not need another. Each plant runs by calling its one arm function alone.

### Gates
roles catalogue · roles render wiring · roles render selftest · spec tokens · writing practice · memory hygiene · lexicon naming predicates · docs · the full bar at the push boundary.

### Non-goals
Any change to the brief skeleton, to a role's `reads`, to `extract_brief_section`, or to the unattended kit's own reader of the skeleton. A like join for the `task` or `card` family. A place for an adopter to declare a sub-head of its own: both files are engine, which an update overwrites. A new leg.

### Limitations
A shipped kit edit is Tier-2. No held self-test suite runs without the owner's typed `slow suites:`; a plant is observed by calling its own arm alone, and the failing cases also by running the leg over a scratch clone. A role agent runs no gate and no self-test, so the main loop observes red and green. No merge and no push without the owner's explicit ask. No kit version is minted here: the lander mints it. `READ_FAMILIES` stays one literal, because the playbook kit's tag index reads that assignment from the committed blob. A kit path the checker prints is derived, never spelled. Each edit stays small and additive, since the remote branch of build dFurnishedOrders rewrites much of this kit. The leg stays well inside the ceiling its manifest row declares; the rule may add one bounded process.

### Reuse
`resolve_kickoff_checker`, `resolve_bash` and `CHECKER_BOUND_S` in `tools/roles/handoff.py`, and the `--task-skeleton` run in its `render_handoff`, are the seam: `render_agents.py` already imports `handoff` inside a function, so `check_roles.py` can too, and no second copy of the bash resolver is owed. The unattended kit's `read_brief_subheads` in `tools/unattended/unattended.sh` reads the same list in shell for its own check and is not shared. R16 and R17 in `tools/roles/check_roles.py` hold the unarmed-note and summary shapes. The plants sit best in the `--selftest` arms of `tools/roles/render_agents.py`, which already build a fixture kit and call `check_roles`. No open ask or spec owns this: the asks over the two files name four others, and build dUncutBrief set the check aside in its own non-goals. Prior records: KICK-aRoutedQuill-1 section 8 F2, TOOL-aOrientedCast-1, TOOL-aRoutedQuill-7, TOOL-dUncutBrief-1.

## Drawn from the session

> With `### Deadline` added to `BRIEF_SKELETON` in a clone at ab31937ab6, `python tools/roles/check_roles.py` printed `0 defect(s)` and exited 0 in 8 s.
— agent, 2026-12-24, the scratch clone's run

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: Add a check that the sub-heads of a build brief and the roles kit's `brief` read family agree […] spec by gov-spec-writer, build by gov-builder. […] Merge and push only on the owner's explicit ask. (the task the owner's starting session handed this session, 2026-12-24; the owner was not asked a second time, and was not asked about a spec audit)
