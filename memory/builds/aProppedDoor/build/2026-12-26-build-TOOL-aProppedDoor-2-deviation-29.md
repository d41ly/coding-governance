# TOOL-aProppedDoor-2 deviation 29 — an opening stages the paths its generator reports writing, and judges every stage before it commits

**Serves:** deviation TOOL-aProppedDoor-2

- **Departs from:** `TOOL-aProppedDoor-2@rev-2` [§4 The steps]
- **Hand-off:** spec-to-code
- **Before:** step 5 stages whatever became dirty or untracked during the render, and step 6 judges the stage again only where step 4 left a path out.
- **After:** the generator gains --write --blobs, which names each path it wrote with its blob; the opening and the held record stage those alone, name every other change and leave it, and each of their commits first asks check_opening_writes of the stage in its paths form. A commit is taken for the verb's own by its parent and subject, not by a moved HEAD.
- **Cause:** builder discovery
- **Reason:** item 3 of round 1: a file another process saved during the render went into the opening commit, and under published it was pushed before anything judged it.
- **Evidence:** tools/unattended/unattended.sh#write_opening_stage
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-2
- **Made-by:** lease-aProppedDoor
- **Origin:** written
