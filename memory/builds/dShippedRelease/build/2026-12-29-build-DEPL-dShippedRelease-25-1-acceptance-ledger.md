# DEPL-dShippedRelease-25 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-25
**Caused-by:** DEPL-dShippedRelease-25

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test suite and no gate leg but the naming lexicon. Each
criterion was seen by one case of the step's own fixture, or by one arm of the deployer suite called alone as a function. The
cases build a scratch gov and a scratch target each, and nothing walked this repository's own receipt.

**Evidences:** DEPL-dShippedRelease-25
- AC1 — `python receipt_schema_5.py --fixture --case update-fields` — a scratch gov's `govkit.py apply` writes `schema` 5 with
  all seven fields, no `gov_source`, and `steps` as the last key.
- AC2 — `check_receipt_schema` of `tools/govkit/selftest.py`, called alone — a schema-4 receipt that `update` walks no step over
  stays at 4 and holds none of the seven, and the constant's comment names `govkit/receipt-schema-5`. With the re-stamp made to
  raise a schema, the same checks fail.
- AC3 — `--case update-fields` — from A to B through a planted `[[retired]]` row and an open `[[shim]]` row, `prior_commit` reads
  A, `superseded` names the row and `deprecations` the shim, and not a second shim whose file the install does not list. The
  next `update` keeps the carry.
- AC4 — `--case install-from` — at the tag the receipt holds `release`; past it `apply`, `adopt --write` and `update --write` each
  exit 2 naming the tag and write nothing; with no tag it writes `any-commit` and prints `no release cut yet`; and
  `install.from = "any-commit"` writes `release: null`. An unborn target reads the catalogue's default and says so.
- AC5 — `derive_public_remote` — over the planted `https` address the value holds neither the user nor the password. A path, an `http`
  address and no remote each return `None` and print the line, which holds no value.
- AC6 — `check_policy.run_fresh_target`, called alone — the `adopter-fresh-target` case holds with `gov_commit` equal to the
  snapshot's HEAD, and its planted parent commit is named. `grep -n gov_source tools/lib/render-doc.sh` still prints the
  `{{SPEC_TOKEN_CHECKER}}` line.
- AC7 — `tools/run-gates/check-receipt.py`, its `main` called over a scratch tree with its built-in arms left out, since a role agent may
  not launch that leg — a release-tag receipt with no `release` prints `FAIL` and exits 1, with the tag back it exits 0, a schema-3
  receipt says that nothing was graded, and a path in `source_remote` exits 1.
- AC8 — `read_receipt_release` — the three values of a schema-5 receipt, and `(None, None, 'any-commit')` at schema 3.
- AC9 — `--case step-bytes` — over a schema-4 receipt `up` then `witness` exit 0 at schema 5 with `gov_source` gone, and a second `up`
  changes no byte.
- AC10 — `--case step-bytes` — the `down` gives the schema-4 bytes back, and exits 1 naming a later step's `applied` row, with this
  step's own row beside it and without one.
- AC11 — `--case source-receipt` — `install_from` reads `source` and `source_remote` `.`, though a tag and a remote are there, and
  `check_release_field` passes it.
- AC12 — `--case step-modes` — under `offer` the plain row reads `offer`, under `attended` it reads `attended`, and the `needs-target` row reads
  `attended` under both.
- AC13 — `--case role-pair` — a receipt `build_role_pair` forces to schema 4 holds no `release` key, and S11's `git grep` at this pass
  prints no reader of an install receipt that the spec's table leaves out, but the ones this unit adds.
- AC14 — `python policy.py get install.from` and `get install.steps` print `release-tag` and `offer`, the grep over
  `unsummarised-keys.txt` prints 0, and `scan_reader_keys` finds both literal calls.
- AC15 — `--case gov-first` — the source-mode `update --write` applies the step, prints no `gov first:` line, and leaves `source`, `.` and no
  `gov_source`; a second run leaves the bytes. The same walk ran over a clone of this repository, by `check_source_mode`.
- AC16 — `--case walk-fields` — the walked receipt holds the seven after the walk's own record, the rollback leaves schema 4 with
  `gov_source` back in its place, and a second walk applies the step again.

**The ask that comes first.** `python tools/govkit/upgrade_steps.py list` exits 0 and names `govkit/receipt-schema-4`,
`lib/python-floor-3.15` and `govkit/receipt-schema-5`. `check_unreceived_entries` holds, and each of its refusals fails with the
line that makes it taken out. `--case walk-fields` is the `update --write` over a registry that marks the entry.

**A receipt in the wild.** A scratch gov installed a target by the engine of the commit this pass was sent from, then took this
engine. This step's up and down gave the old receipt's bytes back. `update --write`, a rollback and a second `update --write` left
the same fields the first walk wrote, and the rolled-back receipt equals the old one but for its step rows, its attestations and
what an update re-reads of each file. `--case killed-walk` is the kill between the up and the walk's record.

**Seen red.** Each case was run once with a line it holds taken out, in a scratch clone, and so were the arms over the address, over
`govkit.py check`, over the reader and over the entries no target receives: the walk that re-reads
`schema` and `steps` alone, the down that leaves `release`, the up that writes the remote over a source receipt, and the
untagged install that lands are among them. Each named its own observation.
