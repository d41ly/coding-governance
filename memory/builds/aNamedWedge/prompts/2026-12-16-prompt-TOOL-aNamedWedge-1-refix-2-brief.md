# Brief — aNamedWedge: TOOL-aNamedWedge-1 third fix pass over the second re-review's F1-a, F1-b and F1-c

**Serves:** research TOOL-aNamedWedge-1
**Caused-by:** TOOL-aNamedWedge-1

## The prompt

> Gate the `awk -v` size class. [...] See it red on a planted case, and name what it does not check.

— the starting session's task, relayed 2026-12-16. The second M8 re-review of `53522fe5c..ab43c0e61` raised three
findings against the shared `AWK_WALK` of d443a37d5, and a skeptic confirmed each at medium.

## The brief

### Goal

Give each scalar command its own operand rule, so `head` and `git log`/`rev-list` grade their own spellings and each
refusal has a row that goes red without it. Polarity: `read_listing` True is an unreduced listing (a site), False a
reduction to a scalar.

### Items

1. F1-a · `tools/gate-lint/sh_hygiene.py@ab43c0e6:1017,1020-1021` — the git arm shares the head walk, so a bare `-c`
   (git's combined-diff flag, no operand) stops it: `git log -c -1`, `git log -c --format=%H -1` and
   `git rev-list -c -1 HEAD` read True (a false red in a BANNED class; at 53522fe5 they read False). Split the walk:
   the git arm refuses only `-n` and `--max-count`.
2. F1-b · `:1017,1019` — `head --lines -1` and `head --bytes -1` (all but the last line or byte) read False. The head
   walk also refuses `--lines` and `--bytes`; `head --lines 1`, `head --lines=1` still read False.
3. F1-c · `:2213` — only `head -n -1` has a row, so a walk refusing only `-n` keeps the selftest green while
   `head -c -1` and `--max-count -1` flip. Add one site row each (expect True) for `head -c -1`, `head --lines -1`,
   `git rev-list --max-count -1 HEAD`, and one near-miss row (expect no site) for `git log -c -1`. Raise
   `FLOOR_ASSERTIONS` with its `#: RAISED` line, and bring the comment at :1015-1016 and the misses at :1195-1203 in
   line with the code.

### Acceptance

Each new row is observed red on `ab43c0e6` (or, for a row ab43c0e6 already passes, under the mutant that deletes the
refusal it guards) and green after; every existing awk-listing row grades as before; the live spawn-idiom leg reads 0
awk-listing sites.

### Gates

shell-hygiene selftest (held, owed) · shell hygiene (a fork spent on builtin work) · lexicon naming predicates

### Non-goals

No new class, leg or registry row; no spec edit beyond its status header.

### Limitations

The write grant is `tools/gate-lint/sh_hygiene.py`.

### Reuse

`AWK_WALK`, `AWK_SCALAR` and the `spawn_cases` harness in place.

## Owner confirmation

Asked: Ready — say go and I'll start, or adjust any field.
Answer: relayed in the starting session's task, which is the go: "Done means: each change follows the repository's spec-first flow through `/session-kickoff`, each new check has been seen red, and the work lands through `tools/push-main.sh`."
