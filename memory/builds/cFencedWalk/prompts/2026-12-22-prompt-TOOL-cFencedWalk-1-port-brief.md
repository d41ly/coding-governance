# Brief — cFencedWalk: the port onto today's main

**Serves:** research TOOL-cFencedWalk-1 TOOL-cFencedWalk-2 TOOL-cFencedWalk-3 TOOL-cFencedWalk-4 TOOL-cFencedWalk-7 TOOL-cFencedWalk-8
**Caused-by:** TOOL-cFencedWalk-1

## The prompt

> Port to main

> Install and port

## The brief

### Goal
Bring the build that `branch/friendly-chatterjee-933d78` finished on 2026-10-14 and never landed onto
main at `dcfa92709`, as a fresh change and not a merge: main moved thousands of commits and a trial merge
conflicts in dozens of files, most of them kit version markers and rendered documents.

### Items
1. `TOOL-cFencedWalk-1`, its reader halves in `TOOL-cFencedWalk-8`: the ENVIRONMENT verdict.
2. `TOOL-cFencedWalk-2`, its reader replaced by `TOOL-cFencedWalk-7`: the declared `GATE_CMD` default.
3. `TOOL-cFencedWalk-3`: the scaffold listing drops nested checkouts.
4. `TOOL-cFencedWalk-4`: the root-walk survey in the class record, re-run at today's tree.

### Acceptance
Each unit's acceptance section, observed on today's code. The old commits are the reference for
intent, never a patch to apply: `f59550e78` (-1), `b1c3835c2` and `512c937fa` (-2), `7fdd3e804` and
`33c300515` (-3), `ec38c01b5` (-4), `4e1a90765` (-7), `8b053bf05` (-8), `14d7aa0be` (the arms' helpers).

### Gates
The merge bar, `bash tools/run-gates/run-gates.sh`, once after the last unit. The held suites each
unit's gates section names run only on the owner's typed `slow suites:` line.

### Non-goals
Nothing the original brief excluded. No old kit version is carried over: each kit moves once from
today's version. No push and no merge to main where the lander refuses; that goes to the owner.

### Limitations
Three gaps were re-read on `dcfa92709` before this brief: `run-gates.sh` still reads `green at R` as
OWN, `pre-push` still runs `${GOV_GATE_CMD:-bash $GATE_RUNNER}`, and the scaffold still reads an
unfiltered `find .`. A build that edits `run-gates.sh` reads each of its own reds OWN (KF3).

### Reuse
Each spec's reuse audit names its seam. The seams still exist on `dcfa92709`; their line numbers moved.

## Drawn from the session

> Item 2: a red leg that is green at R AND green at L's own commit in a clean scratch checkout gets a new verdict, ENVIRONMENT … Under INHERITED_RED=land, should ENVIRONMENT land? — "Lands (Recommended)"
— owner, the 2026-10-13 kickoff, quoted from the first brief

> Declare spec-audit: for this build (two Tier-2 units)? — "No"
— owner, the 2026-10-13 kickoff, quoted from the first brief

## Owner confirmation

Asked: What should happen with the coding-governance branch?
Answer: Port to main

Asked: Update uv and install Python 3.15 on this machine?
Answer: Install and port
