# TOOL-aSingleRefusal-1 deviation 1 — the index render of a commit given no paths keeps the generator's narrower dirt rule

**Serves:** deviation TOOL-aSingleRefusal-1

- **Departs from:** TOOL-aSingleRefusal-1@rev-1 [2. Scope]
- **Hand-off:** spec-to-code
- **Before:** S7 declines every render unless the work tree holds nothing but what the commit holds
- **After:** the map's render, and the index's for a commit given paths, read the whole work tree; the index's for every other form keeps `gen_build_index.py --write-staged`, which declines on an unstaged change to a render input alone and does not look at untracked files
- **Cause:** builder discovery
- **Reason:** S7 cannot hold beside section 4, which keeps the staged mode for those forms, and section 3, which bars an edit of the generator; the narrower rule is what lands today, and it covers every tracked file the index render reads
- **Evidence:** .githooks/pre-commit, tools/memory-tree/gen_build_index.py#check_staged_write and help/commit-render.md
- **Risk:** loosening
- **Approver:** author, the gov-builder pass of aSingleRefusal under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSingleRefusal-1
- **Made-by:** lease-aSingleRefusal
- **Origin:** written
