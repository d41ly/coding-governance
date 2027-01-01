# TOOL-aParaphrasedWitness-1 deviation 6 — the down's refusal names two histories and a way out of each

**Serves:** deviation TOOL-aParaphrasedWitness-1

- **Departs from:** `TOOL-aParaphrasedWitness-1@rev-3` [4. Design, The program]
- **Hand-off:** spec-to-code
- **Before:** a receipt row `applied` with no `via`, no image of either step and the facts bullet mean that an up of this step ran and its image is lost, and the refusal says so.
- **After:** the condition is the same. The refusal, the docstring and the help page say that either an up ran and its image is lost, or a walk stopped at this step, wrote nothing and passed later. The way out of the second is to remove the row of this step from `steps` in the receipt and run the rollback again.
- **Cause:** builder discovery
- **Reason:** round 2 of the closing review, M1: the walk writes the same row in both histories, so the refusal was false in the second and neither remedy fitted it.
- **Evidence:** `tools/govkit/steps/kickoff_facts_moved.py#cmd_down`
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aParaphrasedWitness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aParaphrasedWitness-1
- **Made-by:** lease-aParaphrasedWitness
- **Origin:** written
