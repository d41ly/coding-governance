# DEPL-dShippedRelease-1 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-1
**Caused-by:** DEPL-dShippedRelease-1

The builder pass of 2026-12-26, node d. It ran no merge bar and no self-test, and no gate leg but the naming lexicon. AC1
to AC7 were seen through `deploy_fixture.py`, each case over a bare remote and two clones that run this tree's driver,
before the leg that now runs it was declared. Each planted break was made in memory or in a scratch copy of the driver.

**Evidences:** DEPL-dShippedRelease-1
- AC1 — `landing-written` — this tree's lander lands in one clone, `--deploy record` runs there and `read-landing` in the
  other prints every field of `LANDING_FIELDS` in order, `pre-push` the hook's run id. With the ref written on one node
  alone the case is MISSED.
- AC2 — `landing-idempotent` — a second record prints `already recorded` and the ref stands, from the other clone and after
  a field moved too; the classes `refused`, `held` and `unreachable`, and a commit the default branch lacks, exit 1 by
  name and leave no ref.
- AC3 — `landing-takeover` — the clone with no outcome record writes `landed-ungated` and `ungated · no outcome record on
  this node`.
- AC4 — `landing-forged` — a foreign `sha` field, a foreign header, a field unknown, missing or repeated, an outcome that is
  no landing, and a commit the default branch lacks are each refused by name; unplanted the record reads. With the body
  check out, and with the containment check out, the case is MISSED.
- AC5 — `landing-field-race` — a write beaten to its push by another clone's whole write is lost once and applied again, two
  started at once both land, every value stands on the tip and the history is one line of parented commits; a remote that
  does not answer reads `dead probe` at exit 2. With no retry the case is MISSED.
- AC6 — `landing-field-guard` — each identity field is not settable at exit 2, a value of two lines or of none is refused,
  and an equal value leaves the ref where it was.
- AC7 — `landing-dark` — both forms say `not written: RUN_CLAIMS is off` at exit 0 and the remote holds no governance ref.
  With the switch out of the writer the case is MISSED.
- AC8 — `record-kinds.toml` — a probe reads the row's fields equal to its source literal and to `LANDING_FIELDS`, and no
  `[[stand-in]]` row names the item; `record_kinds.py --check` and `loop_table.py check` are OWED to the close.
- AC9 — `tools/gate-legs.json` — parsed, the `deploy items` row's argv ends in `deploy_fixture.py` and `--all`; the one-line
  `git grep` of the criterion matches no rendered row.

**The arm.** The `New arm:` line is written: `deploy_fixture.py --all`. Its RED and its green at the bar are OWED to the
close, the staged break being `check_landing_body` taken out of `read_landing`.
