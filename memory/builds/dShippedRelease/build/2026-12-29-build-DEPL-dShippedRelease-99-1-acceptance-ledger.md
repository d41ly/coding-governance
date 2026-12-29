# DEPL-dShippedRelease-99 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-99
**Caused-by:** DEPL-dShippedRelease-99

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test suite and no gate leg but the naming lexicon. AC1 was seen by a
probe that called the function, at the dispatch commit and again after the edits. AC2 was seen by one case of the receipt step's own
fixture, which builds a scratch gov and a scratch target under the temp folder. No tag was cut anywhere.

**Evidences:** DEPL-dShippedRelease-99
- AC1 — `derive_public_remote` — over a scratch repository whose `origin` is `https://example.invalid/g?x=https://tok@example.invalid/g`, it
  returns `None`. The one printed line holds `not recorded`, names the remote and what to do, and holds no `tok`.
- AC2 — `python receipt_schema_5.py --fixture --case remote-survives` — a gov whose remote is an address of that shape runs `apply`, which exits 0. The
  receipt read back holds `source_remote: null`. No file of the target, the receipt among them, and nothing `apply` printed on either stream
  holds any run of four characters of the planted secret.

**What stood before this pass.** DEPL-dShippedRelease-25 landed the re-read, and at the dispatch commit AC1 held already. S2 holds with it: the
function answers null and refuses nothing, so the writer of a receipt decides nothing after a write. This pass changes the words of
the line, and adds the case and the assertion on the whole line in `tools/govkit/selftest.py#check_public_remote`.
A probe of the other two writers, the step's up and `update --write`, over the same address read null and no secret as well.

**Seen red.** The case was run over a copy of the engine that held one planted defect.
- With the re-read cut out, the receipt holds the address with its secret, and both observations fail.
- With the address printed in the line, both fail too: the line is not the one stated, and what `apply` printed holds the secret.
- With the re-read cut out of the function in the process of the suite's own table, the row of AC1 fails and no other row does.

**What is still open.** The malformed shapes of DEPL-dShippedRelease-172 keep their secret, since the predicate itself does not see them.
DEPL-dShippedRelease-98 takes them at both ends.
