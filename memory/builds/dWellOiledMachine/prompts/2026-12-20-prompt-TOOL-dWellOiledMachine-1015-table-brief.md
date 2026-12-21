**Serves:** journal TOOL-dWellOiledMachine-1015
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 1015 — its one edit of a spec, made by the role that may write specs

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Spec TOOL-dWellOiledMachine-1015 is written, and its builder made S1. The write guard refused the builder S2, because a
spec path is written by `gov-spec-writer` alone. So S2 is made here, by you.

### Items

1. Make S2 of spec 1015 as it reads: in spec TOOL-dWellOiledMachine-997, the table of thirteen asks under section 4,
   "M2: V10 sees a released hold". The column `Its DEFERRED row` goes first and `Ask` second, in the header and the
   thirteen rows. The separator row, the column `until`, every word and every other line of that file stay as they are,
   its status, rev and revision log included.
2. In spec 1015, take it to rev-2: S2 says that the spec writer makes the edit, since the write guard gives the spec class
   to that role alone, and the revision log gains its one line. Its status word stays INPROGRESS. Nothing else moves.

### Acceptance

- The probes of AC2 and AC3 of spec 1015 hold over the file you wrote: no ask of another build is read as claimed, and
  exactly the lines AC3 counts differ from `e93009b37`, each with its first two cells swapped.
- `python tools/check-spec-tokens.py --spec <path>` exits 0 on spec 1015.

### Gates

The spec-token checker over spec 1015. No code is written, and no slow suite runs.

### Non-goals

- No edit to `tools/`, and no edit to any spec but the two named.

### Limitations

Do not commit: the harness commits both files. Return both paths, spec 997 as a sibling edit.

### Reuse

Spec 1015, whose S2, AC2 and AC3 state the edit and how it is observed.
