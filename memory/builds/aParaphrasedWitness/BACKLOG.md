# aParaphrasedWitness — asks

## Asks
- TOOL-aParaphrasedWitness-2 · filed 2026-12-29 · THE ADOPTER-RULES SUCCESSOR KEEPS ITS BEFORE-IMAGE AT THE OLD STEP'S ID. `playbook/adopter-rules-to-overlay-2` runs the frozen program of the step it succeeds, so its image is written under the predecessor's id. The walk stages, and the rollback finds, an image by the row's own id: a fresh adopter's moved rules stay unstaged, and a rollback to a commit between the two landings runs the old step's down. TOOL-dKeyedImage-1 names it as the uncorrected twin of the pins it fixed · seen `tools/govkit/entries/playbook.kit.toml` matching `adopter_rules_to_overlay.py", "up"` · accept a `-3` successor keeps its image at its own id, and a rollback to a commit between the landings leaves the moved rules in place
- TOOL-aParaphrasedWitness-3 · filed 2026-12-29 · A RETIRED STEP'S PROGRAM IS NO LONGER FROZEN, THOUGH ITS SUCCESSOR RUNS IT. `check_frozen` compares the programs that a live row's argv names, and a `[[retired]]` row carries no argv. So an edit of `kickoff_facts_to_overlay.py`, or of a program another successor loads, passes `step-rows-frozen` while it changes what a landed step does on adopters. Found by the closing review of this build, item M1 · seen `tools/govkit/upgrade_steps.py` matching `def check_frozen` · accept `step-rows-frozen` reds on an edit of a program that a landed row, live or retired, ever named

## Dispositions
- SEV · TOOL-aParaphrasedWitness-2 · MED · an adopter's update leaves the moved rules out of its stage, and a rollback can undo a step it should keep
- KEEP · TOOL-aParaphrasedWitness-2 · the accepted brief changes no other upgrade step, so a later build takes it
- SEV · TOOL-aParaphrasedWitness-3 · MED · a landed step can change on adopters with no gate red
- KEEP · TOOL-aParaphrasedWitness-3 · it widens a gate over every step, outside the accepted brief, so a later build takes it
