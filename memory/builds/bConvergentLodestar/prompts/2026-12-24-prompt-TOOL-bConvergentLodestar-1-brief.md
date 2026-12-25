# Brief — bConvergentLodestar: the eight open questions of a built spec marked with what was built

**Serves:** log TOOL-bConvergentLodestar-1
**Caused-by:** TOOL-bConvergentLodestar-1

## The prompt

> Run a review of the 'Nothing built at all' list and tell me if any builds still apply to the current state of the product. Retire every outdated build.

## The brief

### Goal

TOOL-bConvergentLodestar-1 was built on 2026-07-22 while its spec stayed SPECCED, and two of its five parts have since
been retired by later units. The main loop sets the header to CLOSED after your edits. Hygiene check 12 then refuses it, because none of
the eight section 8 items carries a RESOLVED mark. Add the marks, stating what was built. Nothing is designed here.

### Items

In `memory/builds/bConvergentLodestar/spec/2026-07-22-spec-bConvergentLodestar-1.md`:

1. On the opening line of each of F1 to F8, the mark `RESOLVED (build, 2026-07-22)`: as recommended. Evidence to read
   first: the commit messages of 449ce97605 (F1), 2d9cc9627d (F2), e54cbb4902 (F4) and 4b1e782288 (F5, F7, F8), and
   `git log --all -- tools/codebase-map/reuse_lookup.py` for F3 and F6. Where a commit shows another option was
   built, write that option and say so in your return.
2. Bump the header's rev by one, and add one last line to section 9: `- rev-<n> · 2026-12-24 · §8 · closed at what was
   built: F1 to F8 marked. S3 was later retired by TOOL-dLinkedLibrary-3 and S5 deleted by TOOL-aMendedFleet-38; S1, S2
   and S4 are live.`

### Acceptance

Each of F1 to F8 carries RESOLVED on its opening line, and the diff touches only the header, section 8 and section 9.

### Gates

`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`.

### Non-goals

No change to the status cell, a scope item, a criterion or design text. No re-pinning of figures already in the spec.
No commit and no staging: the main loop commits.
