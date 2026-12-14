# the rev-3 of TOOL-dFreeFlow-2, from its builder's second hand-back

**Serves:** research TOOL-dFreeFlow-2
**Made-by:** lease-dFreeFlow
**Caused-by:** TOOL-dFreeFlow-2

## The prompt

The builder of TOOL-dFreeFlow-2 returned `DIVERGENCE:` from workflow run `wf_7ef6f08a-6a5`, committing nothing.
It built the whole unit, probed it green, and named three gaps in the spec at rev-2. The main loop closed one of
them with a ledger widen. Revise the spec to rev-3 with the decision given for each of the other two, and return.

## The brief

### Goal

TOOL-dFreeFlow-2's spec at rev-3 carries the two decisions below, so a builder can commit the unit with no
hand-back.

### Items

1. **The reader row's path.** §4 "The key" and S1 have `tools/policy/unscanned-readers.txt` gain a row naming
   `tools/roles/SKILL.template.md`. That row puts a `tools/<kit>/` literal in a tracked file under the tool root.
   The install-prefix leg (`tools/check-install-prefix.sh`, rule 2) bans that, so the bar reds. Decision: the row
   names `.claude/skills/build/SKILL.md`, the template's render, which carries the same step-3 read, is tracked, and
   lies outside both the reader scan and the ban. Say why in one sentence of §4.
2. **The builder role's byte budget.** The static block of `gov-builder` is exactly at its front-matter
   `budget: 8326`. The role text S8 orders grows it, to 8962 bytes as built (DERIVED: the pass's render_agents).
   Decision: S8 and §4 say the role's `budget` front matter rises to the bytes its static block measures after the
   edit, as commit `db7b554c8` raised it when that block grew last.

The third gap is closed outside the spec. `DEVIATION_BUILDS_CUTOFF` is a `*_CUTOFF` key, so it joins the
`date-cutoffs` ceiling population. The main loop has listed it as a widened row of `memory/project/date-cutoffs.txt`,
with the record `2026-12-14-build-TOOL-dFreeFlow-2-widen-3`, as it listed `build.divergence` in
`memory/project/unnamed-keys.txt` under `2026-12-14-build-TOOL-dFreeFlow-2-widen-2`. Neither file is the pass's to
touch, so neither joins Files touched.

Keep every other section as it stands. Add one revision-log row naming this record by its file stem. Status stays
INPROGRESS: edit only the rev cell of its header.

### Acceptance

The two decisions are in the spec. `python tools/playbook/writing_practice.py check pinned-facts` names no line
of it, and your role's three spec checks pass over it.

### Gates

Your role's three spec checks and the pinned-facts arm; no merge bar, no self-test suite.

### Non-goals

Any other spec, any change to the design beyond the two decisions, any record outside `spec/`.

## For the builder of the next pass

The pass of `wf_7ef6f08a-6a5` saved its whole change at
`D:/tmp/claude/s/941193872998/scratchpad/TOOL-dFreeFlow-2-pass3.patch`, 34 files (DERIVED: its diffstat), which
`git apply --check` passed at `6525dcf8`. Its unscanned-readers row still names the rev-2 path, and its
`memory/guides/SESSION-KICKOFF.md` stamp is at `6525dcf8`, so both are redone at the next pass's HEAD. Read it as a
lead, never as the spec.
