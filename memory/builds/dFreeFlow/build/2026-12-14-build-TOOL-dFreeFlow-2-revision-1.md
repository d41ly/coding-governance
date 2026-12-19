# the rev-2 of TOOL-dFreeFlow-2, from its builder's hand-back

**Serves:** research TOOL-dFreeFlow-2
**Made-by:** lease-dFreeFlow
**Caused-by:** TOOL-dFreeFlow-2

## The prompt

The builder of TOOL-dFreeFlow-2 returned `DIVERGENCE:` from workflow run `wf_9f9554f6-def`, committing nothing.
It found four defects in the spec at rev-1. Revise the spec to rev-2 with the decision given for each, and return.

## The brief

### Goal

TOOL-dFreeFlow-2's spec at rev-2 carries the four decisions below, so a builder can build it with no hand-back.

### Items

1. **A wrong record path.** §4 "Where the code was read" cites
   `memory/builds/dBoundRoles/build/2026-11-22-build-TOOL-dBoundRoles-18-deviation-183.md`. The tracked record is
   `memory/builds/dBoundRoles/build/2026-11-23-build-TOOL-dBoundRoles-18-deviation-183.md`. Cite that path.
2. **Two callers the refusal makes wrong.** Once a typed unit-harness call without `divergence` is refused, two
   carriers still tell the main loop to make the call without it: `tools/unattended/VERBS.template.md`, the
   paragraph opening "A unit harness call whose `roles` names a `builder` also carries `facts`", rendered to
   `memory/guides/UNATTENDED-VERBS.md`; and `tools/unattended/SKILL.template.md`, the line "then
   unattended-unit.js with `facts` from `handoff.py facts`", rendered to `.claude/skills/unattended/SKILL.md`.
   Decision: S4 and S9 name both templates and both renders. Each says a typed call also carries `divergence`
   from `policy.py get build.divergence`. All four paths join Files touched, each render with the command that
   re-renders it, read from the unattended kit's own render path.
3. **The passBase sentence.** Under `proceed-recorded` the passBase branch of `DRIVER_STEPS` in
   `tools/workflows/unattended-unit.js` still says to write no path outside the declared set. Decision: under
   `proceed-recorded` that sentence excepts the unit's own deviation records, named by the same shape the return's
   pattern uses; under `hand-back` it reads as at base. State whether `pass-tree.sh --merge` needs anything for
   the records, after reading it.
4. **Two criteria that do not match the code.** AC13 names a rendered `return:` line that does not exist: the
   render carries the `## Return` sentence "Return one object holding these fields, in this order: ...". Decision:
   AC13 greps that sentence for `deviations (a list`. AC3 asks the spawn options to be byte-identical under
   `hand-back`. Decision: `UNIT_SCHEMA` gains the `deviations` property only under `proceed-recorded`, so under
   `hand-back` the schema, the prompt and the spawn options are the base's. Say so in §4, and keep AC3.

Keep every other section as it stands. Add one revision-log row naming this record by its file stem. Status stays
INPROGRESS: edit only the rev cell of its header.

### Acceptance

The four decisions are in the spec. `python tools/playbook/writing_practice.py check pinned-facts` names no line
of it, and your role's three spec checks pass over it.

### Gates

Your role's three spec checks and the pinned-facts arm; no merge bar, no self-test suite.

### Non-goals

Any other spec, any change to the design beyond the four decisions, any record outside `spec/`.
