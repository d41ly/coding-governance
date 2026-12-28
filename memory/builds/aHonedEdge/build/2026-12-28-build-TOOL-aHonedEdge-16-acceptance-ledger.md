# TOOL-aHonedEdge-16 — acceptance ledger

**Serves:** log TOOL-aHonedEdge-16
**Caused-by:** TOOL-aHonedEdge-16

One builder pass, committed as `3f8adaa539` and merged at `cde8b7f993` on 2026-12-28, node a. "Builder" marks what the
pass observed by direct calls; "main loop" marks what was observed over the pass's tree before the merge, or over the
merged tree where it says so. No held suite was run: they wait for the owner's typed opt-in.

**Evidences:** TOOL-aHonedEdge-16
- AC1 — `run_step("open")` under the stand-in — builder and main loop, inside `check_openings`: no command is asked for, and the record and the task are those of the plain order.
- AC2 — `git grep -n "Each figure below" -- tools/improve` — builder, and main loop over the merged tree: nothing printed. Builder: the task opens with `Work in the clone at`.
- AC3 — `measure.py` with no `--order` — builder over the range `limits`; main loop over the merged tree and the range of this build: the bytes of `--order plain`, and ` · plain · ` on the first line.
- AC4 — `measure.py --order aimed` against the kit of `60e72ad3bb` — builder: equal, as text and under `--json`. `check_ranges`, `check_range_command`, `check_places`, `check_openings` and `check_refusals` — main loop too, with `check_applies` and `check_landings`: 233 assertions, none failing, PINNED on 2026-12-28. `check_range_breaks` and `check_rules`: builder alone.
- AC5 — `open tOne --budget 0` — builder, and main loop over the merged tree: exit 2 with `unrecognized arguments`, one line of `improve.py` holds the word, and the usage row holds no `--budget=`. The stamp: builder.
- AC6 — `tools/improve/README.md`, `help/improve.md` and the two heads — builder and main loop, by reading: `plain` is the default, no page says that the step measures, and each names the trial in one sentence. `WIRE-INTO-PROJECT.md` says the same of its entry; no criterion asks for it.
- seen-red — `improve selftest` — red `3f8adaa539` — green `3f8adaa539` — by the main loop, `check_openings` with the value `aimed` put back in `run_open`: 5 of its 30 assertions fail; as built none does
- seen-red — `improve selftest` — red `3f8adaa539` — green `3f8adaa539` — by the builder, each of the two defaults put back to `aimed`: its arm in `check_rules` or `check_range_command` fails; as built none does
