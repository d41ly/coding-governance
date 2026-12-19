# Brief — aNamedWedge: TOOL-aNamedWedge-1 fix pass over the closing review's C1, I1 and V1

**Serves:** research TOOL-aNamedWedge-1
**Caused-by:** TOOL-aNamedWedge-1

## The prompt

> Gate the `awk -v` size class. [...] See it red on a planted case, and name what it does not check.

— the starting session's task, relayed 2026-12-16. The closing review of `cbfe5ed8..be2454bcb` (five lenses, one
skeptic batch) confirmed three findings against this unit's predicate in `tools/gate-lint/sh_hygiene.py`.

## The brief

### Goal

Make the awk-listing class grade what spec-1 §4 says: a scalar reduction is tied to the command it reduces, a binding
lead is one of the spec's five keywords, and the option walk before `-v` has a selftest row behind it.

### Items

1. C1 (medium) · `tools/gate-lint/sh_hygiene.py@be2454bc:1011` — `AWK_SCALAR` exempts any `-1`, `-n 1` or
   `--max-count` token anywhere in the substitution. `find . -mtime -1`, `find . -size -1k`,
   `git rev-list --max-count=5000 HEAD`, `git ls-files | tail -1` and `git ls-files | sed -n 1p` each read as no site,
   while the docstring (:1180-1182) and spec-1 §4 call `tail -1` and `sed -n 1p` false reds. Tie each scalar form to
   its command and value: `head` with `-1`, `-n 1` or `-n1`; `git log`/`rev-list` with `-1`, `-n 1` or
   `--max-count[= ]1` not followed by a digit; keep `grep -…c`, `wc -l` and `wc -c`. Add site rows for
   `x=$(find . -mtime -1); awk -v t="$x" 1` and `x=$(git rev-list --max-count=5000 HEAD); awk -v t="$x" 1`.
2. I1 (low) · `tools/gate-lint/sh_hygiene.py@be2454bc:1031` — `read_listing_bindings` accepts `NAME=` after any word, so
   `echo x=$(git ls-files); awk -v t="$x" 1` reads as a site. Restrict the lead to line start, a `; & | ( {`
   separator, or `local|declare|readonly|export|typeset` with optional `-flags`, as spec-1 §4 states. Add a near-miss
   row for the `echo` line.
3. V1 (medium) · `tools/gate-lint/sh_hygiene.py@be2454bc:1047` — no row exercises `-F SEP` before `-v` or the attached
   `-vNAME=`. Add site rows `x=$(git ls-files); awk -F ' ' -v t="$x" 1` and `x=$(git ls-files); awk -vt="$x" 1`.
4. Raise `FLOOR_ASSERTIONS` by the rows added, with its `#: RAISED` line, and bring the `run_spawn_scan` docstring's
   gap list in line with the code.

### Acceptance

Each new row is observed red against the `be2454bc` predicate before the change (C1's two site rows read no site, I1's
row reads a site, V1's `-F` row reads no site under an `("-v",)` option-tuple mutant) and green after it; the five
original rows still grade as before; the live spawn-idiom leg still reads 0 awk-listing sites.

### Gates

shell-hygiene selftest (held, owed) · shell hygiene (a fork spent on builtin work) · lexicon naming predicates

### Non-goals

No new class, leg or registry row. No edit to spec-1 beyond its status header: the spec already lists `tail -1` and
`sed -n 1p` as false reds and the five-keyword lead, so this pass brings the code to it; record any remaining
mismatch as a deviation.

### Limitations

The write grant is `tools/gate-lint/sh_hygiene.py` and, where its prose names the scalar set, `tools/gate-lint/README.md`.

### Reuse

The existing `spawn_cases` harness, `build_blanked`, `read_substitution` and `PROBE_WORD`.

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: relayed in the starting session's task, which is the go: "Done means: each change follows the repository's spec-first flow through `/session-kickoff`, each new check has been seen red, and the work lands through `tools/push-main.sh`."
