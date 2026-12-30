# DEPL-dShippedRelease-22 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-22
**Caused-by:** DEPL-dShippedRelease-22

The builder pass of 2026-12-30, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Every case ran
alone, by `python tracker_mirror.py --fixture --case <name>`, over a scratch repository under the host temp dir. No policy file of
this repository was written, and no mirror of its asks.

**Evidences:** DEPL-dShippedRelease-22
- AC1 — `python tracker_mirror.py sync` — case `none`: with `tracker = "none"` landed, and again with the key unset, the whole output
  is `tracker mirror — none, nothing mirrored`, exit 0, and the folder of the spool does not exist. This repository's own tree
  answers the same.
- AC2 — `tracker = "mirror-out"` — case `mirror`: the spool's `sha` is HEAD, and its rows equal those `gen_build_index.py --asks
  --all --json` prints for the same tree, field by field, `status` among them.
- AC3 — `python tracker_mirror.py sync` — the same case: a second run writes the same bytes. One landed disposition then changes that
  ask's row, from `OPEN` to `WONTDO`, and `sha`, and nothing else.
- AC4 — `gen_build_index.py` — case `dead`: a stub that exits 1, two that answer nonsense, one that outlives its bound, and a
  `BACKLOG.md` with every ask row removed each exit 1 as a dead probe that names the index. The spool keeps its bytes through all.
- AC5 — `python adapters.py --check` — its function `check_headers` graded the row and refused none. With `target` planted as
  `http://x` in a scratch copy of the kits, `python tracker_mirror.py probe` exits 2 naming the field, and the check exits 1.
- AC6 — `read_policy_value("integrations.tracker"` — the grep prints the literal call. The grep over `unsummarised-keys.txt` prints
  `0`, and the function behind `policy.py lists --check` reads green.
- AC7 — `check_expansion_value("integrations.tracker", "mirror-out", read_core_points())` — it returns `mirror-out` on the tree. In a
  scratch copy whose core rows lack the word it raises `LoopError` naming the key, the value and the point.
- AC8 — `python cadence.py --check` — its function `cmd_check` counts the `tracker-mirror` row and refuses none.
- AC9 — `git status --porcelain` — it prints nothing after a `sync` under `mirror-out`, in case `mirror`. The grep for the network's
  words prints `0`.
- AC10 — `grep -n 'tracker-mirror.md' help/README.md` — it prints the page's row.
- AC11 — `filled-by` — in a scratch copy with the integrations kit's folder moved away the rule raises naming the key, the value, the
  point and the file, and with the folder back it returns `mirror-out`. The plant `filled-by-kit` of `guard.py` holds the same over
  copies of the kits, with a row that has no `filled-by` answering as before, and `fallback-reported` answering `none`.

**The rows that stand.** Each `[[selects]]` row was graded by the rule as it was and as it is, under both values of
`policy-file.on-missing-expansion`, with the core's points and with none. Every answer and every printed line was the same. The read
that S9 adds is made for the one row that has a `filled-by`. Twenty calls of each rule took the same time.

**Off means off.** `sync` under `none` reads the landed policy, a local ref, and ends. A dry tick over the shipped row in a scratch
clone read `would run`, with no spool and a clean tree. With the integrations kit moved away the same tick read `not installed`.
The tick itself still asks the remote for the row's lease each day, as it does for every cadence row, whatever the key says.

**Two worktrees, one file.** Case `shared`: two worktrees of a clone at two commits run `sync` in turn. The file is the last one's
whole, and its `sha` names that commit. An edit that is not committed is not mirrored. Case `write`: where the rename is refused the
exit is 1, the old file stands and no other is beside it.

**No ask in a line.** Each line of each verb in each case is compared whole, and searched for a word only the asks hold. The stubs
print that word on both streams.

**Seen to miss.** Each of these was cut out of a scratch copy and its case missed: the value `none`, the pinned commit, the terminal
asks, the place outside the tree, the index's exit, the silence about what it printed, the empty read, the shards layout, the `sha`,
the atomic write, the removal of the temporary file, the shape of a spool's `sha`, the grade of `target`, and in `guard.py` the
branch of S9 and its pass for a row with no `filled-by`. One cut held at first, a field left out of a row, so the case now spells the
fields.

**Not driven.** A live tick that takes the lease: the scratch clone's session had no binding, so the door refused the lease and the
row ran nothing. A `SPEC` header that closes an ask was read over this repository alone, where both ways of asking the index gave
the same rows.

Owed at the close: `tracker mirror selftest` with a case seen red, `loop guard fixtures` with the plant `filled-by-kit` seen red,
`integrations adapters`, `docs`, `govkit selftest`, the other legs the spec lists, and `python tools/roles/check_roles.py`.
