# TOOL-aProppedDoor-2 deviation 33 — each commit of an opening is compared with a tree the verb vouches for, entry by entry, and no path passes by its name

**Serves:** deviation TOOL-aProppedDoor-2

- **Departs from:** `TOOL-aProppedDoor-2@rev-2` [§4 The steps]
- **Hand-off:** spec-to-code
- **Before:** step 6 judges the stage again at check 114 only where step 4 left a path out, and deviation 29 has each commit ask check_opening_writes of the stage in its paths form, against HEAD.
- **After:** write_opening_stage takes the tree the stage was judged by, which is what check 114 judged for the opening and HEAD for the two held records. An entry that differs from it is admitted only where its blob is the one git stores for the bytes the verb wrote and its mode did not move; the preflight adds the run record and the archive it moved a finished record to. Any other entry stops the commit and is named.
- **Cause:** builder discovery
- **Reason:** items 1 and 4 of round 2: the names alone let a settings file or a file of another build through that a second process staged, and refused an opening that takes back a stray file, since HEAD still holds it.
- **Evidence:** tools/unattended/unattended.sh#write_opening_stage
- **Risk:** stricter
- **Approver:** author, the gov-builder pass of aProppedDoor under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-aProppedDoor-3
- **Made-by:** lease-aProppedDoor
- **Origin:** written
