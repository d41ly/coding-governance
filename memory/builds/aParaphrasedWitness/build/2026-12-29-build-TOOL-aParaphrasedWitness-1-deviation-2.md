# TOOL-aParaphrasedWitness-1 deviation 2 — a stopped up is undone and started afresh, and a file at neither recorded state refuses the up

**Serves:** deviation TOOL-aParaphrasedWitness-1

- **Departs from:** `TOOL-aParaphrasedWitness-1@rev-2` [4. Design, Taking over a killed up]
- **Hand-off:** spec-to-code
- **Before:** S3, section 4 and the inventory give `write_stopped_image`, which moves the before-image of a killed predecessor up to the `-2` id for the up to re-run over, and returns without a word where a listed path is at neither recorded state.
- **After:** `remove_stopped_up` judges the image an earlier up left, the `-2` one or else the predecessor one. With the manifest at its before bytes and every other path at its before bytes or after hash it puts those paths back, removes the image and lets the up start afresh. With a path at neither state it refuses, exit 1, and writes nothing. The predecessor image of a finished up is left alone, as specified. The manifest is the path the image lists beside the overlay, not the one the `manifest_path` answer names.
- **Cause:** builder discovery
- **Reason:** round 1 of the closing review, H1, H2 and L1: the up re-ran over its own finished image and lost every later edit, imaged an overlay cut short by a kill as the adopter one, and refused a killed up once a kit prefix had moved.
- **Evidence:** `tools/govkit/steps/kickoff_facts_moved.py#remove_stopped_up`
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aParaphrasedWitness under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aParaphrasedWitness-1
- **Made-by:** lease-aParaphrasedWitness
- **Origin:** written
