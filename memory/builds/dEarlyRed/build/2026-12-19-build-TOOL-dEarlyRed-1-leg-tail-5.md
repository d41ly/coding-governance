# TOOL-dEarlyRed-1 leg-tail 5 — cleanup posture (a tree removal that swallows its error) failed in run unattended-17977046880528976906-1668

**Serves:** leg-tail TOOL-dEarlyRed-1

- **Leg:** cleanup posture (a tree removal that swallows its error)
- **Hash:** 0347b61c1767580a0a0c7820ad03129f86fb3e0c
- **Run:** unattended-17977046880528976906-1668
- **Sha:** 3f56e650460088422d77b99ebcc239a14e67f822
- **Cause:** run:dEarlyRed

```
# run-gates | leg cleanup posture (a tree removal that swallows its error) | exit 1
encoding-posture: 1 finding(s) over 267 tracked *.py. A tree removal that swallows its error leaves git's read-only objects in the temp folder on Windows: call remove_tree, the remove_tree_py block, which clears the bit and retries.
  tools/run-gates/attr_cache.py: 1 tree removal(s) that swallow their error [cleanup] and no registry row declares them — call remove_tree, the remove_tree_py block
  - [cleanup] tools/run-gates/attr_cache.py@afb23a8d:251:17 — rmtree(..., ignore_errors=True) swallows its error
```
