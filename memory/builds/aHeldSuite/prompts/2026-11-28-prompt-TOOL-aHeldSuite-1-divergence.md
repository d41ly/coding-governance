# Divergence — aHeldSuite: TOOL-aHeldSuite-1, the builder's three spec points

**Serves:** research TOOL-aHeldSuite-1
**Caused-by:** TOOL-aHeldSuite-1

## The prompt

> Go

## The brief

### Goal
Revise the spec to rev-3 on the builder's divergence, quoted verbatim below, taking these resolutions from the main
loop: (1) the waiver row's fifth field is `seeded`, as all nine rows of `memory/project/trace-waiver.txt` write it, so
`render_waiver_row` drops its `note` parameter and §4's reader sentence names the `DISPOSITION_RE` check at
`legacy_ledger.py` line 140; S4, §4's code block and AC4's red-when follow. (2) §4 "Files touched" lists what the
record commits' pre-commit render regenerates — `memory/LIVE.md`, each causing build's `README.md`, and the causing
unit's spec's generated `gen:spec-records` block — and §3's Non-goal on the causing specs exempts that generated block.
(3) Each record's `--rerun` is the builder's own code probe of that item and its result, because check 31 under
`--staged` refuses a fix commit whose record is not the next commit, so the records cannot wait for the close; the
AC1 to AC4 arm probes stay the close's. Also state that a record commit's pre-commit hook can run past 120 s (PINNED, 2026-11-28), so it
is run with a longer bound rather than killed.

The builder's why, verbatim:

DIVERGENCE: three spec points, the first of them blocking.

(1) §4 "Item 4" (with S4 and AC4). The spec's `render_waiver_row(spec_rel, unit, note)` writes `{note}` as the fifth field, for example "no subject can name it" or "declared twice". The reader still refuses that row. `legacy_ledger.py#_parse_rows` (blob af0f4873, the one §4 cites) checks the fifth field against `DISPOSITION_RE = seeded|(?:carried|deferred|keep|widened):\S+` at line 140, right below the `SHA_RE` line 139 that §4 cites. It refuses any other value as kind `disposition`. §4's sentence "refuses a count below 1 or not a digit, and a sha outside [0-9a-f]{8,40}" leaves that check out.

I probed this through `read_rows(path, 2)`:
- the spec's row with note "no subject can name it": 0 keyed, refused ['disposition']
- the spec's row with note "declared twice": 0 keyed, refused ['disposition']
- the same row with fifth field `seeded`: 1 keyed, 0 refused

`memory/project/trace-waiver.txt` writes `seeded` in all 9 of its rows. So, as specced, item 4 still reds the four waiver arms and AC4 cannot pass. §4 needs to say what the fifth field is: `seeded`, as trace-waiver.txt writes it, with the `note` parameter dropped, or a `keep:<token>` form. §4's code block, S4 and AC4's red-when need the same change.

(2) §3 Non-goals ("The specs of the three causing units, which stay as they are") and §4 "Files touched" both miss what the pre-commit hook does. Committing a red-fix record regenerates and stages `memory/LIVE.md`, the causing build's `README.md`, and the causing unit's CLOSED spec, in its `gen:spec-records` block. I saw this on the item-1 record commit, which touched `memory/builds/dTotalRecall/spec/2026-10-26-spec-TOOL-dTotalRecall-13.md`. Files touched has to list these paths, and the Non-goal has to exempt the generated block.

(3) §4 "The commits and their records" says each record's `--rerun` is the AC1 to AC4 probe line. Those probes call selftest arms by name, which is a slice of a suite and refused in a builder pass. So the spec has to either let the builder's own code probe serve as the rerun, or move the record writing to the close.

### Items
1. `tools/codebase-map/map_lib.py@50f0bb52:53` takes its kit dir through `os.path.abspath`, never `resolve()`. Caused by 3b9d71f75.
2. The codebase-map e2e fixture copies the memory-tree kit and the gate-template stub kit carries a `coverage_join.py`
   stub. Caused by 9cb93347d.
3. The codebase-map baseline arm asserts `compared at upstream/main tip`. Caused by 3a7a51471.
4. The drift-audit trace-waiver fixture rows use the ledger's five-field grammar and the asksignals stub dir is made
   `exist_ok`. Caused by 3a7a51471.

### Acceptance
Both suites exit 0 run directly at the branch head, where each named arm FAILed at origin/main 9dcc07a99. Each arm
FAILs at its causing commit and passes at that commit's parent. `build_records.py join red-fix` joins every
`Red-fix:` commit to its record.

### Gates
`codebase-map kit selftest` and `drift-audit selftest`, run directly; the full bar `bash tools/run-gates/run-gates.sh`,
when no lander runs.

### Non-goals
No change to `coverage_join.py`, `legacy_ledger.py`, `compare_base.py` or `drift_report.py`. Nothing under
`tools/loop/position.py`, `tools/memory-tree/routed_commits.py` or `tools/policy/`. No `GATE_SELFTESTS=1` bar, no other
held suite, no landing without the owner's explicit ask.
