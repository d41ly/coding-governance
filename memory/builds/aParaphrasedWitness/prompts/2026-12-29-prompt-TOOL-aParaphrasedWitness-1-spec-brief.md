# Spec brief — aParaphrasedWitness: what the unit must settle, and what is already settled

**Serves:** research TOOL-aParaphrasedWitness-1
**Caused-by:** TOOL-aParaphrasedWitness-1

The accepted brief is `memory/builds/aParaphrasedWitness/prompts/2026-12-29-prompt-TOOL-aParaphrasedWitness-1-brief.md`. A claim about code
here is a pointer: read the code, and the code wins.

## Settled

- The pattern is TOOL-dWitnessedBar-111, commit 8a285a09f: a `[[retired]]` row with a successor in `tools/govkit/registry.toml`, the
  descriptor's `[[upgrade]]` row under the new id with the predecessor's program as its up and down, and a witness program of its own.
- The new id is `kickoff-manifest/facts-to-overlay-2`. The new program is `tools/govkit/steps/kickoff_facts_witness.py`.
- `tools/govkit/steps/kickoff_facts_to_overlay.py` keeps its bytes. The before-image stays under the predecessor's id, since its up writes it.
- The new witness keeps the predecessor's first three answers: nothing to move reads applied; no facts bullet reads not applied; a bullet
  the up would still move reads not applied. It reads the predecessor's own functions for all three and copies none.
- It drops the fourth, the comparison of each `repo.kickoff.` unit's text with the before-image. Matching a tag instead, as the
  adopter-rules witness does, was considered: it still refuses a fact added later, so the class would stay open.
- It prints how many `repo.kickoff.` units the overlay holds, and judges none of them.

## To settle in the spec

- What the dropped comparison protected, and what still protects it. Say it in the witness's "what it does not check".
- What an adopter meets whose receipt records the old id, one whose receipt records neither, and one part way through the up.
- Every registry and ledger that lists steps or step programs, each with the row this unit owes: among them `memory/project/landed-steps.txt`,
  the step census in `tools/govkit/selftest.py`, `help/upgrade-steps.md`, `help/orientation-card.md` and the generated symbol map.
- Whether `.governance/install.json` moves here or at the landing, and who writes it.
- The owner's edit, commit 19b0156fae of `branch/aProppedDoor`, is brought in by the main loop after the unit is built, and is no part of
  the unit's diff. The acceptance over an edited fact runs in a scratch clone.

## Tier

Tier-2: the change ships to adopters.
