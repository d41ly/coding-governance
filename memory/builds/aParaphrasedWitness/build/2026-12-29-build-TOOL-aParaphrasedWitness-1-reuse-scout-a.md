**Serves:** research TOOL-aParaphrasedWitness-1
**Caused-by:** TOOL-aParaphrasedWitness-1
**Answers:** memory/builds/aParaphrasedWitness/prompts/2026-12-29-prompt-TOOL-aParaphrasedWitness-1-4-reuse-scout.md task-sha=c99cd675653b

# Reuse scout: the successor of the kickoff-facts step, its return

The return of the gov-reuse-scout dispatched from `memory/builds/aParaphrasedWitness/prompts/2026-12-29-prompt-TOOL-aParaphrasedWitness-1-4-reuse-scout.md`, run direct/a0124f3cbaa906424. The main loop left out the list of
the places that name other steps only.

**outcome:** seam
**seam:** `tools/govkit/steps/adopter_rules_witness.py`
**Index:** 123eaad4

## Needs
- A witness that passes once the facts were moved, whatever their text says now
- The old step id retired to a live successor
- The predecessor's up and down kept, its bytes frozen
- Every step ledger, census and help page consistent with the new id
- Gov's own receipt listing the new step as applied

## Sketch
- c1 — witness program tools/govkit/steps/kickoff_facts_witness.py: cmd_witness, main, usage exit 2
- c2 — loading the predecessor's module under python -I
- c3 — nothing-to-move, §B parsing and would-still-move logic
- c4 — reading the overlay to count repo.kickoff. units
- c5 — [[retired]] row in the registry
- c6 — [[upgrade]] row under the -2 id in the descriptor
- c7 — before-image location for the successor's up and down
- c8 — landed-steps ledger row
- c9 — selftest arm and step-census rows
- c10 — help text on two pages
- c11 — receipt row in .governance/install.json
- c12 — regenerated symbol map and pending-purpose list

## Anchors
- candidate seam — tools/govkit/steps/adopter_rules_witness.py :: cmd_witness
- old witness — tools/govkit/steps/kickoff_facts_to_overlay.py :: cmd_witness
- registry — tools/govkit/registry.toml, the playbook/adopter-rules-to-overlay row
- descriptor to edit — tools/govkit/entries/kickoff-manifest.kit.toml, the facts-to-overlay row
- pattern descriptor — tools/govkit/entries/playbook.kit.toml, the adopter-rules-to-overlay-2 row
- step census — tools/govkit/selftest.py :: check_step_census
- facts-step arm — tools/govkit/selftest.py :: check_kickoff_facts_step
- step reader and freeze — tools/govkit/upgrade_steps.py :: check_frozen
- landed ids — memory/project/landed-steps.txt
- help — help/upgrade-steps.md, help/orientation-card.md

## Census
Siblings: the five -2 successors (adopter rules, spawn guard, three counted pins).
- successor id is the old id plus -2: yes (5 of 5)
- surfaces = [] on the [[retired]] row: yes (5 of 5)
- landed-steps row for the -2 id, old row kept: yes (5 of 5)
- gov receipt lists the -2 id applied, via witness: yes (5 of 5)
- before-image written at the -2 id: yes (4 of 5)
- program spawned by a selftest arm rather than exempted: yes (4 of 5)
- loading a sibling step module: by file path through importlib (7 of 10 step programs that load one)

## Matches

