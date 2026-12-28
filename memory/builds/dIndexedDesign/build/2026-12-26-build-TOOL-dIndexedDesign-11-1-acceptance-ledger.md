# TOOL-dIndexedDesign-11 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-11
**Caused-by:** TOOL-dIndexedDesign-11

Every observation is the builder's, on 2026-12-26, node d, over this tree at base `8ecd268a63` with the pass's edits in
place. Each criterion was observed by the command it names, or over a scratch repository holding this kit's files.

**Evidences:** TOOL-dIndexedDesign-11
- AC1 — `derive_set_identity tools/unattended/fixture-records dScriptedRepeat` — the `set:` line of
  `set-dScriptedRepeat.md`, byte for byte; for the run `nobody` nothing. Over a scratch root holding a spaced name, a name
  outside ASCII, another run's record and a nested one, it kept the run's own records in the C order; with `LC_ALL=C` taken
  off the sort, the order changed.
- AC2 — `grep -c 'derive_set_identity'` over `tools/unattended/unattended.sh` — 2; `grep -c "sed -n 's/^hash: //p'"` — 0.
  In a scratch install the driver's `--record-set` wrote the hashes of a run's two pieces, one under a path holding a
  space, and the `set-checks-recorded` arm of `dod_met`, cut out and run alone over that record, answered met; with the
  hashes swapped it answered with the superseded sentence. A whole `--close` there stopped at the slug lease before the item.
- AC3 — a scratch repository, the fixture's two hashes swapped and committed — `--sets` exit 1, `superseded` and the
  record's path; the plain mode exit 0, `set superseded`; restored, `--sets` exit 0.
- AC4 — the same repository — a `FAIL` row, `--sets` exit 1 with `failed`; a set record for the run ghost, exit 1 with
  `orphan`.
- AC5 — the same repository, the set record deleted — `--sets` exit 0, `no set record` and `sets 0 record(s) read`.
- AC6 — the `python -c` read over `tools/gate-legs.json` — `['playbook set check', 'playbook validity gate']`; the grep over
  `tools/unattended/run-unattended-gates.sh` finds the `run_one` row.
- AC7 — `python tools/memory-tree/record_kinds.py --check` — exit 0 at `a3ad909d20`, its count line holding `playbook-set header`; the
  driver ran it at the merge, since a hook refuses the leg to a role agent. The builder's own readings: the row prints the
  columns the criterion names, `check_row` returned no red for it, and with the leg's name withheld it named the leg;
  `derive_record_kind` over every tracked Markdown path with its text returned the `playbook-set` row for
  `tools/unattended/fixture-records/set-dScriptedRepeat.md` alone.

The `--sets` block of `tools/unattended/check-playbook.test.sh` was run alone outside its suite: it held, and with
`check_set_records` reporting nothing under strict each of its superseded, failed and orphan cases failed.

Owed to the close: the legs of the spec's Gates section, `playbook set check` among them, and the RED-first reading of the
spec's two new arms. The first is staged as above. The second is staged by `derive_set_identity` sorting without
`LC_ALL=C`, which a host holding the `en_US.UTF-8` locale shows.
