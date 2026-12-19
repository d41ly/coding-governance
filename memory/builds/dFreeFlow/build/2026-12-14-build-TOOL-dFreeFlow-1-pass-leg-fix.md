# the pass-leg fix of two specs' unpinned facts

**Serves:** research TOOL-dFreeFlow-1
**Made-by:** lease-dFreeFlow
**Caused-by:** TOOL-dFreeFlow-1

## The prompt

The pass legs after unit 1 read the writing-practice arm `pinned-facts` red on two specs of this build.
Pin every listed fact on its own line, change nothing else in the specs, and return.

## The brief

### Goal

`python tools/playbook/writing_practice.py check pinned-facts` names no line of this build's specs for units 3 and 4.

### Items

- `memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-3.md`, facts `286 records`, `300 bytes`
- `memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-4.md`, facts `150 lines`, `715 lines`

The arm cuts inline code first, then reads a number followed by a unit word as a fact. A fact line is pinned
when the same line carries one of: the word `PINNED` or `DERIVED`, a hex sha of eight to forty characters, or a
`path.ext:line` citation. Use `DERIVED` for a figure the census or the tree measures, and `PINNED` for a figure
the spec fixes as a target or limit. Red-when clauses count as lines too. Touch only those fact lines, plus each
spec's revision-log row and a revision bump where the spec template asks for one. Both specs stay
SPECCED. Unit 1's CLOSED spec is out of scope: its figures are widened in
`2026-12-14-build-TOOL-dFreeFlow-1-widen-1.md`.

### Acceptance

Before you return, `python tools/playbook/writing_practice.py check pinned-facts` and
`python tools/playbook/positional.py check` name no line of the two specs, and the spec-token check your
role runs is clean over them.

### Gates

The two checks above and your role's own spec checks; no merge bar, no self-test suite.

### Non-goals

Any other spec, any design change, any record outside `spec/`.
