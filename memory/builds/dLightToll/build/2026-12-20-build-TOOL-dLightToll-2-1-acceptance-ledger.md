# TOOL-dLightToll-2 — acceptance ledger

**Serves:** log TOOL-dLightToll-2
**Caused-by:** TOOL-dLightToll-2

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is the
builder's probe of this unit's own code on 2026-12-20, node d, from base `43921b223a`. The fixture criteria ran
over the repository `write_leg_fixture` makes; AC1 ran in a shared clone holding this unit's change as a
commit, so its tree was clean. A second probe walked the states `test_leg_rows` leaves and made the roster reads
its new arms make, which is where the counts in their expected text come from. The five new arms and the two
`TOOL-dTotalRecall-23` arms whose text grew have not run: each one's RED-first observation, its GREEN run and the
`build-index selftest` run are owed at the close.

**Evidences:** TOOL-dLightToll-2
- AC1 — `rosters` — over the clone's 18792 memory files its answer equalled the direct one, 337 builds and 4875 ids, with `skip_backlog` true and with it false, `parsed` 0 and `index` 18781 and 18785; the two served reads took 1.67 and 0.61 s against 10.48 and 10.09 s for the direct scan. The 3588 artifacts of `plan` were equal with rows and with `read_leg_payloads` answering None, and each equalled the tracked file it renders. The index, built by `gov_tag.py where doc.build-method`, held 18792 `roster-ids` rows, 7.9 MB of payload.
- AC2 — `read_rows_at` — over the fixture the answer equalled the direct one, `ARCH-tOne-1` and `ARCH-tOne-9`, with 8 records from the index, each committed unchanged one, and the edited one parsed; with the index file aside it stayed equal and `absent` was true. With `ARCH-tOne-30` appended and uncommitted the `tOne` roster held it. The `roster-ids` rows at the current version named the tree's 11 memory blobs exactly. (PINNED, node d, 2026-12-20)
- AC3 — `leg_row` — the row of version `000000000000` citing `ARCH-tOne-77`, the payload `{"ids": {` and the payload `3` each left the answer unmoved, that record counted as parsed; the same payload at the current version was returned. With the version out of the query the stale id was returned; with the guard out the torn payload raised `JSONDecodeError`.
- AC4 — `derive_roster_params` — with `OTHR-tOne-5` cited, a call with `{"OTHR"}` returned it alone and read no row while the rows were keyed on `ARCH`; once the conf declared both, a call with both returned every id and `index` read 0; with the conf deleted, `{"ARCH"}` equalled the direct answer. With the pattern compare defeated, the `{"OTHR"}` call returned the `ARCH` ids.
- AC5 — `build_roster_id_re` — it and `rosters` each raised `Problem` with the base's text on an empty set, and `gen_build_index.extract_roster_ids` is `tree_lib.extract_roster_ids`.
- AC6 — `gen_build_index.py --check` — in the fixture it exited 0 with one `leg rows: roster-ids 8 from the index, 1 parsed` line; with the index aside its stdout and its other stderr lines were the same.
- seen-red — `build-index selftest` — red `7e4a6e2c26` — green `7e4a6e2c26` — the nine leg-row arms, by direct call of `test_leg_rows` in scratch copies: all passed clean; a dirty path served from its HEAD row failed the roster arm of AC2, and the version left out of the query failed AC3 with the stale row served
- seen-red — `build-index selftest` — red `7e4a6e2c26` — green `7e4a6e2c26` — the same arms with the payload guard cut: AC3 failed, the torn row raising `JSONDecodeError` and the number `AttributeError`; with the two patterns not compared, AC4 failed at the root that holds no conf
- seen-red — `build-index selftest` — red `7e4a6e2c26` — green `7e4a6e2c26` — the two refusal arms, by direct call of `test_staged_render`: both passed clean and both failed with the refusal no longer raised as a `Problem`
