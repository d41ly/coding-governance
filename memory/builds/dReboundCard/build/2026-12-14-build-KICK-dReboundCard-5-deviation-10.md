# KICK-dReboundCard-5 deviation 10 — AC12's first staged break prints the door's shape fallthrough, not cannot write

**Serves:** deviation KICK-dReboundCard-5

- **Departs from:** `KICK-dReboundCard-5@rev-1` [§6 AC12]
- **Hand-off:** spec-to-code
- **Before:** AC12's red case says that with the `"shape ready")` case deleted from `write_card_rebind`'s refusal switch, round one prints `cannot write`.
- **After:** with that case deleted, `CARD_DOOR_WHY=shape ready` falls to the `shape\ *` arm, so round one prints `holds ready READY lines after its startup lines, not one; rewrite it with --card --write --session t1, and nothing was rebound`. The `rebind-door` plant's round-one row is MISSED all the same, since it greps the pair refusal's words.
- **Cause:** builder discovery
- **Reason:** the switch's `shape\ *` arm, which the spec did not read, precedes the `*` arm that prints `cannot write`; the plant is red under the break either way, so the criterion's red observation holds and only its predicted words differ.
- **Evidence:** `bash skills/session-kickoff/card-store.fixture.sh --plant rebind-door` with the case line deleted printed the shape-ready row MISSED with that line, and the shape-1 row held. (DERIVED from the builder's staged run)
- **Risk:** editorial
- **Approver:** author, the gov-builder pass, under the build README's author-recorded value
- **Follow-through:** gap ac12-red-words
- **Caused-by:** KICK-dReboundCard-5
- **Made-by:** lease-dReboundCard
