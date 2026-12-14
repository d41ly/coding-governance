# KICK-dReboundCard-3 deviation 5 — R5's remedy is built in an awk variable named why, since the spec's w is the H1 scan's array in the same program

**Serves:** deviation KICK-dReboundCard-3

- **Departs from:** `KICK-dReboundCard-3@rev-1` [§4 The change]
- **Hand-off:** spec-to-code
- **Before:** §4 The change, step 1, names the reason variable w: w is brief " is not a tracked file", and w gains the remedy.
- **After:** the reason is held in why: why is brief " is not a tracked file", gaining ": it is in this tree untracked, and git add -- " brief " admits it" where the path opens; the refusal's text, the file open and the verdict are as §4 states.
- **Cause:** builder discovery
- **Reason:** awk variables are global to the program, and R4's H1 scan in the same END block runs split(l, w, /[ \t]+/), so w is an array there; assigning it a string is GNU Awk's fatal 'attempt to use array in a scalar context' once a unit line has been scanned, which every route reaching R5 has.
- **Evidence:** check_card_route's awk at the pass's base holds split(l, w, /[ \t]+/) in the R4 loop that precedes R5's arm; the built arm, named why, refused the probe brief with the remedy and appended it once staged, over a scratch clone. (DERIVED from the builder's read of manifest-check.sh and its probe)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass, under the build README's author-recorded value
- **Follow-through:** gap variable-name
- **Caused-by:** KICK-dReboundCard-3
- **Made-by:** lease-dReboundCard
