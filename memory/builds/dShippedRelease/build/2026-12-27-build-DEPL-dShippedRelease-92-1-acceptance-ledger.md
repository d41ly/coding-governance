# DEPL-dShippedRelease-92 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-92
**Caused-by:** DEPL-dShippedRelease-92

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Both
criteria were seen by one case run alone, over a bare remote and its clones, `RUN_CLAIMS` on.

**Evidences:** DEPL-dShippedRelease-92
- AC1 — `python deploy_fixture.py --case engine-records-snapshot` — another name of `engine-records`. Its walk commits the
  recommendation and then the card's snapshot, `card.store` and `card.snapshot` both read from the policy's default, and a
  records commit is made on top. `test_records_landing` is true over those three, from one read of the range. With
  `fixtureTwo` queued ahead the driver's records landing prints `records-only · no queue order` and reaches main, the snapshot
  and the recommendation in it.
- AC2 — `python deploy_fixture.py --case engine-records-foreign` — another name of `engine-records`. One more snapshot of the
  build keeps the test true. A product path under `Pass: none`, a snapshot naming another slug, one with a path outside the
  folder, one whose slug only begins like the build's and one that carries a unit's `Pass:` each make `test_records_commit`
  false for the commit and `test_records_landing` false for the range.

A scratch probe drove the same checks over a small world with two breaks staged. A rule that takes one commit alone misses
AC1, and a `test_records_commit` that is always true misses AC2. The probe also read a file moved into the folder from outside
as false, a merge as false, and a path with a non-ASCII name in the folder as true.

The split costs no git process: the range and its paths came from two reads and now come from one, through the memory-tree
kit's `read_commits`. `check_records_tree` reads what lies outside the folder from the same rows. The two new checks join a
world that stood, and the snapshot they need is the one the walk had already committed.
