# TOOL-dIndexedDesign-7 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-7
**Caused-by:** TOOL-dIndexedDesign-7

Every observation is the builder's, on 2026-12-26, node d, over this tree at base `34079f0c86` with the pass's edits in
place. The checker's `main` was called in process from a scratch repository holding the suite arm's own specs. The
instrument is `2026-12-26-build-TOOL-dIndexedDesign-7-spec-measure.py`.

**Evidences:** TOOL-dIndexedDesign-7
- AC1 — `--fixture findings` — all three findings read `section.acceptance`, the Tier-1 one through its pinned blob; with
  the subject headings unread, that one read `section.readiness` and the case exited 1.
- AC2 — `--fixture divergence` — one revision counted against `section.design` and against `section.acceptance`, and one
  before the build; with the build commit's test held at false, or a `Pass: none` trailer unread, the case exited 1.
- AC3 — `--fixture recommend` — the three planted tags read `structure`, `trim` and `keep`; with the rule's comparison
  loosened to admit equality, the third read `structure` and the case exited 1.
- AC4 — `measure` — run at the base: `2026-12-26-build-TOOL-dIndexedDesign-7-spec-measure.md` names the commit, the four
  tables, a line per section tag and `PENDING`. The main loop filed the asks for the `structure` lines,
  TOOL-dIndexedDesign-56, TOOL-dIndexedDesign-57 and TOOL-dIndexedDesign-58, in the build's `BACKLOG.md`.
  Note, TOOL-dIndexedDesign-38 S39: the population is the one `measure` derives and its record states, in place of the count the spec's design typed. The
  record was read again at the same commit under TOOL-dIndexedDesign-38 S31, and no recommendation changed.
- AC5 — `python tools/check-spec-tokens.py` — exit 1 with a `spec-tokens: fields` line naming the row that takes `read_x`,
  and with a bullet of the other verb; exit 0 with the **consumes-from** bullet carrying it.
- AC6 — `### Invariants` — exit 1 with three findings and no fourth: the undefined `AC9`, the term defined twice and the
  term used nowhere else.
- AC7 — `SPEC_TAGS_CUTOFF` — at the spec's date, exit 1 naming the absent `### Interfaces`; a day later or blank, exit 0,
  the summary line counting the spec not graded and a second line saying nothing was; `2026-9-2` was refused.
- AC8 — `python gen_build_index.py --new-spec TOOL-tFix-1 --tier 2 --fields` — run in a scratch clone: the three sub-heads,
  each with a fill slot, and none without the flag. Filled, the skeleton passed the fields join on both tiers.
- AC9 — `--fixture trial` — seven of the field form read `PENDING`, equal findings `LOSE`, fewer of both at a tenth more
  bytes `WIN`; with equality admitted, or the floor lowered by one, the case exited 1.
- AC10 — `grep -n "### Interfaces" memory/TEMPLATE-SPEC.md` — the rules table's line and the skeleton's sub-head, on the
  same lines in the kit template; the kit's own renderer moved nothing.

Over every tracked spec the join graded none, since none carries a field sub-head and the key is blank, so no landed spec
reds. The arms' own runs in `tools/check-spec-tokens.test.sh` and in the generator's selftest are owed to the close, with
the legs of the spec's Gates section.
