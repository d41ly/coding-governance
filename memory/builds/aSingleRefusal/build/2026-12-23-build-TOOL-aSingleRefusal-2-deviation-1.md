# TOOL-aSingleRefusal-2 deviation 1 — a first commit is not graded by the message arm

**Serves:** deviation TOOL-aSingleRefusal-2

- **Departs from:** TOOL-aSingleRefusal-2@rev-1 [4. Design]
- **Hand-off:** spec-to-code
- **Before:** the commit graded is parented on `HEAD`, or on nothing in a repository with no commit
- **After:** it is parented on `HEAD` alone; in a repository with no commit the arm exits 2, as it did, and the hook prints that and lets the commit through
- **Cause:** builder discovery
- **Reason:** the arm reads the tree of `HEAD` to check the conf before it can grade anything, and that read refuses where no commit exists, so a branch for the parentless commit could never run
- **Evidence:** tools/memory-tree/routed_commits.py#main, whose `--red-fix-message` arm answered `Not a valid object name HEAD` with exit 2 in a fresh repository
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of aSingleRefusal under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aSingleRefusal-2
- **Made-by:** lease-aSingleRefusal
- **Origin:** written
