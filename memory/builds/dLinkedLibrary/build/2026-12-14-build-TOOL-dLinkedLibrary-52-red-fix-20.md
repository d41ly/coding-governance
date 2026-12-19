# TOOL-dLinkedLibrary-52 red-fix 20 — annotations fixed in e9af0bdd

**Serves:** red-fix TOOL-dLinkedLibrary-52

- **Leg:** annotations
- **Red line:** annotations: resolve: tools/memory-tree/record_origin.py:263 · cites memory/builds/dNew/, which git does not track
- **Files:** tools/memory-tree/record_origin.py, tools/memory-tree/reuse_entries.py, tools/push-main.test.sh
- **Commit:** e9af0bdd05b196e57f103694020b0a41b6ca70ce
- **Rerun:** python3 tools/memory-tree/annotations.py check --only markers,grammar,resolve,feature,span exits 0, resolve 0 findings
- **Caused-by:** TOOL-dLinkedLibrary-52
