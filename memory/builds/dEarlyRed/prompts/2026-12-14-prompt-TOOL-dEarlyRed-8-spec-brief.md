# Spec brief — dEarlyRed units 8 to 10: the closing review's three highs, each closed by its own unit

**Serves:** research TOOL-dEarlyRed-8 TOOL-dEarlyRed-9 TOOL-dEarlyRed-10
**Caused-by:** TOOL-dEarlyRed-8

Read first: the build README, whose build-level rules bound every unit's write set; the prompt record
`2026-12-14-prompt-TOOL-dEarlyRed-1-brief.md`, whose Non-goals are the cut-line; and the closing review
`reviews/2026-12-14-review-TOOL-dEarlyRed-1-landing-diff-review-round1.md`, whose `## HIGH` section
states each defect, its site, the skeptic's fix verdict and its left-shift gate. Each unit below closes
one HIGH of that review, round 1, under the review policy in force (`closing-target=highs`), and round 2
of the closing review reads these units' fold. The MEDIUMs and LOWs are not these units' work: they are
promoted at the review's exit. Write ONLY the unit your handoff names. Every fact below was read at
`4fb28718`; verify it against source before building on it, and say in §10 where the two disagree.

## The units, and what may run at once

| Unit | Closes | Writes (estimate; the spec owns the final list) |
|---|---|---|
| TOOL-dEarlyRed-8 | H1 (findings 4, 8) | `tools/run-gates/run-gates.sh`, `tools/run-gates/run-gates.test.sh`, the shell-role and spawn-idiom rows they move |
| TOOL-dEarlyRed-9 | H2 (finding 3) | `tools/run-gates/attr_cache.py`, `tools/run-gates/run-gates.sh`, `tools/run-gates/run-gates.test.sh`, `tools/run-gates/README.md`, the dEarlyRed backlog's ask |
| TOOL-dEarlyRed-10 | H3 (finding 11) | `tools/unattended/gate-guard.test.sh`, its shell-role row |

Units 8 and 10 write disjoint files and build at once. Unit 9 shares the runner and its suite with
unit 8 and builds after it.

## Unit 8 — a cached hit judges a silent red as a live R run does

The cached `fail` branch of `derive_attribution` compares the two run-record copies byte for byte after
`read_offender_set`, and both copies open with the `# run-gates | leg NAME | exit RC` header
`write_redacted` writes, so neither is ever empty. A leg red with no output at L and in R's cached run
reads INHERITED there, where the live R path refuses it as DEAD PROBE under rule 5's empty-output
guards (KF14). The fix the skeptic judged sound: drop the header line from both copies first, as the
MIXED counts already do, then apply rule 5's two guards before the comparison, so an empty body on
either side reads DEAD PROBE with the R path's wording. Dropping the header also closes M1, the
exit-code header compared on the cached path alone; say so in the spec, and leave M1's own record to the
exit's batch. The left-shift gate is a 7c sub-case of `run-gates.test.sh`: the fixture's leg exits 1
silently at A and at B, and the attributed line reads DEAD PROBE, seen red against `4fb28718` first.

## Unit 9 — a cache entry is admitted only when the runner wrote it

`attr_cache.py read` checks that an entry is well formed and that its `.out` exists, and trusts its
caller. The key is computable from the tree, and `<common dir>/gate-attr-cache/` is an ordinary
directory, so a session that writes an entry and a copy of its own red output turns its regression into
INHERITED with no re-run at R; before this build, INHERITED always needed a live R run. The fix within
this build's files: bind each entry to the run record that earned it — the entry carries a digest of
its `.out` and the run id, and `read` counts a miss unless that run's own per-leg row under `gate-run/`
and its output match the entry's status, rc and digest. The skeptic's class-level half, scratch-guard
denying agent writes to every verdict store under the common dir (`gate-cache/`, `gate-attr-cache/`,
`gate-run/`) as it does `suite-grants/`, is in `tools/hooks/scratch-guard.js`, a sibling session's file:
file it as an ask in this build's backlog, never edit it. The left-shift gate is a `run-gates.test.sh`
arm: a hand-planted fail entry with no matching run record reads as a miss and attributes through a live
R run, seen red against `4fb28718` first.

## Unit 10 — GR4's fixture holds the runner it excludes

GR4 of `tools/unattended/gate-guard.test.sh` asserts that the many-kit runner at VERIFYING writes no
grant, but the grant fixture plants only `tools/ka` and `tools/kb`, so the command names a file that
does not exist there: `writeTouchedSuiteGrants` throws at its `statSync` and swallows it, and nothing is
granted whatever the `what === 'suite'` filter or the runner classification does. The fix the skeptic
judged sound: plant the runner as a real file carrying the `check_suite_grant` block, with a `kit.toml`
beside it, committed after `GR_BASE` so that kit's diff is non-empty, then assert the grant file is
still absent after GR4's payload. Observe the arm red once against a scratch copy of `gate-guard.js`
with the `what === 'suite'` filter removed. The review's second left-shift, flagging an absence
assertion whose input path the fixture lacks in the `harness arms` reading, belongs to that leg's kit
and is the exit batch's question, not this unit's.

## Shared rules

- Never edit a sibling session's file; the README's never-edit list is binding, and a fix there is an
  ask in `memory/builds/dEarlyRed/BACKLOG.md`.
- Each spec's §7 names its `New arm:`; the main loop observes it red then green at the close, a suite's
  arm by a direct check while the owner's slow-suite hold stands.
- A pass that grows a shell file past its row widens it through `ratchet.py widen`, sets the row to the
  measured count, and records the growth as a deviation; the widen door numbers records build-wide.
- Each spec's Files touched names its acceptance ledger and its own spec.
