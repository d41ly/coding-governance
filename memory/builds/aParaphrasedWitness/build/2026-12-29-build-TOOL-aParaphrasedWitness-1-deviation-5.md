# TOOL-aParaphrasedWitness-1 deviation 5 — the up refuses on bytes alone, with one remedy and no verdict on the earlier up

**Serves:** deviation TOOL-aParaphrasedWitness-1

- **Departs from:** `TOOL-aParaphrasedWitness-1@rev-3` [4. Design, Undoing a killed up]
- **Hand-off:** spec-to-code
- **Before:** rule 2 and the inventory give `check_up_finished`, which calls an earlier up finished or stopped and picks one of two remedies. The manifest is the path the image lists, not the one the `manifest_path` answer names. Rule 3 returns wherever the manifest is past its before bytes. A kill inside the manifest write is said to refuse where the up is reached, whichever step wrote.
- **After:** `check_up_finished` is gone. `remove_stopped_up` undoes only where the image lists the manifest `manifest_path` answers, that manifest holds its before bytes and every other path its before bytes or after hash. It returns over the predecessor image with the manifest moved on, and over the `-2` image with every path at its after hash and the answer the listed path or none. Anything else is refused, exit 1, nothing written, with one remedy. The docstring and the help page say that a manifest the predecessor killed up cut short is not seen.
- **Cause:** builder discovery
- **Reason:** round 2 of the closing review, H1, H2 and M2: each verdict on whether an up finished was wrong in some state, and the remedy it picked then lost facts. The return asks the answered path too, since the predecessor up over an image that does not list that path would raise a KeyError.
- **Evidence:** `tools/govkit/steps/kickoff_facts_moved.py#remove_stopped_up`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aParaphrasedWitness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aParaphrasedWitness-1
- **Made-by:** lease-aParaphrasedWitness
- **Origin:** written
