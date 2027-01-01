# TOOL-aPunctualBrief-1 leg-tail 2 — cleanup posture (a tree removal that swallows its error) failed in run unattended-179882037557212431090-3130788

**Serves:** leg-tail TOOL-aPunctualBrief-1

- **Leg:** cleanup posture (a tree removal that swallows its error)
- **Hash:** c0cd6839746af3800658152d4226c570d7a028a0
- **Run:** unattended-179882037557212431090-3130788
- **Sha:** 42e4d89ff7f1aafb32bf54c26dab72b99be1c311
- **Cause:** run:aPunctualBrief

```
# run-gates | leg cleanup posture (a tree removal that swallows its error) | exit 1
encoding-posture: 1 finding(s) over 350 tracked *.py. A tree removal that swallows its error leaves git's read-only objects in the temp folder on Windows: call remove_tree, the remove_tree_py block, which clears the bit and retries.
  tools/roles/render_agents.py: the registry declares 4 [cleanup] site(s) and the scan measures 5 — the count may fall with the sites and may not rise
```
