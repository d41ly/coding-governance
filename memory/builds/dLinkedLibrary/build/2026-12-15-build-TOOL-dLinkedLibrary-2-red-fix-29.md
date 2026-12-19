# TOOL-dLinkedLibrary-2 red-fix 29 — cleanup posture (a tree removal that swallows its error) fixed in 9561fffe

**Serves:** red-fix TOOL-dLinkedLibrary-2

- **Leg:** cleanup posture (a tree removal that swallows its error)
- **Red line:** [cleanup] rmtree(..., ignore_errors=True) swallows its error, four sites in tools/codebase-map/house_index.py
- **Files:** memory/map/generated/symbols.json, tools/codebase-map/house_index.py
- **Commit:** 9561fffe3f393ae56a7c017e2bcf7c0e53dc7da6
- **Rerun:** the leg's own command, `encoding_posture.py --cleanup`, prints OK over 264 tracked *.py, and the embedded `remove_tree_py` block diffs empty against `tools/lib/owned_scratch.py` (PINNED, both at 9561fffe)
- **Caused-by:** TOOL-dLinkedLibrary-2
