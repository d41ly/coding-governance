# DEPL-dShippedRelease-53 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-53
**Caused-by:** DEPL-dShippedRelease-53

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each
line below was seen through `deploy_fixture.py --case core-walk-unplanted`, over a bare remote and its clones,
`RUN_CLAIMS` on, no landing record planted.

**Evidences:** DEPL-dShippedRelease-53
- AC1 — `core-walk-unplanted` — with a green verdict planted and no record, `--deploy core` exits 0 on `green · record
  pending`, `--deploy record` writes the record, and `read-landing` in the other clone prints `core` as `green` and
  `patch-key` as `-`.
- AC2 — `core-walk-unplanted` — with a red planted the same walk leaves `core` as `red` and `patch-key` equal to what
  `derive_red_key` answers, and `intake.py ratifies` of that key prints `ratifies · landing`.
- AC3 — `core-walk-unplanted` — `--deploy field <sha> core green` with no ref exits 1 on `absent`, and the remote still
  holds no ref.

The case also records a red that nobody filed: `core` reads `red`, `patch-key` stays `-` and `core-settled` stays
`open · unfiled`. A second refusal before the record exits 4 on `record pending`, and a setter that crashed reads `not
recorded`. The cases `core-routes`, `core-republish`, `landing-written` and `landing-idempotent` hold beside it.