- MUST tools/govkit/steps/kickoff_facts_to_overlay.py :: read_where — returns None and prints why when there is nothing to move; the first answer · duplicates c3
- MUST tools/govkit/steps/kickoff_facts_to_overlay.py :: parse_fact_bullets — parses §B; test its bullets against FACTS_LEAD for the second answer · duplicates c3
- MUST tools/govkit/steps/kickoff_facts_to_overlay.py :: derive_fact_plan — non-empty rows means a bullet would still move; the third answer · duplicates c3
- MUST tools/govkit/steps/kickoff_facts_to_overlay.py :: load_overlay — gives iu.parse_unit_rows; count the tags starting TAG_HEAD · duplicates c4
- SHOULD tools/govkit/steps/adopter_rules_witness.py :: load_predecessor — the shape of the whole witness file: loader, cmd_witness(pre, target), main, pre.Refusal to exit 1
- SHOULD tools/govkit/steps/kickoff_card_into_binding.py :: STEPS — imports this same predecessor in two lines, which avoids a third load_predecessor; the two existing copies are in landed, frozen programs, so neither can move to a shared helper
- SHOULD tools/govkit/registry.toml :: playbook/adopter-rules-to-overlay — shape of the [[retired]] row
- SHOULD tools/govkit/entries/playbook.kit.toml :: playbook/adopter-rules-to-overlay-2 — shape of the [[upgrade]] row
- SHOULD tools/govkit/steps/conf_pins_home_dir.py :: derive_own_id — keys the before-image to the -2 id by swapping the predecessor's id for one call; not the adopter-rules pattern
- SHOULD tools/govkit/selftest.py :: check_pin_successor_staging — shape of an arm for a successor through the walk and the rollback
- SHOULD tools/govkit/selftest.py :: STEP_RUN_EXEMPT — two row changes owed, see the population in evidence
- SHOULD tools/govkit/upgrade_steps.py :: cmd_list_ids — the seed landed-steps is joined against; it prints retired step ids too, so the old row stays

## Unmet

- An image at the -2 id that also converges for an adopter killed part way through the old up — searched every program in tools/govkit/steps/, upgrade_steps.py and dKeyedImage's spec; nothing does both

## Evidence

VERDICT ON THE CANDIDATE. Confirmed for the witness program, the [[retired]] row and the descriptor row. Not safe to copy for where the before-image goes: there it is the outlier of the five successors, and TOOL-dKeyedImage-1 names it a defect (fork-1).

DEFECT REPRODUCED. I put commit 19b0156fae's overlay in a scratch tree. The old witness exits 1 naming repo.kickoff.f08. The old down also refuses there, exit 1: the overlay and the manifest both changed since the up. On this tree as it stands the old witness exits 0 with 36 units.

WHY THE CANDIDATE FITS. check_frozen accepts a landed row that disappears if a [[retired]] row names it. check_gov_first accepts the old id in the receipt for the same reason, then re-runs the new witness on gov's tree.

WHAT THE DROPPED COMPARISON PROTECTED. The old loop walks the units now in the overlay and asks whether each was once a §B bullet. A deleted fact was never noticed, so dropping the loop loses only the check on reworded or added units.

FORK-1, FOR THE SPEC. The spec brief settles the image under the predecessor's id. That has a cost it does not state. Staging: run_step_walk and run_reverse_walk find images by the row's own id, so with the image at the old id update --write leaves the moved facts, the manifest and the image unstaged at a fresh adopter. Rollback: for an adopter who already ran the old step and rolls back to a commit between the two landings, the -2 down would undo the old step's work, or refuse if a fact was edited since. TOOL-dKeyedImage-1 fixed this for the pins and lists playbook/adopter-rules-to-overlay-2 as the uncorrected twin, needing a -3 once landed. Moving the image to -2: cmd_up and cmd_down read the module global STEP_ID at call time, so the pins' swap would work here, and the up and down argvs would then name the new program. Cost of moving: an adopter killed after the overlay write but before the manifest write holds an image at the old id; by my reading a -2 up would hit the duplicate-tag refusal there, while the old id converges. I did not run that case. Decide before landing, because the row freezes then.

RECEIPT. Nothing in the unit's diff needs to touch .governance/install.json. Commit 8a285a09f did not, and the lander's gov-first walk writes it (push-main.sh, the 'steps: gov first onto' commit).

CENSUS OUTLIERS. Before-image at the predecessor's id, and exempted rather than spawned: playbook/adopter-rules-to-overlay-2 in both cases. Importing the sibling through sys.path: kickoff_card_into_binding.py, memory_front_matter.py, memory_retag.py.

BUG CLASSES. gotchas.py --for-paths over the paths to be touched gave 26 anchored and 7 universal classes; the return shape asks for none in that section. Worth a look: adopter-migration-sweep, a-spelling-change-strands-its-readers, fixture-passes-by-finding-nothing.

NOT CHECKED. No gate was run, and I did not check whether the descriptor edit owes a kit version bump.

