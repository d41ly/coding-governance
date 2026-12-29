# TOOL-aParaphrasedWitness-1 deviation 3 — the down is the program's own and its exit is the verdict

**Serves:** deviation TOOL-aParaphrasedWitness-1

- **Departs from:** `TOOL-aParaphrasedWitness-1@rev-2` [4. Design, The program]
- **Hand-off:** spec-to-code
- **Before:** the down verb is `pre.cmd_down`, a down with no `-2` image restores nothing and exits 0, and the row declares no `reverted`.
- **After:** `cmd_down` exits 1 naming the absent `-2` image where the facts bullet is in the section, the receipt records this step `applied` with no `via`, and no predecessor image exists. Every other down is `pre.cmd_down`. The row declares `reverted = "down-exit"`.
- **Cause:** builder discovery
- **Reason:** round 1 of the closing review, M2: the witness still holds over facts the predecessor moved, so a rollback after one stopped walk could not pass the step, and the key without the check would certify a rollback over a lost image.
- **Evidence:** `tools/govkit/steps/kickoff_facts_moved.py#cmd_down`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aParaphrasedWitness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aParaphrasedWitness-1
- **Made-by:** lease-aParaphrasedWitness
- **Origin:** written
