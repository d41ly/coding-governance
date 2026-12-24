# TOOL-dTimedGlance-3 — acceptance ledger

**Serves:** log TOOL-dTimedGlance-3
**Caused-by:** TOOL-dTimedGlance-3

This pass ran no merge bar, no suite and no slice of one. The one gate it ran is the naming lexicon. It started from
base `7c0183cf8a`. Every run below is on node d. "The table probe" is the driver in §4 of TOOL-dTimedGlance-1's spec
over the block as it stands in the evidence suite, cut out to a scratch file. A staged break is a scratch copy of the
runner or of the block, never an edit of the tree. Each break was run once.

**Evidences:** TOOL-dTimedGlance-3
- AC1 — `tg_all` — two runs over the changed runner printed 23 `ok` and no `FAIL`, in 14 s and 13 s (PINNED, 2026-12-24).
- AC2 — `sleep:wall` — with an `rm` that sleeps 1 s (PINNED, the stub's own value) it printed `ok` with `said=unknown3`.
  With the old wait put back it was the one `FAIL`, reading `said=unknown2`.
- AC3 — `worker` — with the unread-table `RESIDUE` out, `sleep:worker` and `failrows:worker` alone printed `FAIL`. With
  the `scan_descendants` one out, `steady:worker` alone did. All three printed `ok` over the changed runner. With
  `1.tpid` also written, both breaks read 23 `ok`.
- AC4 — `failrows:dead` — it printed `ok` with `said=gone`. Over the runner at blob `865e2c66e8` it was the one `FAIL`,
  reading `said=unknown1`.
- AC5 — `remove_descendants` — the five arguments each printed the form AC5 names, with both phrases. The live pid was
  gone afterwards. Over the runner at blob `865e2c66e8` all five printed `FAIL`.
- AC6 — `unset PS_BREACHED` — deleted, and then moved below the start-up lookup, `steady:walk`, `steady:group`,
  `steady:residue` and `steady:start` alone printed `FAIL` each time. A slice with the bare pattern left the moved line
  green, and a case list that does not export the variable left the deleted one green.
- AC7 — `FLOOR_ASSERTIONS` — the grep printed `FLOOR_ASSERTIONS=441`, and the two counts of the old texts printed 0.

What stays uncertain: the red `steady:walk` that the spec saw in one of 12 runs (PINNED, 2026-12-24) did not show in the
runs above, and its cause is still not established. The ask TOOL-dTimedGlance-2 holds it.

Owed to the close: the whole run of `run-gates evidence`, `run-gates canary`, `measure-legs selftest` and the other legs
of the spec's §7. The slow suites wait for the owner's typed opt-in.

Seen red at the main loop, the changed block cut out and run alone, the suite itself not run:

- seen-red — `run-gates evidence` — red `4bb6f9dccf` — green `4bb6f9dccf` — the unread-table `RESIDUE` of `check_residue_gone` taken out: `sleep:worker` and `failrows:worker`
- seen-red — `run-gates evidence` — red `4bb6f9dccf` — green `4bb6f9dccf` — its `scan_descendants` `RESIDUE` taken out: `steady:worker`
- seen-red — `run-gates evidence` — red `4bb6f9dccf` — green `4bb6f9dccf` — the runner at `7c0183cf8a`, whose line claims the kill: `failrows:dead`
- seen-red — `run-gates evidence` — red `4bb6f9dccf` — green `4bb6f9dccf` — an `rm` slowed by 1 s (PINNED, 2026-12-24) under the block at `7c0183cf8a`: `sleep:wall`, reading `said=unknown2`
- seen-red — `run-gates evidence` — red `4bb6f9dccf` — green `4bb6f9dccf` — `unset PS_BREACHED` deleted, then moved below the start-up lookup: `steady:walk`, `steady:group`, `steady:residue` and `steady:start`, each time
