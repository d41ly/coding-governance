# Brief — aNamedWedge: TOOL-aNamedWedge-1 fourth fix pass over the final re-review's G1 and G2

**Serves:** research TOOL-aNamedWedge-1
**Caused-by:** TOOL-aNamedWedge-1

## The prompt

> Gate the `awk -v` size class. [...] See it red on a planted case, and name what it does not check.

— the starting session's task, relayed 2026-12-16. The final M8 re-review of `ab43c0e61..a77bfc7ec` found three of
the scalar set's arms with no selftest row; a skeptic confirmed G1 and G2 (medium) and refuted G3.

## The brief

### Goal

Give each remaining arm of `AWK_SCALAR` a `spawn_cases` row that goes red when that arm is deleted. Rows only: the
predicate does not change. Polarity: `read_listing` True is an unreduced listing (a site), False a scalar reduction.

### Items

1. G1 · `tools/gate-lint/sh_hygiene.py@a77bfc7e:1024` (head refuses `--bytes`) and `:1027` (git refuses `-n`) — add
   site rows (expect awk-listing True) `x=$(git ls-files | head --bytes -1); awk -v t="$x" 1` and
   `x=$(git log -n -1); awk -v t="$x" 1`.
2. G2 · `:1025` (head's scalar `--lines[= \t]1`) — add the near-miss row (expect no site)
   `x=$(git ls-files | head --lines 1); awk -v t="$x" 1`.
3. Raise `FLOOR_ASSERTIONS` 194 -> 197 with its `#: RAISED` line.

### Acceptance

Each new row is green on HEAD and red under the in-memory mutant that deletes the arm it guards (`--bytes` from the
head walk, `-n` from the git walk, `--lines[= \t]1` from head's scalars); every existing row grades as before.

### Gates

shell-hygiene selftest (held, owed) · lexicon naming predicates

### Non-goals

No change to `AWK_SCALAR` or any other code; G3 (refuted); no spec edit beyond its status header.

### Limitations

The write grant is `tools/gate-lint/sh_hygiene.py`.

### Reuse

The `spawn_cases` harness and the mutant probes the third pass used.

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: relayed in the starting session's task, which is the go: "Done means: each change follows the repository's spec-first flow through `/session-kickoff`, each new check has been seen red, and the work lands through `tools/push-main.sh`."
