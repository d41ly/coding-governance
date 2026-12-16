# TOOL-dLinkedLibrary-23 red-fix 66 — govkit acceptance matrix fixed in d1cf6cb6

**Serves:** red-fix TOOL-dLinkedLibrary-23

- **Leg:** govkit acceptance matrix
- **Red line:** FAIL scratch install: the declared leg set and the stated expectations are the same set (PINNED, the bar's log at 3a01b89b)
- **Files:** tools/govkit/matrix.py
- **Commit:** d1cf6cb6cb4d5e3b3ae05b822a5d3cc5d7f820e6
- **Rerun:** the leg's own command, `matrix.py`, exits 0 with `all arms held` over 7 repo shapes (PINNED, over the tree that became d1cf6cb6), and its three `adopt instructions selftest` arms are graded ok, not skipped: argv resolves, the stated verdict prints, no traceback
- **Caused-by:** TOOL-dLinkedLibrary-23
