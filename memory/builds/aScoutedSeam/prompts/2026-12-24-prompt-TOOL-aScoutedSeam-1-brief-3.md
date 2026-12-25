# Brief — aScoutedSeam: the five unbuilt specs retired

**Serves:** log TOOL-aScoutedSeam-1 TOOL-aScoutedSeam-2 TOOL-aScoutedSeam-3 KICK-aScoutedSeam-1 DEPL-aScoutedSeam-1
**Caused-by:** TOOL-aScoutedSeam-1

## The prompt

> Run a review of the 'Nothing built at all' list and tell me if any builds still apply to the current state of the product. Retire every outdated build.

## The brief

### Goal

The owner ordered every outdated build retired on 2026-12-24. aScoutedSeam's five specs were never built, and
other landed or deferred units carry their mechanisms. Mark the five specs WONTDO, each with its successor in the
status header's tail. This is a retirement, not a redesign.

### Items

In each spec under `memory/builds/aScoutedSeam/spec/`, make three edits and no other:

1. On the `**Status:**` line: status `WONTDO`, rev bumped by one, date `2026-12-24`, and the tail below appended after
   the existing cells, joined by ` · `. Every other cell stays as it is.
2. One new last line in section 9: `- rev-<n> · 2026-12-24 · header · retired unbuilt on the owner's request of
   2026-12-24; <the tail's reason as one sentence>.`
3. Nothing in section 8: every fork there already carries a RESOLVED mark.

Tails:

- `TOOL-aScoutedSeam-1`: `superseded by TOOL-dLinkedLibrary-2 (house index and scout) and TOOL-dIndexedDesign-13 (the seams contract)`
- `TOOL-aScoutedSeam-2`: `superseded by TOOL-dIndexedDesign-4 (the section 10 join)`
- `TOOL-aScoutedSeam-3`: `superseded by TOOL-dScopedBuild-12 (the reuse check over a unit's commits)`
- `KICK-aScoutedSeam-1`: `retired: TOOL-dLinkedLibrary-3 grades a scout record for every unattended build, so the opt-in has no subject`
- `DEPL-aScoutedSeam-1`: `retired: its scout is superseded by TOOL-dLinkedLibrary-2, whose house index takes each host tree by --host`

### Acceptance

Each of the five headers reads WONTDO with its tail; `git diff --stat` shows five files, about two lines each; hygiene
check 12 passes on each spec.

### Gates

`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` for each of the five.

### Non-goals

No scope, design, criterion or section 8 text changes. No file outside the five specs. No commit and no staging: the
main loop commits. The figures already in the specs are not re-pinned.
