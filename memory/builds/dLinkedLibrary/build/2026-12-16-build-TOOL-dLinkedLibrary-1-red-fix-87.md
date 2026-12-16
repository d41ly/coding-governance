# TOOL-dLinkedLibrary-1 red-fix 87 — leak shapes fixed in c55b333b

**Serves:** red-fix TOOL-dLinkedLibrary-1

- **Leg:** leak shapes (every leftover ends within its bound)
- **Red line:** reread stays-blind RED: expected UNSURE after 3 read(s), and read UNSURE after 3, a gap under the tick (PINNED, leak_shapes.py check_rereads at 1d630c63)
- **Files:** tools/process-monitor/leak_shapes.py
- **Commit:** c55b333bd25784889201761b0e7a0c8b50b67615
- **Rerun:** `check_rereads()` over five runs: 0 reds each; with the clock slack forced to 0: 3 reds
- **Caused-by:** TOOL-dLinkedLibrary-1
