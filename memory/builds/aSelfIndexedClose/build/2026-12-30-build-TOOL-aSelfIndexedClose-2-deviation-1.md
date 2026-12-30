# TOOL-aSelfIndexedClose-2 deviation 1 — the pass commit carries the rendered live index too

**Serves:** deviation TOOL-aSelfIndexedClose-2

- **Departs from:** TOOL-aSelfIndexedClose-2@rev-1
- **Hand-off:** spec-to-code
- **Before:** §4 Files touched lists eight paths, and `memory/LIVE.md` is not one of them.
- **After:** the pass commit also holds `memory/LIVE.md`, rendered by `gen_build_index.py --write`, with the build README and the spec's record table that the same render moves for this record.
- **Cause:** builder discovery
- **Reason:** the docstring of `check_brief_texts_arm` names the unit id in tracked product source, which raises the Landed-unclosed count of the build in `memory/LIVE.md` from 0 to 1, and the pre-commit hook refuses a commit whose index differs from a fresh render.
- **Evidence:** the hook refused the first commit attempt with `memory/LIVE.md (stale — differs from a fresh render)`, and the render then moved that one row of it. (DERIVED from the hook's own output)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass, under the policy value `build.divergence: proceed-recorded`
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSelfIndexedClose-2
- **Made-by:** lease-aSelfIndexedClose
- **Origin:** written
