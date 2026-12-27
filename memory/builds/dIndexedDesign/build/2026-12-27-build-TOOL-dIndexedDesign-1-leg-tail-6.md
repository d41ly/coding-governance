# TOOL-dIndexedDesign-1 leg-tail 6 — remote literals (kit code names no remote) failed in run unattended-17983812595974444880-294053

**Serves:** leg-tail TOOL-dIndexedDesign-1

- **Leg:** remote literals (kit code names no remote)
- **Hash:** 3ceaefa5a2b6eb97e7f083fe7c7aae9241f69b47
- **Run:** unattended-17983812595974444880-294053
- **Sha:** 6fcd3feb61b798328003330abfd1422e12650724
- **Cause:** run:dIndexedDesign

```
# run-gates | leg remote literals (kit code names no remote) | exit 1
tools/memory-tree/design_lib.py@882fb555:1639:    only on `refs/remotes/origin/other`, whose commit is returned, else HEAD. A `top` holding anything is refused."""
tools/memory-tree/design_lib.py@882fb555:1664:        run_scratch_git(root, "update-ref", "refs/remotes/origin/other", "HEAD")
tools/memory-tree/design_lib.py@882fb555:1666:        return run_scratch_git(root, "rev-parse", "refs/remotes/origin/other")
remote-literals: FAILED — 3 line(s) in 454 file(s) name a remote by literal. Resolve it through the remote ladder (resolve_remote / resolve_remote_sh in the gov lib dir, inlined), never by name.
```
