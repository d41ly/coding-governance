# Brief — aNamedWedge: TOOL-aNamedWedge-1 second fix pass over the re-review's F1

**Serves:** research TOOL-aNamedWedge-1
**Caused-by:** TOOL-aNamedWedge-1

## The prompt

> Gate the `awk -v` size class. [...] See it red on a planted case, and name what it does not check.

— the starting session's task, relayed 2026-12-16. The M8 re-review of `be2454bcb..53522fe5c` raised F1 against the
first fix pass (0d6fd8bf6), and a skeptic confirmed it (medium).

## The brief

### Goal

Keep an operand-taking flag from lending its operand to the scalar set, so `head -n -1`, `head -c -1` and
`git log -n -1` grade as the whole listings they are.

### Items

1. F1 · `tools/gate-lint/sh_hygiene.py@53522fe5:1015-1017` — the lazy word walk in `AWK_SCALAR` consumes `-n` or `-c`
   as a plain word, so the `-1` after it matches the scalar flag `-1`. Probe: `read_listing('git ls-files | head -n -1')`,
   `read_listing('git ls-files | head -c -1')` and `read_listing('git log -n -1 --format=%H')` each print False.
   Make the walk refuse `-n`/`-c` as a word (or require the scalar `1` unsigned after them), so each prints True.
2. Add the site row `x=$(git ls-files | head -n -1); awk -v t="$x" 1`, observe it red on `53522fe5` and green after,
   and raise `FLOOR_ASSERTIONS` by one with its `#: RAISED` line. `head -n 1`, `head -1` and `git log -n 1` still read
   as scalars.

### Acceptance

The new row is red on `53522fe5` and green after; every existing awk-listing row grades as before; the live
spawn-idiom leg still reads 0 awk-listing sites.

### Gates

shell-hygiene selftest (held, owed) · shell hygiene (a fork spent on builtin work) · lexicon naming predicates

### Non-goals

No new class, leg or registry row; no spec edit beyond its status header.

### Limitations

The write grant is `tools/gate-lint/sh_hygiene.py`.

### Reuse

The `spawn_cases` harness and the `AWK_SCALAR` regex in place.

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: relayed in the starting session's task, which is the go: "Done means: each change follows the repository's spec-first flow through `/session-kickoff`, each new check has been seen red, and the work lands through `tools/push-main.sh`."
