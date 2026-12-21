# TOOL-dGradedGrowth-4 — acceptance ledger

**Serves:** log TOOL-dGradedGrowth-4
**Made-by:** lease-dGradedGrowth
**Caused-by:** TOOL-dGradedGrowth-4

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is
the builder's probe of this unit's own code on 2026-12-20, from base `2b233f3428`. Red means the base's
`sh_hygiene.py`, or an in-memory copy of the new one with the named rule taken out. Owed at the close: the
`shell-hygiene selftest` leg, which runs the twelve new cases in place, and the seen-red lines of the four
`New arm:` lines of the spec's section 7.

**Evidences:** TOOL-dGradedGrowth-4
- AC1 — `scan_spawn_file` — each of the six texts gave one `False`; on the base code each gave one `True`.
- AC2 — `scan_spawn_file` — each of the four texts gave one `True`. Each gave `False` with its own rule out: the double-quote state, the `${…}` rule, the carry across lines, the heredoc's body. The selftest's texts close again under the broken reading, since a text left open falls back to counting and hides the break.
- AC3 — `derive_literal_map` — the text `x='$(pure a)` gave `True` as its flag and `False` as the map's second value; with the fallback out, the flag was `False`.
- AC4 — `build_spawn_measured` — equal to `memory/project/spawn-idiom-sites.txt` key by key, and the `pure-fn-subst` row of `tools/unattended/check-unattended.test.sh` reads 1 (DERIVED: the scan). `scan_spawn_tree` now returns a fourth member, the files whose quoting does not close; it was empty over this tree.
- AC5 — `git diff` — 53 sites left the count and none joined it (DERIVED: the two scans compared). Each line was read, with the opening line of each many-line text, and each stands inside single quotes. No registry count rose; three rows left the list.
- AC6 — `git diff --stat 4ee3c011` — printed nothing for dFreeFlow's widen record 8, and `git grep -ln` over this build's `build/` names `2026-12-20-build-TOOL-dGradedGrowth-4-widen-reason-correction.md`.
- AC7 — `git grep -n 'single quotes'` — the `--spawn-idioms` section of `tools/gate-lint/README.md` states the near miss, the site in double quotes, the file counted whole and the lower counts an update asks for; the docstring of `run_spawn_scan` names `eval` and `bash -c`.

Beyond the criteria, 45 small sources were run by bash 5.3.9 and read by the map, and the number of
`$(f)` that ran equalled the number the map leaves live in all 45 (PINNED, 2026-12-20). They cover the two rules the
deviation records of this unit add, which no selftest case covers. The run's note was seen on a scratch
repository holding an unclosed product file and an unclosed suite: two lines from the new code, none from
the base's, exit 0 from both. All 34 older rows of `spawn_cases` held (PINNED, 2026-12-20).
