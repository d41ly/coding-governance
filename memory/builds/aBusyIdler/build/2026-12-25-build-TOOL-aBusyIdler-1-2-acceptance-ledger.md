**Serves:** log TOOL-aBusyIdler-1
**Caused-by:** TOOL-aBusyIdler-1

# Acceptance ledger — TOOL-aBusyIdler-1, the fix pass after round 1 of the closing review

Node `a`, 2026-12-25. Observed by the builder over `064ebbde09` and this pass's changes, before its commit. It
answers the three criteria whose text this pass moved. The other six stand on the first ledger, because no code
changed.

**Evidences:** TOOL-aBusyIdler-1

- AC1 — `cmp` — it found `memory/guides/UNATTENDED-VERBS.md` equal to `tools/unattended/VERBS.template.md`. The `grep` found
  three lines, 1520, 1535 and 1563, all in the section "While it runs", which opens at line 1474.
- AC2 — `wc -c` — the guide `memory/guides/BUILD-METHOD.md` holds 31612 bytes (PINNED 2026-12-25), under the cap of 31744,
  and the `grep` prints 1 for it and 1 for its template.
- AC3 — `grep -n -A 20 "A unit with nothing left to build" help/parallel-passes.md` — the section names the acceptance
  ledger, the missing `Pass:` trailer and the record surface, all inside the lines printed.

## The acceptance of the fix brief

- The search for "Four cases stand" over `help`, `memory/guides` and `tools` finds nothing. The verbs template with
  its render, `help/deviation-close.md` and `help/parallel-passes.md` each say five cases and hold this one.
- `adopt-memory-tree.sh --render`, `adopt-unattended.sh` and `render_agents.py --write` wrote both guides and seven
  agent types.
- `read_unfolded_records` was called over a scratch build outside this repository, whose closed spec reads rev-1. It
  named the one `spec-to-code` record that departs from rev-1. With the header at rev-2 and a revision-log line
  naming the record, it named nothing.
- On the same scratch build `build_records.py fold` exited 1 over the `spec-to-code` record and said that the spec
  writer folds it. Over a `spec-revised` record of editorial risk it exited 0 and moved the spec to rev-2.
  `read_unfolded_records` did not name that record before its fold either, so no reader asks for that one.
- Not observed here, because a builder runs no gate: the legs `build-method size`, `docs`, `unattended skill wiring`,
  `kit/dogfood doc parity` and `writing practice (records and units)`.