POPULATION. Searched for all 55 step ids from upgrade_steps.py list --ids, plus step program paths and the two table headers, memory/builds left out. Verdict seam means the place owes a change; none-fits means it owes none.

Owes a change:
- tools/govkit/steps/kickoff_facts_witness.py · absent today · seam · new program
- tools/govkit/registry.toml · read · seam · [[retired]] row: old id, successor -2, surfaces = []
- tools/govkit/entries/kickoff-manifest.kit.toml · read · seam · row takes the -2 id and new witness argv; up and down per fork-1; comment updated
- tools/govkit/selftest.py · read · seam · delete the exempt row for the old witness; add an arm for the new one, or an exempt row; if fork-1 moves up and down, the old program's up and down exempt rows go too
- memory/project/landed-steps.txt · read · seam · add a row for the -2 id, old row kept; 8a285a09f missed this and ratchet (both ways) reported it
- help/upgrade-steps.md · read · seam · new id, its [[retired]] row and the witness sentence; 'Seven moves' stays
- help/orientation-card.md · read · seam · names the old id once
- memory/map/generated/symbols.json · hit · seam · regenerate, never hand-edit
- memory/project/code-purpose-pending.txt · read · seam · generated by code_enrich.py --write; no row if each new function has a docstring
- .governance/install.json · read · seam · -2 row, written by the lander

Owes none, but touches this step:
- tools/govkit/steps/kickoff_facts_to_overlay.py · read · none-fits · landed program, frozen
- tools/govkit/steps/kickoff_card_into_binding.py · read · none-fits · imports STEPS from the frozen program, unaffected
- .governance/steps/kickoff-manifest/facts-to-overlay.before.json · read · none-fits · record of the old up, stays
- tools/govkit/entries/playbook.kit.toml · read · none-fits · pattern only
- tools/govkit/steps/adopter_rules_witness.py · read · none-fits · pattern only, frozen
- memory/project/untouched-long-blocks.txt · ledger and gate leg read · none-fits · shrink-only, and the annotations leg does not run its budget arm; newer step programs hold no row
- .gitattributes · read · none-fits · the tools/govkit/steps/*.py glob covers the new file
- .memory-tree.conf · hit · none-fits · names the ledger file, not its rows
- tools/policy/check_policy.py · hit · none-fits · names the ledger, not its rows
- tools/govkit/upgrade_steps.py · read · none-fits · reads rows generically
- tools/govkit/usage.toml · hit · none-fits · lists other step programs; no help page gives a command for this one

## Establishes

- seam-1 · seam · tools/govkit/steps/kickoff_facts_to_overlay.py :: read_where
- seam-2 · seam · tools/govkit/steps/kickoff_facts_to_overlay.py :: parse_fact_bullets
- seam-3 · seam · tools/govkit/steps/kickoff_facts_to_overlay.py :: derive_fact_plan
- seam-4 · seam · tools/govkit/steps/kickoff_facts_to_overlay.py :: load_overlay
- seam-5 · seam · tools/govkit/steps/adopter_rules_witness.py :: load_predecessor
- seam-6 · seam · tools/govkit/steps/kickoff_card_into_binding.py :: STEPS
- seam-7 · seam · tools/govkit/registry.toml :: playbook/adopter-rules-to-overlay
- seam-8 · seam · tools/govkit/entries/playbook.kit.toml :: playbook/adopter-rules-to-overlay-2
- seam-9 · seam · tools/govkit/steps/conf_pins_home_dir.py :: derive_own_id
- seam-10 · seam · tools/govkit/selftest.py :: check_pin_successor_staging
- seam-11 · seam · tools/govkit/selftest.py :: STEP_RUN_EXEMPT
- seam-12 · seam · tools/govkit/upgrade_steps.py :: cmd_list_ids
- fork-1 · fork · the successor's before-image stays at the predecessor's id, or moves to the -2 id
- finding-1 · finding · the STEP_RUN_EXEMPT row for kickoff_facts_to_overlay.py witness must be deleted, or the step census reds it as unknown
- finding-2 · finding · the dropped comparison never caught a deleted fact, only a reworded or added one
