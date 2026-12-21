# TOOL-dSettledFork-1 leg-tail 3 — remote literals (kit code names no remote) failed in run unattended-179781580721201525735-1760698

**Serves:** leg-tail TOOL-dSettledFork-1

- **Leg:** remote literals (kit code names no remote)
- **Hash:** 7c58c82cbac73f3b666979bb5a4c36db66b91843
- **Run:** unattended-179781580721201525735-1760698
- **Sha:** 397098aed5dc209defc60f9e32c88c6df3e40e8e
- **Cause:** run:dSettledFork

```
# run-gates | leg remote literals (kit code names no remote) | exit 1
tools/unattended/landing_run.py@71e526f5:97:    --land) git push -q origin HEAD:main || exit 3 ;;
tools/unattended/landing_run.py@71e526f5:294:    run_fixture_git(fx, "push", "-q", "origin", "main")
tools/unattended/landing_run.py@71e526f5:295:    run_fixture_git(fx, "fetch", "-q", "origin")
remote-literals: FAILED — 3 line(s) in 361 file(s) name a remote by literal. Resolve it through the remote ladder (resolve_remote / resolve_remote_sh in the gov lib dir, inlined), never by name.
```
