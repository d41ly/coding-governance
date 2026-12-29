# Brief — aParaphrasedWitness: a reworded kickoff fact no longer reads as an upgrade step that was never applied

**Serves:** research TOOL-aParaphrasedWitness-1
**Caused-by:** TOOL-aParaphrasedWitness-1

## The prompt

> Build it

## Placement

request: 08cf56f9c012
placed-utc: 2026-12-29T13:51:34Z
disposition: new
build: aParaphrasedWitness
playbook: none
reason: No live build owns this: dPlacedRequest, which landed the step, is CLOSED, and live dWitnessedBar fixed only the sibling adopter-rules step. The owner accepted a build of its own that ships code: a feature, no patch.
evidence: memory/builds/aParaphrasedWitness/prompts/2026-12-29-prompt-TOOL-aParaphrasedWitness-1-brief.md:8-50; tools/govkit/steps/kickoff_facts_to_overlay.py@bf63aab8:310-317; tools/govkit/registry.toml@028d8abc:248-254; TOOL-dWitnessedBar-111
observations: 0
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
Rewording, adding or removing a kickoff fact no longer blocks a landing, and the owner's edit of `repo.kickoff.f08` reaches main.

### Items
1. Retire the step `kickoff-manifest/facts-to-overlay` to a successor, `kickoff-manifest/facts-to-overlay-2`, whose witness asks only that the facts were moved [planned TOOL-aParaphrasedWitness-1]
2. Land the owner's edit of `repo.kickoff.f08`, commit 19b0156fae of `branch/aProppedDoor`, in the same push [planned TOOL-aParaphrasedWitness-1]

### Acceptance
- On a tree that holds the owner's edit, the old witness exits 1 and the new one exits 0.
- The new witness exits 1 on a target whose manifest still holds a fact that the up would move, and on one that carries no facts bullet.
- A fact added to the overlay after the move, and one removed from it, both read applied.
- The lander's check of gov first passes with the edit in the tree, and the edit is on main.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` at the push boundary, `step-rows-frozen` and the govkit legs among its legs.

### Non-goals
- No change to the bytes of `tools/govkit/steps/kickoff_facts_to_overlay.py`, nor to any other upgrade step.
- No landing check for a run whose close refused (TOOL-aProppedDoor-11), and no answer to TOOL-aProppedDoor-15 or TOOL-aProppedDoor-16.

### Limitations
- An adopter whose receipt records the old step id is read under the successor by the `[[retired]]` row alone.
- The slow self-test suites run only on the owner's typed opt-in; an arm of one is observed by a direct check.

### Reuse
The seam is the successor pattern of TOOL-dWitnessedBar-111: commit 8a285a09f, `tools/govkit/steps/adopter_rules_witness.py`, the `[[retired]]` row of `playbook/adopter-rules-to-overlay` in `tools/govkit/registry.toml`. The new witness reads the predecessor's module by path for `read_where`, `parse_fact_bullets` and `derive_fact_plan`. The witnesses of `playbook/adopter-rules-to-overlay-2` and of the roles kit's house-text step read tags, so a reworded unit passes them already.

## Drawn from the session

> **The fix:** replace the step with a successor that recognises each fact by its name as well as its wording. The same problem was fixed this way in November for the charter rules, after you approved it (TOOL-dWitnessedBar-111). The old step can't be edited, because landed steps are frozen.
— agent, 2026-12-29, the message the prompt answers

> I recommend building it. It's a small change, but it touches the upgrade code that ships to other projects, so I'm asking first. It would open as its own run and land together with your edit; you wouldn't need to run the command again.
— agent, 2026-12-29, the same message

## Owner confirmation

Asked: Do you accept this brief for the build aParaphrasedWitness? GOAL: rewording, adding or removing a kickoff fact no longer blocks a landing, and your edit of repo.kickoff.f08 reaches main. ITEM: (1) replace the upgrade step kickoff-manifest/facts-to-overlay with a successor, facts-to-overlay-2. It moves the facts exactly as before, but its check only asks that the facts were moved, and no longer judges how they are worded or how many there are. ACCEPTANCE: with your edit in place the old check fails and the new one passes; the new check still fails on a project whose facts were never moved; and your edit lands on main in the same push. GATES: the full merge bar and the upgrade-step checks. NOT INCLUDED: any change to the old step's frozen program or to other upgrade steps, the landing check for refused runs, and the two loosened rules. It runs, merges and pushes to main with no further turn from you.
Answer: Accept (Recommended)
