# TOOL-dIndexedDesign-40 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-40
**Caused-by:** TOOL-dIndexedDesign-40

Every observation is the builder's, on 2026-12-27, node d, at base `84e8baac61`. S1 to S5 landed ahead of this pass, as the
spec's Rollout says, so this pass writes this record and no conf value, ledger row or widen record. The pass commits read are
`c46472d3ea` of TOOL-dIndexedDesign-6, `38011fe1f0` of TOOL-dIndexedDesign-4, and `e08cb772ce` with its follow-up `a6b9a37be2`
of TOOL-dIndexedDesign-8, in the order they landed.

**Evidences:** TOOL-dIndexedDesign-40
- AC1 — `git show <p>:.memory-tree.conf` — piped to the criterion's `grep`, `c46472d3ea` holds `SPEC_AGREEMENT_CUTOFF` alone,
  `38011fe1f0` adds `SPEC10_PROBE_CUTOFF`, and `e08cb772ce` and `a6b9a37be2` hold all three with `SPEC_FORK_RECORD_CUTOFF`;
  each key present reads `=""`. Those three commits are the only ones of this run whose diff of the conf touches a line of the
  three keys, by `git log -G`.
- AC2 — `python -c` over `build_cutoff_keys_armed` — called in process over the tracked root confs of each commit above and of
  the base, the armed count equals the armed rows of `memory/project/date-cutoffs.txt` at that commit, and each of the three
  keys the conf declares has its `99991231` row there. With any one of them set in a scratch copy of the conf, the count is
  one more, so the reading moves on the planted key.
  The rows came by `ratchet.py widen`: `2026-12-26-build-TOOL-dIndexedDesign-6-widen-11.md`,
  `2026-12-26-build-TOOL-dIndexedDesign-4-widen-14.md` and `2026-12-27-build-TOOL-dIndexedDesign-8-widen-33.md`, each
  committed beside its key.
- AC3 — `git show --stat fdeaf90599` — the pass commit of TOOL-dIndexedDesign-38 lists no `.memory-tree.conf`; `grep -n
  "TOOL-dIndexedDesign-40 S4"` over that unit's acceptance ledger prints the note, the continuation line under its AC12.

At each commit named above and at the base the readings are the same:
- armed keys: 42, by `tools/drift-audit/drift_report.py#build_cutoff_keys_armed`
- armed rows: 42, by `tools/drift-audit/drift_report.py#derive_cutoff_pin`
- armed keys with one of the three planted: 43, by `tools/drift-audit/drift_report.py#build_cutoff_keys_armed`

The spec names no bug class. The one this change could hit is a reading that cannot move, which AC2's planted key rules out.

Owed to the close: the legs of the spec's Gates section, `drift-audit records` and the two ratchet legs first. This unit
declares no new arm, so no RED-first reading is owed.
