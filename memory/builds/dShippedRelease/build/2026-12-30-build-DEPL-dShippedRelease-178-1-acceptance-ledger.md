# DEPL-dShippedRelease-178 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-178
**Caused-by:** DEPL-dShippedRelease-178

The builder pass of 2026-12-30, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Every
criterion was seen by one plant run alone, by a read of the file it names, or by the leg factory's own check.

**Evidences:** DEPL-dShippedRelease-178
- AC1 — `python tools/govkit/offer.py --fixture --plant reader-beside` — exit 0. The offer is an `update`, the module beside
  the adopter's registry leaves no canary, and the order holds one `unread` line with the kind and the reader, beside the
  overlay row of the other kind. With the line that sets the pin out of the program the canary is there.
- AC2 — `python tools/govkit/offer.py --fixture --plant reader-path` — exit 0 with the same four observations over a reader that
  carries a path. With the admission taken out and the folder still pinned it is red: the whole report is unread and no
  line names the kind.
- AC3 — `python tools/govkit/offer.py --fixture --plant reader-shadow` — exit 0. The report holds the row that the module of
  gov's scratch copy makes, and the canary of the adopter's is not there. With `load_own` handing its caller's folder on it is
  red, and the canary is there.
- AC4 — `python tools/govkit/offer.py --fixture --plant reader-own` — exit 0. The line of the one role is in the report, and no
  `unread` line. With nothing admitted it is red, and the line it misses is the role's.
- AC5 — `python tools/govkit/offer.py --fixture --plant census` — exit 0 with no finding, and the line of
  `tag_index.load_extractors` begins with `pinned`.
- AC6 — `census-report-unpinned`, `census-report-import` and `census-report-site` — each exits 1 with one finding. They name the
  loader that is not replaced, the module `fx_planted`, and the function `program.load_planted`.
- AC7 — `python tools/run-gates/leg_factory.py --check` — exit 0, and the row `offer selftest` holds `{prefix}/playbook/`,
  `{prefix}/memory-tree/` and `{prefix}/roles/`.
- AC8 — `grep -n unread help/offers.md` — the paragraph after the one on the heading of the adopter's own rows says that gov does
  not run a reader of the adopter's own, and that the adopter's own render composes the kind.

The case `readers`, all four halves over one world, took 25 seconds (PINNED on 2026-12-30, node d, one run of
`tools/govkit/offer.py#check_reader_case`), and the leg's ceiling is not moved. The arms this pass adds to
`tools/govkit/selftest.py` were run as their own block outside the suite.

The red that the brief hands this pass is repaired: `tools/govkit/selftest.py` reads a target's status through `run_gov_git`, and
the scan of the leg `encoding posture` counts what its registry declares.

Owed to the close: the suite `offer selftest`, the suite `govkit selftest`, and `check_roles.py`.
