# Fix record — aLighterUnit: the repair of M3 comes back out before the push

**Serves:** journal TOOL-aLighterUnit-4
**Caused-by:** TOOL-aLighterUnit-4

## The brief

### Goal

The third diff review, `memory/builds/aLighterUnit/reviews/2026-12-24-review-TOOL-aLighterUnit-4-diff-review-round3.md`, found that the
repair of M3 in `40c92527fb` drops every unit of a build that a spec run left DEFERRED, and that this should stop the push. All five of its
findings are against that repair, and none is against the repair of H1. M3 itself never had to stop the push. So its repair is taken out,
the harness returns to the text the second review read, and TOOL-aLighterUnit-6 carries M3 with the design the review corrected.
The pass is committed under TOOL-aLighterUnit-4.

### Items

1. **Take the repair of M3 out.** These files go back to their content at `4ef43d1bdf`, byte for byte: `tools/workflows/unattended-build.template.js`,
   `tools/workflows/unattended-build.js`, `tools/workflows/README.md` and `help/parallel-passes.md`.
2. **The suite keeps the rows of H1 and loses those of M3.** In `tools/workflows/unattended-build.test.sh` the comment and the eight rows
   named `LU2 M3` go. The three `LU4 H1` rows stay. The floor becomes 1264, and its comment counts those three rows alone. The line row in
   `memory/project/shell-role.txt` goes down to the suite's new length, and widen record 5 names H1 alone with its three assertions.
3. **The records follow.** Deviation 20 describes a change that no longer stands, and no spec has taken it: delete that file. Deviation 21
   stays as it is.

Not changed: `tools/unattended/VERBS.template.md`, `tools/roles/SKILL.template.md`, `tools/workflows/instructions.toml` and their renders, which hold the
repair of H1.

### Constraints

The builder edits no spec. No other file changes, the build's own generated records aside. Not to touch: `tools/workflows/tier2-review.js`,
`tools/roles/handoff.py`, `tools/hooks/`, `tools/unattended/unattended.sh`, any kit version and any other build's folder.

### Acceptance

`git diff 4ef43d1bdf` over the four files of item 1 prints nothing. The three `LU4 H1` rows and the `LU2` group are green, run alone. No whole
suite is started: the owner has not typed the opt-in.

### Assumptions

None is open.
