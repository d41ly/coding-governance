# TOOL-dGradedGrowth-10 — acceptance ledger

**Serves:** log TOOL-dGradedGrowth-10
**Made-by:** lease-dGradedGrowth
**Caused-by:** TOOL-dGradedGrowth-10

No merge bar, self-test suite or gate leg ran in the pass but the naming lexicon. Every observation below is
the builder's probe of this unit's own code on 2026-12-20, from base `3d4fc859`. Red means the base's
`sh_hygiene.py`, or an in-memory copy of the new one with the named rule taken out. Owed at the close: the
`shell-hygiene selftest` leg, which runs the 44 new rows in place, and the seen-red lines of the four
`New arm:` lines of the spec's section 7.

**Evidences:** TOOL-dGradedGrowth-10
- AC1 — `scan_spawn_file` — each of the seven rows gave one `True`; on the base code each gave one `False`.
- AC2 — `python -B -c` — each of the seven rows gave its own value through `scan_spawn_file`, on the base code as well. Each gave the other value with its rule out of a copy of `sh_hygiene`: the refusal of a `#` behind a `)`, the exemption for a continued line, the adjacent `))`, `PATTERN_PARAM`, and the `((…))` context.
- AC3 — `scan_spawn_file` — each of the eleven rows gave one `True`; on the base code each gave one `False`.
- AC4 — `scan_spawn_file` — the five handlers each gave one `True`, and one `False` on the base code; `echo trap '$(pure a)'` gave one `False`, and one `True` with `COMMAND_LEAD` cut from `TRAP_LEAD`.
- AC5 — `scan_spawn_tree` — its fourth member held `tools/memory-tree/check-memory-hygiene.sh` alone, `build_spawn_measured` equalled the rows of `memory/project/spawn-idiom-sites.txt` key by key, and no BANNED class had a site (DERIVED: the scan, with the leg's pathspecs). Over all 200 tracked shell sources the walk refused the same one file (PINNED, 2026-12-20).
- AC6 — `bash` — version 5.3 ran every row that calls `pure`, and no row whose call ran gave `False`. Three rows gave `True` though nothing ran: the quote that never closes, the quote in backticks, and the `$$` glued to a bracket. A source counted whole counts all.
- AC7 — `git grep -n 'counted whole'` — the `--spawn-idioms` section of `tools/gate-lint/README.md` lists the refused shapes with a respelling, says a `trap` handler is code, and says a row may rise.

Beyond the criteria, the pass holds thirteen rows the spec does not list, each red on the base code; the deviation
records of this unit give the reason. The pass cut some rules of the walk from a copy of the file, and not all. No
row covered these: a `trap` behind anything but the start of its line, its `--`, a `trap` in a `$(…)` or after a
heredoc, a handler in `$'…'`, a comment or an escaped blank before a `#` in a `$(…)`, a `#` after a continued line
whose blank is escaped, `${` before a tab, a newline or a `|`, the `$$` glued to a `{`, and an `esac` with no open
`case`. `TOOL-dGradedGrowth-17` covers them. The 34 older rows of `spawn_cases` held (PINNED, 2026-12-20).

Random short sources were made from shell fragments, and where the walk called a source closed and its call
hidden, bash ran the source. The last three runs of 2500 such sources each (PINNED, 2026-12-20) left two hits.
Both are a `trap` behind an assignment, which the README names as not seen. The generator leaves out array
subscripts and a `trap` an expansion builds, which the README names too.

The run was seen over a scratch repository of three files: it named the file whose comment is glued to a
subshell as not read, and reported that file's `$(date +%s)` and the one in a `trap` handler, with exit 1; the one
in plain single quotes stayed a near miss.
