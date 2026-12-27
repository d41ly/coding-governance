# DEPL-dShippedRelease-59 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-59
**Caused-by:** DEPL-dShippedRelease-59

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Every
criterion was seen through `deploy_fixture.py --case engine-records`, over a bare remote and its clones, `RUN_CLAIMS` on; the
names below are other names of that case.

**Evidences:** DEPL-dShippedRelease-59
- AC1 — `engine-records-queued` — with `fixtureTwo` queued ahead under the default order, `admit --slug fixture` exits 0 and
  prints `admit — fixture · records-only · no queue order` and nothing else. The landing of AC2 then runs with that build and
  `tNext` still queued: the records commit reaches the default branch and both entries stand where they stood.
- AC2 — `engine-records-owner-orders` — under `landing.order = "owner-orders"` with no order given, `run_records_landing`
  through this tree's own lander ends on `records — landed · fixture`.
- AC3 — `engine-records-unqueued` — the criterion's `python deploy_items.py admit --slug fy`, asked here for the fixture's own build:
  `admit --slug tNext` with no entry and `fixtureTwo` the head exits 3, and the queue ref
  ends on an entry of `tNext`.
- AC4 — `engine-records-held` — a planted lander that exits 5 leaves `records — held · landing queue`, exit 3, and no
  `--release` in its log. One that exits 1 leaves exit 3 and one `--release --slug fixture`. The exit 6 is the real lander's,
  another build holding the ticket: `records — held · landing turn`, exit 3. The mail ref stays where it was each time.

The same case holds `test_records_landing` false before the landing has a record, for another build, over a commit with no
trailer and over one outside the build's folder, and true with the commit of the build's move in the range.

Seen to fail: the check over a commit outside the folder read MISSED while its planted path was one that git ignores there,
so nothing was committed, and those of AC4 read MISSED while the planted lander was not the one that ran.

**Owed.** The hook refuses `--all` and `--selftest` to this role, so the legs over `deploy_fixture.py` and `deploy_items.py`
are owed their own reading, and the `New arm:` line its RED, `test_records_landing` answering false, and its green, at the close.
