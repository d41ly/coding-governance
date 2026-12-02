# TOOL-aWarnedSuite-3 — acceptance ledger

**Serves:** journal TOOL-aWarnedSuite-3
**Caused-by:** TOOL-aWarnedSuite-3

No merge bar, no self-test suite and no runner ran in this pass, and no slow suite ran in any form.
Every criterion was observed by `grep`, `git grep`, `git diff`, `wc -c` and `awk` over the working
tree and the index of the unit commit, against its parent `9c0cd336` and the spec's BASE `8eda4a5a`,
and by the AC3 probe run as the spec writes it. The renders came from the four renderers the spec's
render table names, with the build harness's render edited by hand as that table directs. The unit
adds and moves no gate arm, so no arm is owed.

**Evidences:** TOOL-aWarnedSuite-3
- AC1 — `git grep -c "owner's typed opt-in"` — each of the 27 paths of carrier rows 1 to 20, every
  source and every render, printed a count of 1 or more. The three workflow files first printed 0,
  because the marker sat in a single-quoted string as `owner\'s`; the strings were made
  double-quoted, after which each printed 1 or 2.
- AC2 — `git grep -n -F` — over the tracked tree less `memory/builds/`, `memory/archive/`,
  `memory/ledger/`, `memory/map/` and `memory/DECISIONS.md`, each of the 25 lines <!-- PINNED --> of the block printed
  nothing. Before the edits the same loop found every line at least once.
- AC3 — `prefix-kept` — the probe, run as the spec writes it over `tools/unattended/unattended.sh`,
  printed `GATE_FULL=1 GATE_SELFTESTS=1` alone from the `sed` capture, then `prefix-kept` and
  `warned`.
- AC4 — `grep -c "owner's typed opt-in"` — the source and the render of each of the seven pairs
  printed equal counts, and `diff` of the build-harness template against
  `tools/workflows/unattended-build.js` lists 13 changed lines, none of them 981 or 1092.
- AC5 — `wc -c` — CR-stripped, `memory/guides/UNATTENDED-PROTOCOL.md` measured 68130 against its
  row of 68130 in `tools/template-size-limits.txt`, and `memory/guides/BUILD-METHOD.md` measured
  30898 against its raised row of 31744; the `**Budget:` line's byte figure, read with the size <!-- PINNED -->
  checker's own `sed` expression, is 31744.
- AC6 — `+last-audit:` — `git diff 8eda4a5a -- memory/guides/SESSION-KICKOFF.md` shows
  `+last-audit:` and `+last-body-change:` lines naming `9c0cd336`, the unit commit's parent.
- AC7 — `supersedes` — `git diff 8eda4a5a -- memory/DECISIONS.md` shows one added line and no
  removed line; it opens `- **TOOL-aWarnedSuite-3**` and names `TOOL-dDerivedDocket-70` after the
  word `supersedes`.
- AC8 — `fenced` — the probe's `grep -c -F` printed 1 for `coding-governance-agents.template.md` and 1
  for `AGENTS.md`, `awk` printed `fenced` once, the guarded rule's count in `AGENTS.md` was 1, and
  the changed `.governance/` paths were `.governance/instructions.lock` alone. The renderer re-run
  after the render left both files byte-identical.
- AC9 — `AGENTS.md` — the CR-stripped counts of `coding-governance-agents.template.md` and `AGENTS.md`
  each differ from the parent's by 145, and the `AGENTS.md` row of `tools/template-size-limits.txt` <!-- PINNED -->
  is 23375, the unit's measured count, under the comment `RAISED 23161 -> 23375`. <!-- PINNED -->
