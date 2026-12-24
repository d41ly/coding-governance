# TOOL-dKeyedImage-1 deviation 1 — "staged" is read as no listed path left with an unstaged change, not as a path in the cached diff

**Serves:** deviation TOOL-dKeyedImage-1

- **Departs from:** `TOOL-dKeyedImage-1@rev-1` [4. Design]
- **Hand-off:** spec-to-code
- **Before:** S6's table and AC5 have `git diff --cached --name-only` hold every path `read_image_paths(clone, row.id)` lists after the walk, and S7 has `read_staged_paths(tree)` return `git diff --cached --name-status` as `{path: status}`, a listed path missing from it a red
- **After:** `tools/govkit/upgrade_walk.py#read_staged_paths` returns every path `git status --porcelain=v2 --untracked-files=all --ignored=matching` names as `{path: XY}`; a listed path is unstaged where its working-tree status is not a space, and the image must carry an index status; the S6 arm reuses that reader and also asserts `M ` for `.memory-tree.conf` and `A ` for the `-2` image after the walk, `M ` and `D ` after the rollback
- **Cause:** builder discovery
- **Reason:** the `-2` image lists `memory/project/row-duplicates.txt`, and over gov's clone the seed writes the bytes gov already commits there, so the path is staged with no difference from HEAD and the cached diff omits it: the spec's predicate reds on a correct tree, while the status reading still reds at `8674b893`, where the conf reads ` M` and no `-2` image exists
- **Evidence:** `tools/govkit/upgrade_steps.py#write_step_staged`
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of dKeyedImage under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dKeyedImage-1
- **Made-by:** lease-dKeyedImage
- **Origin:** written
