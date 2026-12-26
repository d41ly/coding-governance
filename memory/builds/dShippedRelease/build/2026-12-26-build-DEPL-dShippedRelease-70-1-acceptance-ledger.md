# DEPL-dShippedRelease-70 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-70
**Caused-by:** DEPL-dShippedRelease-70

The builder pass of 2026-12-26, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each
line below was seen through `deploy_items.py --fixture --plant <case>`, a bare remote and two clones, the commit prepared
by this tree's own lander and another build's landing on top of it.

**Evidences:** DEPL-dShippedRelease-70
- AC1 — `outcome-buried` — the lander's record deleted, `outcome` prints `landed-ungated` with the commit's first parent,
  exit 0, in the clone that landed it and in the other. With the test put back to the tip compare the case is MISSED.
- AC2 — `outcome-unlanded` — a commit pushed to its run branch alone: `outcome` prints `unlanded`, exit 1, in both clones,
  and `landing-body` refuses it by that class. With containment forced true the case is MISSED.
- AC3 — `outcome-dead-remote` — the commit AC1 reads, then the remote gone: exit 2 and no class, in both clones. With the
  unread tip answered as a class the case is MISSED.

Two cases of `deploy_fixture.py` were run beside them. `landing-takeover` records the landing on the tip and again under a
later one; `landing-idempotent` leaves no record for an `unlanded` commit, nor for one whose local record claims a landing.

**The arm.** The `New arm:` line is written: the three plants, which `deploy_items.py --selftest` runs. The breaks above
were made in memory; the arm's RED and its green are OWED to the close, the staged break being the tip compare.
